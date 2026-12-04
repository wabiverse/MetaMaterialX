#ifndef __MATERIALX_H__
#define __MATERIALX_H__

#include <MaterialXCore/Definition.h>
#include <MaterialXCore/Document.h>
#include <MaterialXCore/Element.h>
#include <MaterialXCore/Exception.h>
#include <MaterialXCore/Export.h>
#include <MaterialXCore/Generated.h>
#include <MaterialXCore/Geom.h>
#include <MaterialXCore/Interface.h>
#include <MaterialXCore/Library.h>
#include <MaterialXCore/Look.h>
#include <MaterialXCore/Material.h>
#include <MaterialXCore/Node.h>
#include <MaterialXCore/Property.h>
#include <MaterialXCore/Traversal.h>
#include <MaterialXCore/Types.h>
#include <MaterialXCore/Unit.h>
#include <MaterialXCore/Util.h>
#include <MaterialXCore/Value.h>
#include <MaterialXCore/Variant.h>
#include <MaterialXFormat/Environ.h>
#include <MaterialXFormat/Export.h>
#include <MaterialXFormat/File.h>
#include <MaterialXFormat/Util.h>
#include <MaterialXFormat/XmlIo.h>
#include <MaterialXGenGlsl/EsslShaderGenerator.h>
#include <MaterialXGenGlsl/EsslSyntax.h>
#include <MaterialXGenGlsl/Export.h>
#include <MaterialXGenGlsl/GlslResourceBindingContext.h>
#include <MaterialXGenGlsl/GlslShaderGenerator.h>
#include <MaterialXGenGlsl/Nodes/SurfaceNodeGlsl.h>
#include <MaterialXGenGlsl/GlslSyntax.h>
#include <MaterialXGenGlsl/VkResourceBindingContext.h>
#include <MaterialXGenGlsl/VkShaderGenerator.h>
#include <MaterialXGenGlsl/VkSyntax.h>
#include <MaterialXGenGlsl/WgslResourceBindingContext.h>
#include <MaterialXGenGlsl/WgslShaderGenerator.h>
#include <MaterialXGenGlsl/WgslSyntax.h>
#include <MaterialXGenHw/Nodes/HwBitangentNode.h>
#include <MaterialXGenHw/HwConstants.h>
#include <MaterialXGenHw/Export.h>
#include <MaterialXGenHw/Nodes/HwFrameNode.h>
#include <MaterialXGenHw/Nodes/HwGeomColorNode.h>
#include <MaterialXGenHw/Nodes/HwGeomPropValueNode.h>
#include <MaterialXGenHw/Nodes/HwImageNode.h>
#include <MaterialXGenHw/HwImplementation.h>
#include <MaterialXGenHw/Nodes/HwLightCompoundNode.h>
#include <MaterialXGenHw/Nodes/HwLightNode.h>
#include <MaterialXGenHw/Nodes/HwLightSamplerNode.h>
#include <MaterialXGenHw/Nodes/HwLightShaderNode.h>
#include <MaterialXGenHw/HwLightShaders.h>
#include <MaterialXGenHw/Nodes/HwMaterialCompoundNode.h>
#include <MaterialXGenHw/Nodes/HwNormalNode.h>
#include <MaterialXGenHw/Nodes/HwNumLightsNode.h>
#include <MaterialXGenHw/Nodes/HwPositionNode.h>
#include <MaterialXGenHw/HwResourceBindingContext.h>
#include <MaterialXGenHw/HwShaderGenerator.h>
#include <MaterialXGenHw/Nodes/HwSurfaceNode.h>
#include <MaterialXGenHw/Nodes/HwTangentNode.h>
#include <MaterialXGenHw/Nodes/HwTexCoordNode.h>
#include <MaterialXGenHw/Nodes/HwTimeNode.h>
#include <MaterialXGenHw/Nodes/HwTransformNode.h>
#include <MaterialXGenHw/Nodes/HwViewDirectionNode.h>
#include <MaterialXGenMdl/Nodes/ClosureCompoundNodeMdl.h>
#include <MaterialXGenMdl/Nodes/ClosureLayerNodeMdl.h>
#include <MaterialXGenMdl/Nodes/CompoundNodeMdl.h>
#include <MaterialXGenMdl/Nodes/ConvolutionNode.h>
#include <MaterialXGenMdl/Nodes/CustomNodeMdl.h>
#include <MaterialXGenMdl/Export.h>
#include <MaterialXGenMdl/Nodes/HeightToNormalNodeMdl.h>
#include <MaterialXGenMdl/Nodes/ImageNodeMdl.h>
#include <MaterialXGenMdl/Nodes/MaterialNodeMdl.h>
#include <MaterialXGenMdl/MdlShaderGenerator.h>
#include <MaterialXGenMdl/Nodes/SourceCodeNodeMdl.h>
#include <MaterialXGenMdl/Nodes/SurfaceNodeMdl.h>
#include <MaterialXGenMdl/MdlSyntax.h>
#if defined(__APPLE__)
#include <MaterialXGenMsl/Export.h>
#endif
#if defined(__APPLE__)
#include <MaterialXGenMsl/MslResourceBindingContext.h>
#endif
#if defined(__APPLE__)
#include <MaterialXGenMsl/MslShaderGenerator.h>
#endif
#if defined(__APPLE__)
#include <MaterialXGenMsl/Nodes/SurfaceNodeMsl.h>
#endif
#if defined(__APPLE__)
#include <MaterialXGenMsl/MslSyntax.h>
#endif
#include <MaterialXGenOsl/Export.h>
#include <MaterialXGenOsl/OslNetworkShaderGenerator.h>
#include <MaterialXGenOsl/OslNetworkSyntax.h>
#include <MaterialXGenOsl/Nodes/OsoNode.h>
#include <MaterialXGenOsl/OslShaderGenerator.h>
#include <MaterialXGenOsl/OslSyntax.h>
#include <MaterialXGenShader/Shader.h>
#include <MaterialXGenShader/ColorManagementSystem.h>
#include <MaterialXGenShader/Nodes/CompoundNode.h>
#include <MaterialXGenShader/DefaultColorManagementSystem.h>
#include <MaterialXGenShader/Exception.h>
#include <MaterialXGenShader/Export.h>
#include <MaterialXGenShader/Factory.h>
#include <MaterialXGenShader/GenContext.h>
#include <MaterialXGenShader/GenOptions.h>
#include <MaterialXGenShader/GenUserData.h>
#include <MaterialXGenShader/ShaderGenerator.h>
#include <MaterialXGenShader/ShaderGraph.h>
#include <MaterialXGenShader/ShaderGraphRefactor.h>
#include <MaterialXGenShader/HwShaderGenerator.h>
#include <MaterialXGenShader/Library.h>
#include <MaterialXGenShader/Nodes/MaterialNode.h>
#include <MaterialXGenShader/ShaderNode.h>
#include <MaterialXGenShader/ShaderNodeImpl.h>
#include <MaterialXGenShader/OcioColorManagementSystem.h>
#include <MaterialXGenShader/Nodes/OcioNode.h>
#include <MaterialXGenShader/Nodes/SourceCodeNode.h>
#include <MaterialXGenShader/ShaderStage.h>
#include <MaterialXGenShader/Syntax.h>
#include <MaterialXGenShader/ShaderTranslator.h>
#include <MaterialXGenShader/TypeDesc.h>
#include <MaterialXGenShader/UnitSystem.h>
#include <MaterialXGenShader/Util.h>
#include <MaterialXGenSlang/Export.h>
#include <MaterialXGenSlang/SlangShaderGenerator.h>
#include <MaterialXGenSlang/SlangSyntax.h>
#include <MaterialXRender/Camera.h>
#include <MaterialXRender/CgltfLoader.h>
#include <MaterialXRender/Export.h>
#include <MaterialXRender/GeometryHandler.h>
#if !defined(__ANDROID__) && !TARGET_OS_IPHONE
#include <MaterialXRenderGlsl/Export.h>
#endif
#if defined(__APPLE__)
#include <MaterialXRenderGlsl/GLCocoaWrappers.h>
#endif
#if !defined(__ANDROID__) && !TARGET_OS_IPHONE
#include <MaterialXRenderGlsl/GLContext.h>
#endif
#if !defined(__ANDROID__) && !TARGET_OS_IPHONE
#include <MaterialXRenderGlsl/GLFramebuffer.h>
#endif
#if !defined(__ANDROID__) && !TARGET_OS_IPHONE
#include <MaterialXRenderGlsl/GLTextureHandler.h>
#endif
#if !defined(__ANDROID__) && !TARGET_OS_IPHONE
#include <MaterialXRenderGlsl/GLUtil.h>
#endif
#if !defined(__ANDROID__) && !TARGET_OS_IPHONE
#include <MaterialXRenderGlsl/GlslMaterial.h>
#endif
#if !defined(__ANDROID__) && !TARGET_OS_IPHONE
#include <MaterialXRenderGlsl/GlslProgram.h>
#endif
#if !defined(__ANDROID__) && !TARGET_OS_IPHONE
#include <MaterialXRenderGlsl/GlslRenderer.h>
#endif
#if !defined(__ANDROID__) && !TARGET_OS_IPHONE
#include <MaterialXRenderGlsl/TextureBaker.h>
#endif
#include <MaterialXRender/Harmonics.h>
#if !defined(__ANDROID__)
#include <MaterialXRenderHw/Export.h>
#endif
#if !defined(__ANDROID__)
#include <MaterialXRenderHw/SimpleWindow.h>
#endif
#if defined(__APPLE__)
#include <MaterialXRenderHw/WindowCocoaWrappers.h>
#endif
#if !defined(__ANDROID__)
#include <MaterialXRenderHw/WindowWrapper.h>
#endif
#include <MaterialXRender/Image.h>
#include <MaterialXRender/ImageHandler.h>
#include <MaterialXRender/LightHandler.h>
#include <MaterialXRender/Mesh.h>
#if defined(__APPLE__)
#include <MaterialXRenderMsl/Export.h>
#endif
#if defined(__APPLE__)
#include <MaterialXRenderMsl/MslMaterial.h>
#endif
#if defined(__APPLE__)
#include <MaterialXRenderMsl/MetalFramebuffer.h>
#endif
#if defined(__APPLE__)
#include <MaterialXRenderMsl/MetalState.h>
#endif
#if defined(__APPLE__)
#include <MaterialXRenderMsl/MetalTextureHandler.h>
#endif
#if defined(__APPLE__)
#include <MaterialXRenderMsl/MslPipelineStateObject.h>
#endif
#if defined(__APPLE__)
#include <MaterialXRenderMsl/MslRenderer.h>
#endif
#if defined(__APPLE__)
#include <MaterialXRenderMsl/TextureBaker.h>
#endif
#include <MaterialXRender/OiioImageLoader.h>
#include <MaterialXRenderOsl/Export.h>
#include <MaterialXRenderOsl/OslRenderer.h>
#include <MaterialXRender/ShaderMaterial.h>
#include <MaterialXRender/ShaderRenderer.h>
#include <MaterialXRender/StbImageLoader.h>
#include <MaterialXRender/TextureBaker.h>
#include <MaterialXRender/Timer.h>
#include <MaterialXRender/TinyObjLoader.h>
#include <MaterialXRender/Types.h>
#include <MaterialXRender/Util.h>
#include <MaterialXTrace/Export.h>
#include <MaterialXTrace/Tracing.h>

#endif  // __MATERIALX_H__
