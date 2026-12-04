#if !defined(__ANDROID__)

//
// Copyright Contributors to the MaterialX Project
// SPDX-License-Identifier: Apache-2.0
//

// upstream's WindowCocoaWrappers.m written so it is correct with and without arc
// the window handed to c as void* is bridged retained, and bridged back with transfer once disposed
// ios has no NSWindow, so there every wrapper is an empty stub

#if defined(__APPLE__)

#include <TargetConditionals.h>
#include <stdbool.h>
#include <stddef.h>

#import <MaterialXRenderHw/WindowCocoaWrappers.h>

#if !TARGET_OS_IPHONE

#import <Cocoa/Cocoa.h>
#import <AppKit/NSApplication.h>

void* NSUtilGetView(void* pWindow)
{
    NSWindow* window = (__bridge NSWindow*)pWindow;
    NSView* view = [window contentView];
    return (__bridge void*)view;
}

void* NSUtilCreateWindow(unsigned int width, unsigned int height, const char* title, bool batchMode)
{
    // In batch mode, ensure that Cocoa is initialized
    if (batchMode)
    {
        NSApplicationLoad();
    }

    NSWindow *window = nil;
    @autoreleasepool
    {
        window = [[NSWindow alloc] initWithContentRect:NSMakeRect(0, 0, width, height)
            styleMask:NSWindowStyleMaskTitled | NSWindowStyleMaskClosable | NSWindowStyleMaskMiniaturizable | NSWindowStyleMaskResizable
            backing:NSBackingStoreBuffered defer:NO];
        NSString *string = [NSString stringWithUTF8String:title];

        // keeps arc and the window's own close behavior from releasing it twice
        [window setReleasedWhenClosed:NO];
        [window setTitle:string];
        [window setAlphaValue:0.0];
    }

    // the caller owns it until NSUtilDisposeWindow
    return (__bridge_retained void*)window;
}

void NSUtilShowWindow(void* pWindow)
{
    NSWindow* window = (__bridge NSWindow*)pWindow;
    [window orderFront:window];
}

void NSUtilHideWindow(void* pWindow)
{
    NSWindow* window = (__bridge NSWindow*)pWindow;
    [window orderOut:window];
}

void NSUtilSetFocus(void* pWindow)
{
    NSWindow* window = (__bridge NSWindow*)pWindow;
    [window makeKeyAndOrderFront:window];
}

void NSUtilDisposeWindow(void* pWindow)
{
    @autoreleasepool
    {
#if __has_feature(objc_arc)
        NSWindow* window = (__bridge_transfer NSWindow*)pWindow;
        [window close];
#else
        NSWindow* window = (NSWindow*)pWindow;
        [window close];
        [window release];
#endif
    }
}

#else /* TARGET_OS_IPHONE */

void* NSUtilGetView(void* p0) { return NULL; }
void* NSUtilCreateWindow(unsigned int p0, unsigned int p1, const char* p2, bool p3) { return NULL; }
void NSUtilShowWindow(void* p0) {}
void NSUtilHideWindow(void* p0) {}
void NSUtilSetFocus(void* p0) {}
void NSUtilDisposeWindow(void* p0) {}

#endif /* !TARGET_OS_IPHONE */

#endif /* defined(__APPLE__) */

#endif
