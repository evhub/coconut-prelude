#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd4a5c446

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Network/GRPC/Spec/RPC.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.GRPC.Spec.RPC (the grpc-spec package): procedures that can be called.
They're types in Haskell, and values here, with the types of what goes in and
comes out, and how those are written.

    getFeature = Protobuf("routeguide.RouteGuide", "GetFeature", Point, Feature)
    listFeatures = Protobuf(
        "routeguide.RouteGuide", "ListFeatures", Rectangle, Feature, ServerStreaming()
    )
    greet = JsonRpc("Greeter", "Greet", Person, str)

Proto3.Suite.DotProto.Generate writes them for the services in .proto files.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.base.deriving import Ord  #17 (line in Coconut source)
from prelude.base.deriving import Read  #17 (line in Coconut source)
from prelude.base.deriving import deriving  #17 (line in Coconut source)
from prelude.base.types import Either  #18 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Left  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import Right  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.Codec.Serialise import deserialiseOrFail  #19 (line in Coconut source)
from prelude.Codec.Serialise import serialise  #19 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #20 (line in Coconut source)
from prelude.Data.Aeson import encode  #20 (line in Coconut source)
from prelude.Proto3.Suite.Class import fromByteString  #21 (line in Coconut source)
from prelude.Proto3.Suite.Class import toLazyByteString  #21 (line in Coconut source)
from prelude.typevars import TypeForm  #22 (line in Coconut source)


@deriving(Ord, Read)  #25 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('StreamingType'))  #26 (line in Coconut source)
class _coconut_union_StreamingType(_coconut.union_base):  #26 (line in Coconut source)
    """
    data StreamingType = NonStreaming | ClientStreaming | ServerStreaming | BiDiStreaming
    -- who sends any number of messages
    """  #30 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    if TYPE_CHECKING:  #26 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NonStreaming], _coconut.typing.Type[ClientStreaming], _coconut.typing.Type[ServerStreaming], _coconut.typing.Type[BiDiStreaming]], ...]]'  #26 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_StreamingType]]'  #26 (line in Coconut source)
    else:  #26 (line in Coconut source)
        _coconut_union_variants = ('NonStreaming', 'ClientStreaming', 'ServerStreaming', 'BiDiStreaming')  #26 (line in Coconut source)
class NonStreaming(_coconut_union_StreamingType, _coconut.collections.namedtuple("NonStreaming", ()), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ()  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)

class ClientStreaming(_coconut_union_StreamingType, _coconut.collections.namedtuple("ClientStreaming", ()), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ()  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)

class ServerStreaming(_coconut_union_StreamingType, _coconut.collections.namedtuple("ServerStreaming", ()), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ()  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

class BiDiStreaming(_coconut_union_StreamingType, _coconut.collections.namedtuple("BiDiStreaming", ()), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ()  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)



if TYPE_CHECKING:  #26 (line in Coconut source)
    StreamingType: _coconut.typing.TypeAlias = NonStreaming | ClientStreaming | ServerStreaming | BiDiStreaming  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    _coconut_union_StreamingType.__union_variants__ = (NonStreaming, ClientStreaming, ServerStreaming, BiDiStreaming)  #26 (line in Coconut source)
    _coconut_union_StreamingType.__union__ = _coconut_union_StreamingType  #26 (line in Coconut source)
    StreamingType = _coconut_union_StreamingType  #26 (line in Coconut source)

_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", infer_variance=True)  #37 (line in Coconut source)
_coconut_typevar_O_0 = _coconut.typing.TypeVar("_coconut_typevar_O_0", infer_variance=True)  #37 (line in Coconut source)
if TYPE_CHECKING:  #37 (line in Coconut source)
    class _coconut_data_fields_RPC(_coconut.typing.Tuple['str', 'str', 'bytes', '_coconut.typing.Callable[[_coconut_typevar_I_0], bytes]', '_coconut.typing.Callable[[bytes], Either[str, _coconut_typevar_I_0]]', '_coconut.typing.Callable[[_coconut_typevar_O_0], bytes]', '_coconut.typing.Callable[[bytes], Either[str, _coconut_typevar_O_0]]', 'Maybe[StreamingType]', 'Maybe[bytes]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #37 (line in Coconut source)
        __match_args__ = ('rpcServiceName', 'rpcMethodName', 'rpcContentType', 'rpcSerializeInput', 'rpcDeserializeInput', 'rpcSerializeOutput', 'rpcDeserializeOutput', 'rpcStreamingType', 'rpcMessageType')  #37 (line in Coconut source)
        def __new__(cls,  #37 (line in Coconut source)
            rpcServiceName: 'str',  #38 (line in Coconut source)
            rpcMethodName: 'str',  #39 (line in Coconut source)
            rpcContentType: 'bytes',  #40 (line in Coconut source)
            rpcSerializeInput: '_coconut.typing.Callable[[_coconut_typevar_I_0], bytes]',  #41 (line in Coconut source)
            rpcDeserializeInput: '_coconut.typing.Callable[[bytes], Either[str, _coconut_typevar_I_0]]',  #42 (line in Coconut source)
            rpcSerializeOutput: '_coconut.typing.Callable[[_coconut_typevar_O_0], bytes]',  #43 (line in Coconut source)
            rpcDeserializeOutput: '_coconut.typing.Callable[[bytes], Either[str, _coconut_typevar_O_0]]',  #44 (line in Coconut source)
            rpcStreamingType: 'Maybe[StreamingType]',  #45 (line in Coconut source)
            rpcMessageType: 'Maybe[bytes]'):  #46 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def rpcServiceName(self) -> 'str':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def rpcMethodName(self) -> 'str':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def rpcContentType(self) -> 'bytes':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def rpcSerializeInput(self) -> '_coconut.typing.Callable[[_coconut_typevar_I_0], bytes]':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def rpcDeserializeInput(self) -> '_coconut.typing.Callable[[bytes], Either[str, _coconut_typevar_I_0]]':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def rpcSerializeOutput(self) -> '_coconut.typing.Callable[[_coconut_typevar_O_0], bytes]':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def rpcDeserializeOutput(self) -> '_coconut.typing.Callable[[bytes], Either[str, _coconut_typevar_O_0]]':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def rpcStreamingType(self) -> 'Maybe[StreamingType]':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def rpcMessageType(self) -> 'Maybe[bytes]':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    class _coconut_data_fields_RPC(_coconut.NamedTuple("RPC", [("rpcServiceName", 'str'), ("rpcMethodName", 'str'), ("rpcContentType", 'bytes'), ("rpcSerializeInput", '_coconut.typing.Callable[[_coconut_typevar_I_0], bytes]'), ("rpcDeserializeInput", '_coconut.typing.Callable[[bytes], Either[str, _coconut_typevar_I_0]]'), ("rpcSerializeOutput", '_coconut.typing.Callable[[_coconut_typevar_O_0], bytes]'), ("rpcDeserializeOutput", '_coconut.typing.Callable[[bytes], Either[str, _coconut_typevar_O_0]]'), ("rpcStreamingType", 'Maybe[StreamingType]'), ("rpcMessageType", 'Maybe[bytes]')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #37 (line in Coconut source)
        __slots__ = ()  #37 (line in Coconut source)
class RPC(_coconut_data_fields_RPC[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #37 (line in Coconut source)
    """
    class IsRPC rpc where
        rpcContentType :: Proxy rpc -> ByteString
        rpcServiceName :: Proxy rpc -> ByteString   -- with its package
        rpcMethodName :: Proxy rpc -> ByteString
        rpcMessageType :: Proxy rpc -> Maybe ByteString
            -- the name of the input's type, which is for information
    class IsRPC rpc => SupportsClientRpc rpc where
        rpcSerializeInput :: Proxy rpc -> Input rpc -> ByteString
        rpcDeserializeOutput :: Proxy rpc -> ByteString -> Either String (Output rpc)
    class IsRPC rpc => SupportsServerRpc rpc where
        rpcDeserializeInput :: Proxy rpc -> ByteString -> Either String (Input rpc)
        rpcSerializeOutput :: Proxy rpc -> Output rpc -> ByteString
    class SupportsStreamingType rpc (styp :: StreamingType)
        -- (here rpcStreamingType: with Nothing, every one of them)
    """  #63 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('rpcServiceName', 'rpcMethodName', 'rpcContentType', 'rpcSerializeInput', 'rpcDeserializeInput', 'rpcSerializeOutput', 'rpcDeserializeOutput', 'rpcStreamingType', 'rpcMessageType')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        rpcServiceName: str  #37 (line in Coconut source)
        rpcMethodName: str  #37 (line in Coconut source)
        rpcContentType: bytes  #37 (line in Coconut source)
        rpcSerializeInput: _coconut.typing.Callable[[_coconut_typevar_I_0], bytes]  #37 (line in Coconut source)
        rpcDeserializeInput: _coconut.typing.Callable[[bytes], Either[str, _coconut_typevar_I_0]]  #37 (line in Coconut source)
        rpcSerializeOutput: _coconut.typing.Callable[[_coconut_typevar_O_0], bytes]  #37 (line in Coconut source)
        rpcDeserializeOutput: _coconut.typing.Callable[[bytes], Either[str, _coconut_typevar_O_0]]  #37 (line in Coconut source)
        rpcStreamingType: Maybe[StreamingType]  #37 (line in Coconut source)
        rpcMessageType: Maybe[bytes]  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rpcServiceName, rpcMethodName, rpcContentType, rpcSerializeInput, rpcDeserializeInput, rpcSerializeOutput, rpcDeserializeOutput, rpcStreamingType, rpcMessageType,) = _coconut.data_field_getters(9)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    def __new__(cls,  #37 (line in Coconut source)
        rpcServiceName: str,  #38 (line in Coconut source)
        rpcMethodName: str,  #39 (line in Coconut source)
        rpcContentType: bytes,  #40 (line in Coconut source)
        rpcSerializeInput: _coconut.typing.Callable[[_coconut_typevar_I_0], bytes],  #41 (line in Coconut source)
        rpcDeserializeInput: _coconut.typing.Callable[[bytes], Either[str, _coconut_typevar_I_0]],  #42 (line in Coconut source)
        rpcSerializeOutput: _coconut.typing.Callable[[_coconut_typevar_O_0], bytes],  #43 (line in Coconut source)
        rpcDeserializeOutput: _coconut.typing.Callable[[bytes], Either[str, _coconut_typevar_O_0]],  #44 (line in Coconut source)
        rpcStreamingType: Maybe[StreamingType]=nothing,  #45 (line in Coconut source)
        rpcMessageType: Maybe[bytes]=nothing):  #46 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (rpcServiceName, rpcMethodName, rpcContentType, rpcSerializeInput, rpcDeserializeInput, rpcSerializeOutput, rpcDeserializeOutput, rpcStreamingType, rpcMessageType))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _coconut_data_defaults = {7: __new__.__defaults__[0], 8: __new__.__defaults__[1]}  #37 (line in Coconut source)
        _field_defaults = {"rpcStreamingType": __new__.__defaults__[0], "rpcMessageType": __new__.__defaults__[1]}  #37 (line in Coconut source)
    __record_syntax__ = True  #64 (line in Coconut source)

    def __showsPrec__(self, _d: int) -> _coconut.typing.Callable[[str], str]:  #66 (line in Coconut source)
        return (_coconut_left_section(_coconut.operator.add, f"<RPC {self.rpcServiceName}/{self.rpcMethodName}>"))  #67 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rpcServiceName', 'rpcMethodName', 'rpcContentType', 'rpcSerializeInput', 'rpcDeserializeInput', 'rpcSerializeOutput', 'rpcDeserializeOutput', 'rpcStreamingType', 'rpcMessageType'))  #66 (line in Coconut source)

def defaultRpcContentType(kind: str) -> bytes:  #71 (line in Coconut source)
    """
    defaultRpcContentType :: ByteString -> ByteString
    """  #74 (line in Coconut source)
    return b"application/grpc+" + kind.encode()  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultRpcContentType)  #71 (line in Coconut source)


def rpcPath(rpc: RPC[T.Any, T.Any]) -> bytes:  #78 (line in Coconut source)
    """Where a server has a procedure: what HTTP/2's requests call their :path."""  #79 (line in Coconut source)
    return f"/{rpc.rpcServiceName}/{rpc.rpcMethodName}".encode()  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rpcPath)  #78 (line in Coconut source)


def supportsStreamingType(rpc: RPC[T.Any, T.Any], tp: StreamingType) -> bool:  #83 (line in Coconut source)
    return rpc.rpcStreamingType in (nothing, Just(tp))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(supportsStreamingType)  #83 (line in Coconut source)


def checkStreamingType(rpc: RPC[T.Any, T.Any], tp: StreamingType) -> None:  #87 (line in Coconut source)
    """Raises a TypeError if a procedure isn't called like this."""  #88 (line in Coconut source)
    if not supportsStreamingType(rpc, tp):  #89 (line in Coconut source)
        raise TypeError(  #90 (line in Coconut source)
            f"{rpc.rpcServiceName}/{rpc.rpcMethodName} isn't {type(tp).__name__}")  #91 (line in Coconut source)


# Formats (the types are what their classes say how to read and write):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkStreamingType)  #87 (line in Coconut source)


if TYPE_CHECKING:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    def _streaming(tp: _coconut.typing.Optional[StreamingType]) -> Maybe[StreamingType]:  #98 (line in Coconut source)

        if tp is None:  #100 (line in Coconut source)
            return nothing  #100 (line in Coconut source)
        return Just(tp)  #101 (line in Coconut source)


else:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": '_coconut.typing.Optional[StreamingType]', "return": 'Maybe[StreamingType]'})  #98 (line in Coconut source)
    def _streaming(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #98 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
        if not _coconut_match_check_0:  #100 (line in Coconut source)
            if _coconut_match_args_len == 1:  #100 (line in Coconut source)
                if _coconut_match_args[0] is None:  #100 (line in Coconut source)
                    if not _coconut_match_kwargs:  #100 (line in Coconut source)
                        _coconut_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)

                return nothing  #100 (line in Coconut source)

        if not _coconut_match_check_0:  #101 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #101 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_0  #101 (line in Coconut source)
                if not _coconut_match_kwargs:  #101 (line in Coconut source)
                    _coconut_match_check_0 = True  #101 (line in Coconut source)
            if _coconut_match_check_0:  #101 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #101 (line in Coconut source)

                return _coconut_tail_call_of(Just)(tp)  #101 (line in Coconut source)



        if _coconut_match_check_0 is False:  #98 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _streaming', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)




if TYPE_CHECKING:  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    def _explained(result: Either[T.Any, T.Any]) -> Either[str, T.Any]:  #104 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #106 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #106 (line in Coconut source)
            err = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #106 (line in Coconut source)
            return Left(str(err))  #106 (line in Coconut source)
        return result  #107 (line in Coconut source)


else:  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    @_coconut_match_params('0 result', {"result": 'Either[T.Any, T.Any]', "return": 'Either[str, T.Any]'})  #104 (line in Coconut source)
    def _explained(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
        if not _coconut_match_check_1:  #106 (line in Coconut source)
            if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #106 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #106 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #106 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #106 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_2[0]  #106 (line in Coconut source)
                        if not _coconut_match_kwargs:  #106 (line in Coconut source)
                            _coconut_match_check_1 = True  #106 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #106 (line in Coconut source)
                        _coconut_match_check_1 = None  #106 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, Left, 'Left', 1, ())  #106 (line in Coconut source)
            if _coconut_match_check_1:  #106 (line in Coconut source)
                err = _coconut_match_set_name_err  #106 (line in Coconut source)

                return _coconut_tail_call_of(Left)(str(err))  #106 (line in Coconut source)

        if not _coconut_match_check_1:  #107 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("result" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("result")  #107 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_3  #107 (line in Coconut source)
                if not _coconut_match_kwargs:  #107 (line in Coconut source)
                    _coconut_match_check_1 = True  #107 (line in Coconut source)
            if _coconut_match_check_1:  #107 (line in Coconut source)
                result = _coconut_match_set_name_result  #107 (line in Coconut source)

                return result  #107 (line in Coconut source)



        if not _coconut_match_check_1:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _explained', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #104 (line in Coconut source)




_coconut_typevar_I_1 = _coconut.typing.TypeVar("_coconut_typevar_I_1", infer_variance=True)  #110 (line in Coconut source)
_coconut_typevar_O_1 = _coconut.typing.TypeVar("_coconut_typevar_O_1", infer_variance=True)  #110 (line in Coconut source)

def Protobuf(  #110 (line in Coconut source)
    service: str,  #111 (line in Coconut source)
    method: str,  #112 (line in Coconut source)
    inputType: TypeForm[_coconut_typevar_I_1],  #113 (line in Coconut source)
    outputType: TypeForm[_coconut_typevar_O_1],  #114 (line in Coconut source)
    streaming: _coconut.typing.Optional[StreamingType]=NonStreaming()  #115 (line in Coconut source)
    ) -> RPC[_coconut_typevar_I_1, _coconut_typevar_O_1]:  #116 (line in Coconut source)
    """
    data Protobuf (serv :: Type) (meth :: Symbol)
    -- Protocol Buffers, whose messages are types that Proto3.Suite knows
    """  #120 (line in Coconut source)
    return RPC(  #121 (line in Coconut source)
        service,  #122 (line in Coconut source)
        method,  #123 (line in Coconut source)
        defaultRpcContentType("proto"),  #124 (line in Coconut source)
        lambda x: toLazyByteString(x, inputType),  #125 (line in Coconut source)
        lambda bs: _explained(fromByteString(inputType, bs)),  #126 (line in Coconut source)
        lambda x: toLazyByteString(x, outputType),  #127 (line in Coconut source)
        lambda bs: _explained(fromByteString(outputType, bs)),  #128 (line in Coconut source)
        _streaming(streaming))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Protobuf)  #110 (line in Coconut source)


_coconut_typevar_I_2 = _coconut.typing.TypeVar("_coconut_typevar_I_2", infer_variance=True)  #133 (line in Coconut source)
_coconut_typevar_O_2 = _coconut.typing.TypeVar("_coconut_typevar_O_2", infer_variance=True)  #133 (line in Coconut source)

def JsonRpc(  #133 (line in Coconut source)
    service: str,  #134 (line in Coconut source)
    method: str,  #135 (line in Coconut source)
    inputType: TypeForm[_coconut_typevar_I_2],  #136 (line in Coconut source)
    outputType: TypeForm[_coconut_typevar_O_2],  #137 (line in Coconut source)
    streaming: _coconut.typing.Optional[StreamingType]=None  #138 (line in Coconut source)
    ) -> RPC[_coconut_typevar_I_2, _coconut_typevar_O_2]:  #139 (line in Coconut source)
    """
    data JsonRpc (serv :: Symbol) (meth :: Symbol)
    -- JSON, of types that Data.Aeson knows
    """  #143 (line in Coconut source)
    return RPC(  #144 (line in Coconut source)
        service,  #145 (line in Coconut source)
        method,  #146 (line in Coconut source)
        defaultRpcContentType("json"),  #147 (line in Coconut source)
        encode,  #148 (line in Coconut source)
        lambda bs: eitherDecode(inputType, bs),  #149 (line in Coconut source)
        encode,  #150 (line in Coconut source)
        lambda bs: eitherDecode(outputType, bs),  #151 (line in Coconut source)
        _streaming(streaming))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(JsonRpc)  #133 (line in Coconut source)


_coconut_typevar_I_3 = _coconut.typing.TypeVar("_coconut_typevar_I_3", infer_variance=True)  #156 (line in Coconut source)
_coconut_typevar_O_3 = _coconut.typing.TypeVar("_coconut_typevar_O_3", infer_variance=True)  #156 (line in Coconut source)

def CborRpc(  #156 (line in Coconut source)
    service: str,  #157 (line in Coconut source)
    method: str,  #158 (line in Coconut source)
    inputType: TypeForm[_coconut_typevar_I_3],  #159 (line in Coconut source)
    outputType: TypeForm[_coconut_typevar_O_3],  #160 (line in Coconut source)
    streaming: _coconut.typing.Optional[StreamingType]=None  #161 (line in Coconut source)
    ) -> RPC[_coconut_typevar_I_3, _coconut_typevar_O_3]:  #162 (line in Coconut source)
    """
    data CborRpc (serv :: Symbol) (meth :: Symbol)
    -- CBOR, of types that Codec.Serialise knows
    """  #166 (line in Coconut source)
    return RPC(  #167 (line in Coconut source)
        service,  #168 (line in Coconut source)
        method,  #169 (line in Coconut source)
        defaultRpcContentType("cbor"),  #170 (line in Coconut source)
        serialise,  #171 (line in Coconut source)
        lambda bs: _explained(deserialiseOrFail(inputType, bs)),  #172 (line in Coconut source)
        serialise,  #173 (line in Coconut source)
        lambda bs: _explained(deserialiseOrFail(outputType, bs)),  #174 (line in Coconut source)
        _streaming(streaming))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(CborRpc)  #156 (line in Coconut source)


def RawRpc(  #179 (line in Coconut source)
    service: str,  #180 (line in Coconut source)
    method: str,  #181 (line in Coconut source)
    streaming: _coconut.typing.Optional[StreamingType]=None  #182 (line in Coconut source)
    ) -> RPC[bytes, bytes]:  #183 (line in Coconut source)
    """
    data RawRpc (serv :: Symbol) (meth :: Symbol)
    -- bytes, as they are
    """  #187 (line in Coconut source)
    return RPC(  #188 (line in Coconut source)
        service,  #189 (line in Coconut source)
        method,  #190 (line in Coconut source)
        defaultRpcContentType("raw"),  #191 (line in Coconut source)
        bytes,  #192 (line in Coconut source)
        Right,  #193 (line in Coconut source)
        bytes,  #194 (line in Coconut source)
        Right,  #195 (line in Coconut source)
        _streaming(streaming))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(RawRpc)  #179 (line in Coconut source)


__all__ = [  #200 (line in Coconut source)
    "BiDiStreaming",  #201 (line in Coconut source)
    "CborRpc",  #202 (line in Coconut source)
    "checkStreamingType",  #203 (line in Coconut source)
    "ClientStreaming",  #204 (line in Coconut source)
    "defaultRpcContentType",  #205 (line in Coconut source)
    "JsonRpc",  #206 (line in Coconut source)
    "NonStreaming",  #207 (line in Coconut source)
    "Protobuf",  #208 (line in Coconut source)
    "RawRpc",  #209 (line in Coconut source)
    "RPC",  #210 (line in Coconut source)
    "rpcPath",  #211 (line in Coconut source)
    "ServerStreaming",  #212 (line in Coconut source)
    "StreamingType",  #213 (line in Coconut source)
    "supportsStreamingType"]  #214 (line in Coconut source)
