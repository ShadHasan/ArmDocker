## Please note this document is designed on the basis of Local folder `opencl_sdk` which has all essential package available. To understand how \n it has been documented. Please look at all the document at folder `instruction` withing `opencl-sdk`.


### Install build essential for C/C++  compiler
```
<install build-essential. In folder dev_kit/build_essential can be found.>
```

### Install CMake build tool (Note: it is helper tool in automating compiling in multi stage. Hence it is not a dependency.)

```
<install cmake. In folder dev_kit/cmake can be found.>
```

### Download and copy mali driver at `/usr/lib`

```
cd /usr/lib && sudo wget https://github.com/JeffyCN/mirrors/raw/libmali/lib/aarch64-linux-gnu/libmali-valhall-g610-g6p0-x11-wayland-gbm.so
```

### Make sure fireware `mali_csffw.bin` on the path `/lib/firmware` if not then download and copy at `/lib/firmware`

```
cd /lib/firmware && sudo wget https://github.com/JeffyCN/mirrors/raw/libmali/firmware/g610/mali_csffw.bin
```

### Download OpenCL ICD loader and manually add libmali to ICD

```
<install opencl ocd loader and add libmali to ICD. In folder OCDLoader_libMali4OCD can be found.>
sudo mkdir -p /etc/OpenCL/vendors
echo "/usr/lib/libmali-valhall-g610-g6p0-x11-wayland-gbm.so" | sudo tee /etc/OpenCL/vendors/mali.icd
```

### Install OpenCL Library

```
<install opencl library. In folder libOpenCL can be found.>
```

### Install MaliOpenCL dependencies

```
<install maliopencl dependencies. In folder Mali_OpenCL can be found.>
```

### Install clinfo tool

```
<install clinfo. In folder clinfo can be found.>
```

### Verify OpenCL successful installation

```
$ clinfo
```

### Install opencl header for C/C++ programming

```
<install opencl-header. In folder opencl_header can be found.>
```

### Create first program

Compilers native to *nix OS flavors work just out of the box. Then navigate to the folder where you wish to build your application. Our application will have a single Main.c source file:

```
// C standard includes
#include <stdio.h>

// OpenCL includes
#include <CL/cl.h>

int main()
{
    cl_int CL_err = CL_SUCCESS;
    cl_uint numPlatforms = 0;

    CL_err = clGetPlatformIDs( 0, NULL, &numPlatforms );

    if (CL_err == CL_SUCCESS)
        printf("%u platform(s) found\n", numPlatforms);
    else
        printf("clGetPlatformIDs(%i)\n", CL_err);

    return 0;
}
```

Execute it `Main.c`

```
gcc -Wall -Wextra -D CL_TARGET_OPENCL_VERSION=100 Main.c -o HelloOpenCL -lOpenCL
```

Explanation of command

What do the command-line arguments mean?

-Wall -Wextra turns on all warnings (highest sensible level)
-D instructs the preprocessor to create a define with NAME:VALUE
	CL_TARGET_OPENCL_VERSION enables/disables API functions corresponding to the defined version. Setting it to 100 will disable all API functions in the header that are newer than OpenCL 1.0
-I sets additional paths to the include directory search paths
	Main.c is the name of the input source file
-o sets the name of the output executable (default would be a.out)
-l instructs linker to link library OpenCL

### Automating the process using cmake

CMake official tutorial: https://cmake.org/getting-started/

Create `CMakeLists.txt` next to our `Main.c` . Below is the script
```
cmake_minimum_required(VERSION 3.1) # 3.1 << C_STANDARD 11

project(HelloOpenCL LANGUAGES C)

find_package(OpenCL REQUIRED)

add_executable(${PROJECT_NAME} Main.c)

target_link_libraries(${PROJECT_NAME} PRIVATE OpenCL::OpenCL)

set_target_properties(${PROJECT_NAME} PROPERTIES C_STANDARD 11
                                                 C_STANDARD_REQUIRED ON
                                                 C_EXTENSIONS OFF)

target_compile_definitions(${PROJECT_NAME} PRIVATE CL_TARGET_OPENCL_VERSION=100)
```

Explanation:
- Give a name to the project and tell CMake to only look for a C compiler (default is to search for a C and a C++ compiler)
- Look for an OpenCL SDK and fail if not found
	If detection fails, refer to the CMake Build-System Support chapter.
- Specify our source files and name the executable
- Specify dependency to the SDK (not just linkage)
- Set language properties to all source files of our application
- Set the OpenCL version target to control API coverage in header

Once that's done, CMake may be invoked the following way to generate makefiles in the advised out-of-source fashion into a subfolder named `build`:

```
cmake -S . -B ./build
```

Output

```
-- The C compiler identification is GNU 9.3.0
-- Detecting C compiler ABI info
-- Detecting C compiler ABI info - done
-- Check for working C compiler: /usr/bin/cc - skipped
-- Detecting C compile features
-- Detecting C compile features - done
-- Configuring done
-- Generating done
-- Build files have been written to: /home/ivan/OCL/build
```


To kick off the build, one may use CMakes build driver:

```
cmake --build ./build --config Release
```

Once build is complete, we can run the program by typing:

```
./build/HelloOpenCL
```

