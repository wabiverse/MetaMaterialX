#if !defined(__ANDROID__) && !TARGET_OS_IPHONE

//
// Copyright Contributors to the MaterialX Project
// SPDX-License-Identifier: Apache-2.0
//

// upstream's GLCocoaWrappers.m written so it is correct with and without arc
// objects handed to c as void* are bridged retained, and bridged back with transfer when c releases them
// ios has no opengl, so there every wrapper is an empty stub

#if defined(__APPLE__)

#include <TargetConditionals.h>
#include <stdbool.h>
#include <stddef.h>

#import <MaterialXRenderGlsl/GLCocoaWrappers.h>

#if !TARGET_OS_IPHONE

#import <Cocoa/Cocoa.h>
#import <AppKit/NSApplication.h>

void* NSOpenGLChoosePixelFormatWrapper(bool allRenders, int bufferType, int colorSize, int depthFormat,
                                int stencilFormat, int auxBuffers, int accumSize, bool minimumPolicy,
                                bool accelerated, bool /*mp_safe*/,  bool /*stereo*/, bool supportMultiSample)
{
    NSOpenGLPixelFormat *pixelFormat = nil;

    @autoreleasepool
    {
        NSOpenGLPixelFormatAttribute list[50];
        int i = 0;
        if (allRenders)
        {
            list[i++] = NSOpenGLPFAAllRenderers;
        }
        if (bufferType == 1) // On screen
        {
            list[i++] = NSOpenGLPFADoubleBuffer;
        }
        if (colorSize != 0)
        {
            list[i++] = NSOpenGLPFAColorSize; list[i++] = colorSize;
        }
        if (depthFormat != 0)
        {
            list[i++] = NSOpenGLPFADepthSize; list[i++] = depthFormat;
        }
        if (stencilFormat != 0)
        {
            list[i++] = NSOpenGLPFAStencilSize; list[i++] = stencilFormat;
        }
        if (auxBuffers != 0)
        {
            list[i++] = NSOpenGLPFAAuxBuffers; list[i++] = auxBuffers;
        }
        if (accumSize != 0)
        {
            list[i++] = NSOpenGLPFAAccumSize; list[i++] = accumSize;
        }
        if (minimumPolicy)
        {
            list[i++] = NSOpenGLPFAMinimumPolicy;
        }
        if (accelerated)
        {
            list[i++] = NSOpenGLPFAAccelerated;
        }

        // Add multisample support to the list of attributes if supported
        //
        int multiSampleAttrIndex = i;
        if (supportMultiSample)
        {
            // Default to 4 samples
            list[i++] = NSOpenGLPFASampleBuffers; list[i++] = TRUE;
            list[i++] = NSOpenGLPFASamples; list[i++] = 4;
        }

        list[i++] = 0;

        pixelFormat = [[NSOpenGLPixelFormat alloc] initWithAttributes:list];
        if (!pixelFormat)
        {
            // Try again without multisample, if multisample was requested
            if (supportMultiSample)
            {
                list[multiSampleAttrIndex++] = 0;
                list[multiSampleAttrIndex++] = 0;
                list[multiSampleAttrIndex++] = 0;
                list[multiSampleAttrIndex++] = 0;
                pixelFormat = [[NSOpenGLPixelFormat alloc] initWithAttributes:list];
            }
        }
    }

    // the caller owns it until NSOpenGLReleasePixelFormat
    return (__bridge_retained void*)pixelFormat;
}

void NSOpenGLReleasePixelFormat(void* pPixelFormat)
{
#if __has_feature(objc_arc)
    (void)(__bridge_transfer NSOpenGLPixelFormat*)pPixelFormat;
#else
    [(NSOpenGLPixelFormat*)pPixelFormat release];
#endif
}

void NSOpenGLReleaseContext(void* pContext)
{
#if __has_feature(objc_arc)
    (void)(__bridge_transfer NSOpenGLContext*)pContext;
#else
    [(NSOpenGLContext*)pContext release];
#endif
}

void* NSOpenGLCreateContextWrapper(void* pPixelFormat, void *pDummyContext)
{
    NSOpenGLPixelFormat *pixelFormat = (__bridge NSOpenGLPixelFormat*)pPixelFormat;
    NSOpenGLContext *dummyContext = (__bridge NSOpenGLContext*)pDummyContext;
    NSOpenGLContext *context = [[NSOpenGLContext alloc] initWithFormat:pixelFormat
                                    shareContext:dummyContext];

    // the caller owns it until one of the destroy or release wrappers
    return (__bridge_retained void*)context;
}

void NSOpenGLSetDrawable(void* pContext, void* pWindow)
{
    @autoreleasepool
    {
        NSOpenGLContext *context = (__bridge NSOpenGLContext*)pContext;
        NSWindow *window = (__bridge NSWindow*)pWindow;
        NSView *view = [window contentView];
        [context setView:view];
    }
}

void NSOpenGLMakeCurrent(void* pContext)
{
    NSOpenGLContext* context = (__bridge NSOpenGLContext*)pContext;
    [context makeCurrentContext];
}

void* NSOpenGLGetCurrentContextWrapper()
{
    return (__bridge void*)[NSOpenGLContext currentContext];
}

void NSOpenGLSwapBuffers(void* pContext)
{
    NSOpenGLContext* context = (__bridge NSOpenGLContext*)pContext;
    [context flushBuffer];
}

void NSOpenGLClearCurrentContext()
{
    [NSOpenGLContext clearCurrentContext];
}

void NSOpenGLDestroyContext(void** pContext)
{
    NSOpenGLReleaseContext(*pContext);
    *pContext = NULL;
}

void NSOpenGLDestroyCurrentContext(void** pContext)
{
    [NSOpenGLContext clearCurrentContext];
    NSOpenGLReleaseContext(*pContext);
    *pContext = NULL;
}

void NSOpenGLClearDrawable(void* pContext)
{
    @autoreleasepool
    {
        NSOpenGLContext* context = (__bridge NSOpenGLContext*)pContext;
        [context clearDrawable];
    }
}

void NSOpenGLDescribePixelFormat(void* pPixelFormat, int attrib, int* vals)
{
    NSOpenGLPixelFormat *pixelFormat = (__bridge NSOpenGLPixelFormat*)pPixelFormat;
    [pixelFormat getValues:vals forAttribute:attrib forVirtualScreen:0];
}

void NSOpenGLGetInteger(void* pContext, int param, int* vals)
{
    NSOpenGLContext* context = (__bridge NSOpenGLContext*)pContext;
    [context getValues:vals forParameter:(NSOpenGLContextParameter)param];
}

void NSOpenGLUpdate(void* pContext)
{
    NSOpenGLContext* context = (__bridge NSOpenGLContext*)pContext;
    [context update];
}

void* NSOpenGLGetWindow(void* pView)
{
    NSView *view = (__bridge NSView*)pView;
    return (__bridge void*)[view window];
}

void NSOpenGLInitializeGLLibrary()
{
    // needed in batch mode
    @autoreleasepool
    {
        NSOpenGLPixelFormatAttribute attrib[] = {NSOpenGLPFAAllRenderers, NSOpenGLPFADoubleBuffer, 0};
        NSOpenGLPixelFormat *dummyPixelFormat = [[NSOpenGLPixelFormat alloc] initWithAttributes:attrib];
#if !__has_feature(objc_arc)
        [dummyPixelFormat release];
#else
        (void)dummyPixelFormat;
#endif
    }
}

#else /* TARGET_OS_IPHONE */

void* NSOpenGLChoosePixelFormatWrapper(bool p0, int p1, int p2, int p3, int p4, int p5, int p6, bool p7, bool p8, bool p9, bool p10, bool p11) { return NULL; }
void NSOpenGLReleasePixelFormat(void* p0) {}
void NSOpenGLReleaseContext(void* p0) {}
void* NSOpenGLCreateContextWrapper(void* p0, void* p1) { return NULL; }
void NSOpenGLSetDrawable(void* p0, void* p1) {}
void NSOpenGLMakeCurrent(void* p0) {}
void* NSOpenGLGetCurrentContextWrapper() { return NULL; }
void NSOpenGLSwapBuffers(void* p0) {}
void NSOpenGLClearCurrentContext() {}
void NSOpenGLDestroyContext(void** pContext) { *pContext = NULL; }
void NSOpenGLDestroyCurrentContext(void** pContext) { *pContext = NULL; }
void NSOpenGLClearDrawable(void* p0) {}
void NSOpenGLDescribePixelFormat(void* p0, int p1, int*p2) {}
void NSOpenGLGetInteger(void* p0, int p1, int*p2) {}
void NSOpenGLUpdate(void* p0) {}
void* NSOpenGLGetWindow(void* p0) { return NULL; }
void NSOpenGLInitializeGLLibrary() {}

#endif /* !TARGET_OS_IPHONE */

#endif /* defined(__APPLE__) */

#endif
