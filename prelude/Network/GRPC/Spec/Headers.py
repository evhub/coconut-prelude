#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x526a9965

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Network/GRPC/Spec/Headers.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.GRPC.Spec.Headers (the grpc-spec package): what requests, responses,
and their trailers say.

In Haskell, each field of what was read can be an error instead. Here a record
holds the fields that could be read, and the problems with the others.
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.deriving import deriving  #11 (line in Coconut source)
from prelude.base.deriving import Ord  #11 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Nothing  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #13 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #14 (line in Coconut source)
from prelude.Network.GRPC.Spec.Compression import CompressionId  #15 (line in Coconut source)
from prelude.Network.GRPC.Spec.CustomMetadata import CustomMetadata  #16 (line in Coconut source)
from prelude.Network.GRPC.Spec.CustomMetadata import buildBinaryValue  #16 (line in Coconut source)
from prelude.Network.GRPC.Spec.CustomMetadata import buildCustomMetadata  #16 (line in Coconut source)
from prelude.Network.GRPC.Spec.CustomMetadata import parseBinaryValue  #16 (line in Coconut source)
from prelude.Network.GRPC.Spec.CustomMetadata import parseCustomMetadata  #16 (line in Coconut source)
from prelude.Network.GRPC.Spec.RPC import RPC  #23 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import GrpcError  #24 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import GrpcException  #24 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import GrpcInternal  #24 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import GrpcPermissionDenied  #24 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import GrpcStatus  #24 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import GrpcUnauthenticated  #24 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import GrpcUnavailable  #24 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import GrpcUnimplemented  #24 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import GrpcUnknown  #24 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import fromGrpcStatus  #24 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import toGrpcStatus  #24 (line in Coconut source)
import prelude.Network.GRPC.Spec.PercentEncoding as _PercentEncoding  #37 (line in Coconut source)
from prelude.Network.GRPC.Spec.Timeout import Timeout  #38 (line in Coconut source)
from prelude.Network.GRPC.Spec.Timeout import buildTimeout  #38 (line in Coconut source)
from prelude.Network.GRPC.Spec.Timeout import parseTimeout  #38 (line in Coconut source)
from prelude.Network.GRPC.Spec.TraceContext import TraceContext  #39 (line in Coconut source)
from prelude.Network.GRPC.Spec.TraceContext import buildTraceContext  #39 (line in Coconut source)
from prelude.Network.GRPC.Spec.TraceContext import parseTraceContext  #39 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #42 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import Status  #43 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import badRequest400  #43 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import unsupportedMediaType415  #43 (line in Coconut source)


if TYPE_CHECKING:  #48 (line in Coconut source)
    AnyRPC = _coconut.TypeAliasType("AnyRPC", 'RPC[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    AnyRPC = _coconut_type_alias('AnyRPC', 'RPC[T.Any, T.Any]', _coconut.globals())  #48 (line in Coconut source)



@deriving(Ord)  #51 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('ContentType'))  #52 (line in Coconut source)
class _coconut_union_ContentType(_coconut.union_base):  #52 (line in Coconut source)
    """
    data ContentType = ContentTypeDefault | ContentTypeOverride ByteString
    -- the procedure's, or another one
    """  #56 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    if TYPE_CHECKING:  #52 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ContentTypeDefault], _coconut.typing.Type[ContentTypeOverride]], ...]]'  #52 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ContentType]]'  #52 (line in Coconut source)
    else:  #52 (line in Coconut source)
        _coconut_union_variants = ('ContentTypeDefault', 'ContentTypeOverride')  #52 (line in Coconut source)
class ContentTypeDefault(_coconut_union_ContentType, _coconut.collections.namedtuple("ContentTypeDefault", ()), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ()  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)

class ContentTypeOverride(_coconut_union_ContentType, _coconut.NamedTuple("ContentTypeOverride", [("contentType", 'bytes')]), _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('contentType',)  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        contentType: bytes  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (contentType,) = _coconut.data_field_getters(1)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('contentType',))  #58 (line in Coconut source)


if TYPE_CHECKING:  #52 (line in Coconut source)
    ContentType: _coconut.typing.TypeAlias = ContentTypeDefault | ContentTypeOverride  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    _coconut_union_ContentType.__union_variants__ = (ContentTypeDefault, ContentTypeOverride)  #52 (line in Coconut source)
    _coconut_union_ContentType.__union__ = _coconut_union_ContentType  #52 (line in Coconut source)
    ContentType = _coconut_union_ContentType  #52 (line in Coconut source)

@deriving(Ord)  #61 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('MessageType'))  #62 (line in Coconut source)
class _coconut_union_MessageType(_coconut.union_base):  #62 (line in Coconut source)
    """
    data MessageType = MessageTypeDefault | MessageTypeOverride ByteString
    """  #65 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    if TYPE_CHECKING:  #62 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[MessageTypeDefault], _coconut.typing.Type[MessageTypeOverride]], ...]]'  #62 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_MessageType]]'  #62 (line in Coconut source)
    else:  #62 (line in Coconut source)
        _coconut_union_variants = ('MessageTypeDefault', 'MessageTypeOverride')  #62 (line in Coconut source)
class MessageTypeDefault(_coconut_union_MessageType, _coconut.collections.namedtuple("MessageTypeDefault", ()), _coconut.union_variant):  #66 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ()  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)

class MessageTypeOverride(_coconut_union_MessageType, _coconut.NamedTuple("MessageTypeOverride", [("messageType", 'bytes')]), _coconut.union_variant):  #67 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('messageType',)  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        messageType: bytes  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (messageType,) = _coconut.data_field_getters(1)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('messageType',))  #67 (line in Coconut source)


if TYPE_CHECKING:  #62 (line in Coconut source)
    MessageType: _coconut.typing.TypeAlias = MessageTypeDefault | MessageTypeOverride  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    _coconut_union_MessageType.__union_variants__ = (MessageTypeDefault, MessageTypeOverride)  #62 (line in Coconut source)
    _coconut_union_MessageType.__union__ = _coconut_union_MessageType  #62 (line in Coconut source)
    MessageType = _coconut_union_MessageType  #62 (line in Coconut source)

if TYPE_CHECKING:  #70 (line in Coconut source)
    def chooseContentType(rpc: AnyRPC, tp: ContentType) -> bytes:  #70 (line in Coconut source)
        """
    chooseContentType :: IsRPC rpc => Proxy rpc -> ContentType -> ByteString
    """  #70 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #70 (line in Coconut source)
            if _coconut.isinstance(tp, ContentTypeDefault) or _coconut.isinstance(tp, ContentTypeOverride):  #70 (line in Coconut source)
                pass  #70 (line in Coconut source)
            else:  #70 (line in Coconut source)
                _coconut.match_must_be_total(tp)  #70 (line in Coconut source)
        if _coconut.isinstance(tp, ContentTypeDefault):  #75 (line in Coconut source)
            return rpc.rpcContentType  #75 (line in Coconut source)
        if _coconut.isinstance(tp, ContentTypeOverride):  #76 (line in Coconut source)
            _coconut_case_tp_0 = tp.contentType  #76 (line in Coconut source)
            return _coconut_case_tp_0  #76 (line in Coconut source)


        # Problems:


        raise _coconut.NotImplementedError  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    @_coconut_match_params('2 rpc, tp', {"rpc": 'AnyRPC', "tp": 'ContentType', "return": 'bytes'})  #70 (line in Coconut source)
    def chooseContentType(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #70 (line in Coconut source)
        """
    chooseContentType :: IsRPC rpc => Proxy rpc -> ContentType -> ByteString
    """  #70 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #70 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #70 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #70 (line in Coconut source)
        if not _coconut_match_check_0:  #75 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("rpc" not in _coconut_match_kwargs):  #75 (line in Coconut source)
                _coconut_match_set_name_rpc = _coconut_match_args[0]  #75 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, ContentTypeDefault):  #75 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, ContentTypeDefault, 'ContentTypeDefault', 0)  #75 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)
                rpc = _coconut_match_set_name_rpc  #75 (line in Coconut source)

                return rpc.rpcContentType  #75 (line in Coconut source)

        if not _coconut_match_check_0:  #76 (line in Coconut source)
            if _coconut_match_args_len == 2:  #76 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, ContentTypeOverride):  #76 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, ContentTypeOverride, 'ContentTypeOverride', 1)  #76 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #76 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_3[0]  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #76 (line in Coconut source)

                return tp  #76 (line in Coconut source)






        if _coconut_match_check_0 is False:  #70 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def chooseContentType', _coconut_match_args, _coconut_match_kwargs)  #70 (line in Coconut source)




class _coconut_union_AnyInvalidHeader(_coconut.union_base):  #82 (line in Coconut source)
    """
    data InvalidHeader = InvalidHeader (Maybe Status) Header String
                       | MissingHeader (Maybe Status) HeaderName
                       | UnexpectedHeader HeaderName
    -- (the status is for a response that says so)
    """  #88 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    if TYPE_CHECKING:  #82 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[InvalidHeader], _coconut.typing.Type[MissingHeader], _coconut.typing.Type[UnexpectedHeader]], ...]]'  #82 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AnyInvalidHeader]]'  #82 (line in Coconut source)
    else:  #82 (line in Coconut source)
        _coconut_union_variants = ('InvalidHeader', 'MissingHeader', 'UnexpectedHeader')  #82 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_AnyInvalidHeader = _coconut.class_named(_coconut_py_str('AnyInvalidHeader'))(_coconut_union_AnyInvalidHeader)  #82 (line in Coconut source)
class InvalidHeader(_coconut_union_AnyInvalidHeader, _coconut.NamedTuple("InvalidHeader", [("status", 'Maybe[Status]'), ("name", 'bytes'), ("value", 'bytes'), ("reason", 'str')]), _coconut.union_variant):  #89 (line in Coconut source)
    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ('status', 'name', 'value', 'reason')  #89 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        status: Maybe[Status]  #89 (line in Coconut source)
        name: bytes  #89 (line in Coconut source)
        value: bytes  #89 (line in Coconut source)
        reason: str  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (status, name, value, reason,) = _coconut.data_field_getters(4)  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('status', 'name', 'value', 'reason'))  #89 (line in Coconut source)
class MissingHeader(_coconut_union_AnyInvalidHeader, _coconut.NamedTuple("MissingHeader", [("status", 'Maybe[Status]'), ("name", 'bytes')]), _coconut.union_variant):  #90 (line in Coconut source)
    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ('status', 'name')  #90 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        status: Maybe[Status]  #90 (line in Coconut source)
        name: bytes  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (status, name,) = _coconut.data_field_getters(2)  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('status', 'name'))  #90 (line in Coconut source)
class UnexpectedHeader(_coconut_union_AnyInvalidHeader, _coconut.NamedTuple("UnexpectedHeader", [("name", 'bytes')]), _coconut.union_variant):  #91 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('name',)  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        name: bytes  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #91 (line in Coconut source)


if TYPE_CHECKING:  #82 (line in Coconut source)
    AnyInvalidHeader: _coconut.typing.TypeAlias = InvalidHeader | MissingHeader | UnexpectedHeader  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    _coconut_union_AnyInvalidHeader.__union_variants__ = (InvalidHeader, MissingHeader, UnexpectedHeader)  #82 (line in Coconut source)
    _coconut_union_AnyInvalidHeader.__union__ = _coconut_union_AnyInvalidHeader  #82 (line in Coconut source)
    AnyInvalidHeader = _coconut_union_AnyInvalidHeader  #82 (line in Coconut source)

if TYPE_CHECKING:  #94 (line in Coconut source)
    def _pretty(invalid: AnyInvalidHeader) -> bytes:  #94 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #94 (line in Coconut source)
            if _coconut.isinstance(invalid, InvalidHeader) or _coconut.isinstance(invalid, MissingHeader) or _coconut.isinstance(invalid, UnexpectedHeader):  #94 (line in Coconut source)
                pass  #94 (line in Coconut source)
            else:  #94 (line in Coconut source)
                _coconut.match_must_be_total(invalid)  #94 (line in Coconut source)
        if _coconut.isinstance(invalid, InvalidHeader):  #96 (line in Coconut source)
            _coconut_case_name_0 = invalid.name  #96 (line in Coconut source)
            value = invalid.value  #96 (line in Coconut source)
            reason = invalid.reason  #96 (line in Coconut source)
            return (b"Invalid header '" + _coconut_case_name_0 + b"' with value '" + value + b"': " + reason.encode())  #97 (line in Coconut source)
        if _coconut.isinstance(invalid, MissingHeader):  #99 (line in Coconut source)
            _coconut_case_name_1 = invalid.name  #99 (line in Coconut source)
            return b"Missing header '" + _coconut_case_name_1 + b"'"  #99 (line in Coconut source)
        if _coconut.isinstance(invalid, UnexpectedHeader):  #100 (line in Coconut source)
            _coconut_case_name_2 = invalid.name  #100 (line in Coconut source)
            return b"Unexpected header '" + _coconut_case_name_2 + b"'"  #100 (line in Coconut source)


        raise _coconut.NotImplementedError  #94 (line in Coconut source)
else:  #94 (line in Coconut source)
    @_coconut_match_params('1 invalid', {"invalid": 'AnyInvalidHeader', "return": 'bytes'})  #94 (line in Coconut source)
    def _pretty(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #94 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #94 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #94 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #94 (line in Coconut source)
        if not _coconut_match_check_1:  #96 (line in Coconut source)
            if _coconut_match_args_len == 1:  #96 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #96 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, InvalidHeader):  #96 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is InvalidHeader and _coconut.len(_coconut_match_temp_4) == 4 else _coconut_match_data_fields(_coconut_match_temp_4, InvalidHeader, 'InvalidHeader', 4)  #96 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #96 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_5[1]  #96 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_5[2]  #96 (line in Coconut source)
                        _coconut_match_set_name_reason = _coconut_match_temp_5[3]  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_1 = True  #96 (line in Coconut source)
            if _coconut_match_check_1:  #96 (line in Coconut source)
                name = _coconut_match_set_name_name  #96 (line in Coconut source)
                value = _coconut_match_set_name_value  #96 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #96 (line in Coconut source)

                return (b"Invalid header '" + name + b"' with value '" + value + b"': " + reason.encode())  #97 (line in Coconut source)

        if not _coconut_match_check_1:  #99 (line in Coconut source)
            if _coconut_match_args_len == 1:  #99 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #99 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, MissingHeader):  #99 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is MissingHeader and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, MissingHeader, 'MissingHeader', 2)  #99 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #99 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_7[1]  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_1 = True  #99 (line in Coconut source)
            if _coconut_match_check_1:  #99 (line in Coconut source)
                name = _coconut_match_set_name_name  #99 (line in Coconut source)

                return b"Missing header '" + name + b"'"  #99 (line in Coconut source)

        if not _coconut_match_check_1:  #100 (line in Coconut source)
            if _coconut_match_args_len == 1:  #100 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, UnexpectedHeader):  #100 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is UnexpectedHeader and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, UnexpectedHeader, 'UnexpectedHeader', 1)  #100 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #100 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_9[0]  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_1 = True  #100 (line in Coconut source)
            if _coconut_match_check_1:  #100 (line in Coconut source)
                name = _coconut_match_set_name_name  #100 (line in Coconut source)

                return b"Unexpected header '" + name + b"'"  #100 (line in Coconut source)



        if _coconut_match_check_1 is False:  #94 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pretty', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)




def prettyInvalidHeaders(invalid: _coconut.typing.Sequence[AnyInvalidHeader]) -> bytes:  #103 (line in Coconut source)
    """
    prettyInvalidHeaders :: InvalidHeaders HandledSynthesized -> Builder
    """  #106 (line in Coconut source)
    return b"".join([_pretty(x) + b"\n" for x in invalid])  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyInvalidHeaders)  #103 (line in Coconut source)


def statusInvalidHeaders(invalid: _coconut.typing.Sequence[AnyInvalidHeader]) -> Status:  #110 (line in Coconut source)
    """
    statusInvalidHeaders :: InvalidHeaders HandledSynthesized -> Status
    """  #113 (line in Coconut source)
    return [*(  #114 (line in Coconut source)
            x.status.x  #116 (line in Coconut source)
            for x in invalid  #117 (line in Coconut source)
            if not (_coconut.isinstance)(x, UnexpectedHeader) and (isinstance)(x.status, Just)),  #118 (line in Coconut source)
        badRequest400  #120 (line in Coconut source)
        ][0]  #121 (line in Coconut source)


# Fields:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(statusInvalidHeaders)  #110 (line in Coconut source)


class _Field(_coconut.NamedTuple("_Field", [("name", 'bytes'), ("attribute", 'str'), ("build", '_coconut.typing.Callable[[AnyRPC, T.Any], _coconut.typing.Optional[bytes]]'), ("parse", '_coconut.typing.Callable[[AnyRPC, bytes], Either[str, T.Any]]'), ("status", 'Maybe[Status]')])):  #127 (line in Coconut source)
    __slots__ = ()  #127 (line in Coconut source)
    _coconut_is_data = True  #127 (line in Coconut source)
    __match_args__ = ('name', 'attribute', 'build', 'parse', 'status')  #127 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #127 (line in Coconut source)
    def __eq__(self, other):  #127 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #127 (line in Coconut source)
    def __hash__(self):  #127 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #127 (line in Coconut source)
    if not TYPE_CHECKING:  #127 (line in Coconut source)
        name: bytes  #127 (line in Coconut source)
        attribute: str  #127 (line in Coconut source)
        build: _coconut.typing.Callable[[AnyRPC, T.Any], _coconut.typing.Optional[bytes]]  #127 (line in Coconut source)
        parse: _coconut.typing.Callable[[AnyRPC, bytes], Either[str, T.Any]]  #127 (line in Coconut source)
        status: Maybe[Status]  #127 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #127 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #127 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #127 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #127 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #127 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, attribute, build, parse, status,) = _coconut.data_field_getters(5)  #127 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #127 (line in Coconut source)
    def __new__(cls,  #127 (line in Coconut source)
        name: bytes,  #128 (line in Coconut source)
        attribute: str,  #129 (line in Coconut source)
        # (what's sent, unless it's None; these are also given the procedure)
        build: _coconut.typing.Callable[[AnyRPC, T.Any], _coconut.typing.Optional[bytes]],  #131 (line in Coconut source)
        parse: _coconut.typing.Callable[[AnyRPC, bytes], Either[str, T.Any]],  #132 (line in Coconut source)
        status: Maybe[Status]=nothing):  #133 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name, attribute, build, parse, status))  #127 (line in Coconut source)
    if not TYPE_CHECKING:  #127 (line in Coconut source)
        _coconut_data_defaults = {4: __new__.__defaults__[0]}  #127 (line in Coconut source)
        _field_defaults = {"status": __new__.__defaults__[0]}  #127 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'attribute', 'build', 'parse', 'status'))  #127 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def _trimmed(value: bytes) -> bytes:  #137 (line in Coconut source)
    return _coconut_tail_call_of(value.strip)(b" \t")  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_trimmed)  #137 (line in Coconut source)


if TYPE_CHECKING:  #140 (line in Coconut source)
    @_coconut_tco  #140 (line in Coconut source)
    def _parse_content_type(rpc: AnyRPC, value: bytes) -> Either[str, ContentType]:  #140 (line in Coconut source)

        if value == rpc.rpcContentType:  #142 (line in Coconut source)
            return Right(ContentTypeDefault())  #142 (line in Coconut source)
        prefix = b"application/grpc"  #144 (line in Coconut source)
        reason = (  #145 (line in Coconut source)
            f'Missing "{prefix.decode()}" prefix.' if not value.startswith(prefix)  #146 (line in Coconut source)
            else "Unexpected parameter." if b";" in value  #147 (line in Coconut source)
            else "Invalid subtype." if value[len(prefix):][:1] not in (b"", b"+")  #148 (line in Coconut source)
            else None)  #149 (line in Coconut source)
        return (  #151 (line in Coconut source)
            Right(ContentTypeOverride(value))  #152 (line in Coconut source)
            if reason is None  #153 (line in Coconut source)
            else Left(  #154 (line in Coconut source)
                f'{reason} Expected "application/grpc" or "{rpc.rpcContentType.decode()}", '  #155 (line in Coconut source)
                + 'with "application/grpc+{other_format}" also accepted.'))  #156 (line in Coconut source)


else:  #140 (line in Coconut source)
    @_coconut_tco  #140 (line in Coconut source)
    @_coconut_match_params('0 rpc, value', {"rpc": 'AnyRPC', "value": 'bytes', "return": 'Either[str, ContentType]'})  #140 (line in Coconut source)
    def _parse_content_type(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #140 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #140 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #140 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #140 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #140 (line in Coconut source)
        if not _coconut_match_check_2:  #142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #142 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("rpc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("rpc")  #142 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #142 (line in Coconut source)
                _coconut_match_set_name_rpc = _coconut_match_temp_10  #142 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_11  #142 (line in Coconut source)
                if not _coconut_match_kwargs:  #142 (line in Coconut source)
                    _coconut_match_check_2 = True  #142 (line in Coconut source)
            if _coconut_match_check_2:  #142 (line in Coconut source)
                rpc = _coconut_match_set_name_rpc  #142 (line in Coconut source)
                value = _coconut_match_set_name_value  #142 (line in Coconut source)
                if value == rpc.rpcContentType:  #142 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(ContentTypeDefault())  #142 (line in Coconut source)
                else:  #142 (line in Coconut source)
                    _coconut_match_check_2 = False  #142 (line in Coconut source)

        if not _coconut_match_check_2:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #143 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("rpc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("rpc")  #143 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #143 (line in Coconut source)
                _coconut_match_set_name_rpc = _coconut_match_temp_12  #143 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_13  #143 (line in Coconut source)
                if not _coconut_match_kwargs:  #143 (line in Coconut source)
                    _coconut_match_check_2 = True  #143 (line in Coconut source)
            if _coconut_match_check_2:  #143 (line in Coconut source)
                rpc = _coconut_match_set_name_rpc  #143 (line in Coconut source)
                value = _coconut_match_set_name_value  #143 (line in Coconut source)

                prefix = b"application/grpc"  #144 (line in Coconut source)
                reason = (  #145 (line in Coconut source)
                    f'Missing "{prefix.decode()}" prefix.' if not value.startswith(prefix)  #146 (line in Coconut source)
                    else "Unexpected parameter." if b";" in value  #147 (line in Coconut source)
                    else "Invalid subtype." if value[len(prefix):][:1] not in (b"", b"+")  #148 (line in Coconut source)
                    else None)  #149 (line in Coconut source)
                if reason is None:  #153 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(ContentTypeOverride(value))  #152 (line in Coconut source)
                return _coconut_tail_call_of(Left)(  #154 (line in Coconut source)
                        f'{reason} Expected "application/grpc" or "{rpc.rpcContentType.decode()}", '  #155 (line in Coconut source)
                        + 'with "application/grpc+{other_format}" also accepted.')  #156 (line in Coconut source)



        if _coconut_match_check_2 is False:  #140 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_content_type', _coconut_match_args, _coconut_match_kwargs)  #140 (line in Coconut source)




if TYPE_CHECKING:  #161 (line in Coconut source)
    def _build_message_type(rpc: AnyRPC, tp: MessageType) -> _coconut.typing.Optional[bytes]:  #161 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #161 (line in Coconut source)
            if _coconut.isinstance(tp, MessageTypeDefault) or _coconut.isinstance(tp, MessageTypeOverride):  #161 (line in Coconut source)
                pass  #161 (line in Coconut source)
            else:  #161 (line in Coconut source)
                _coconut.match_must_be_total(tp)  #161 (line in Coconut source)
        if _coconut.isinstance(tp, MessageTypeDefault):  #163 (line in Coconut source)
            return (rpc.rpcMessageType.x if (isinstance)(rpc.rpcMessageType, Just) else None)  #164 (line in Coconut source)
        if _coconut.isinstance(tp, MessageTypeOverride):  #166 (line in Coconut source)
            _coconut_case_tp_1 = tp.messageType  #166 (line in Coconut source)
            return _coconut_case_tp_1  #166 (line in Coconut source)


        raise _coconut.NotImplementedError  #161 (line in Coconut source)
else:  #161 (line in Coconut source)
    @_coconut_match_params('2 rpc, tp', {"rpc": 'AnyRPC', "tp": 'MessageType', "return": '_coconut.typing.Optional[bytes]'})  #161 (line in Coconut source)
    def _build_message_type(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #161 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #161 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #161 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #161 (line in Coconut source)
        if not _coconut_match_check_3:  #163 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("rpc" not in _coconut_match_kwargs):  #163 (line in Coconut source)
                _coconut_match_set_name_rpc = _coconut_match_args[0]  #163 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #163 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, MessageTypeDefault):  #163 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, MessageTypeDefault, 'MessageTypeDefault', 0)  #163 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #163 (line in Coconut source)
                        if not _coconut_match_kwargs:  #163 (line in Coconut source)
                            _coconut_match_check_3 = True  #163 (line in Coconut source)
            if _coconut_match_check_3:  #163 (line in Coconut source)
                rpc = _coconut_match_set_name_rpc  #163 (line in Coconut source)

                return (rpc.rpcMessageType.x if (isinstance)(rpc.rpcMessageType, Just) else None)  #164 (line in Coconut source)

        if not _coconut_match_check_3:  #166 (line in Coconut source)
            if _coconut_match_args_len == 2:  #166 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #166 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, MessageTypeOverride):  #166 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_16, MessageTypeOverride, 'MessageTypeOverride', 1)  #166 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #166 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_17[0]  #166 (line in Coconut source)
                        if not _coconut_match_kwargs:  #166 (line in Coconut source)
                            _coconut_match_check_3 = True  #166 (line in Coconut source)
            if _coconut_match_check_3:  #166 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #166 (line in Coconut source)

                return tp  #166 (line in Coconut source)



        if _coconut_match_check_3 is False:  #161 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _build_message_type', _coconut_match_args, _coconut_match_kwargs)  #161 (line in Coconut source)




@_coconut_tco  #169 (line in Coconut source)
def _parse_message_type(rpc: AnyRPC, value: bytes) -> Either[str, MessageType]:  #169 (line in Coconut source)
    return _coconut_tail_call_of(Right)(  #169 (line in Coconut source)
        MessageTypeDefault()  #170 (line in Coconut source)
        if rpc.rpcMessageType == Just(value)  #171 (line in Coconut source)
        else MessageTypeOverride(value))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_message_type)  #169 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def _list(_rpc: AnyRPC, value: bytes) -> Either[str, T.Tuple[str, ...]]:  #176 (line in Coconut source)
    _coconut_where_names_0 = tuple([  #178 (line in Coconut source)
        name for name in map(((lambda _coconut_obj: _coconut_obj.strip()) if TYPE_CHECKING else _coconut.operator.methodcaller("strip")), value.decode("latin-1").split(",")) if name])  #179 (line in Coconut source)


    if _coconut_where_names_0:  #177 (line in Coconut source)
        return _coconut_tail_call_of(Right)(_coconut_where_names_0)  #177 (line in Coconut source)
    return _coconut_tail_call_of(Left)("Expected at least one name")  #177 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list)  #176 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def _number(what: str, _rpc: AnyRPC, value: bytes) -> Either[str, int]:  #183 (line in Coconut source)
    if value.isdigit():  #184 (line in Coconut source)
        return _coconut_tail_call_of(Right)(int(value))  #184 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"{what}: invalid {value!r}")  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #183 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #188 (line in Coconut source)

def _only(parse: _coconut.typing.Callable[[bytes], Either[T.Any, _coconut_typevar_A_0]]) -> _coconut.typing.Callable[[AnyRPC, bytes], Either[str, _coconut_typevar_A_0]]:  #188 (line in Coconut source)
    return (lambda _rpc, value: _as_text(parse(value)))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_only)  #188 (line in Coconut source)


if TYPE_CHECKING:  #193 (line in Coconut source)
    @_coconut_tco  #193 (line in Coconut source)
    def _as_text(result: Either[T.Any, T.Any]) -> Either[str, T.Any]:  #193 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #195 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #195 (line in Coconut source)
            err = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #195 (line in Coconut source)
            return Left(str(err))  #195 (line in Coconut source)
        return result  #196 (line in Coconut source)


else:  #193 (line in Coconut source)
    @_coconut_tco  #193 (line in Coconut source)
    @_coconut_match_params('0 result', {"result": 'Either[T.Any, T.Any]', "return": 'Either[str, T.Any]'})  #193 (line in Coconut source)
    def _as_text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #193 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #193 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #193 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #193 (line in Coconut source)
        if not _coconut_match_check_4:  #195 (line in Coconut source)
            if _coconut_match_args_len == 1:  #195 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #195 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #195 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Left, 'Left', 1)  # type: _coconut_matched_fields  #195 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #195 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_19[0]  #195 (line in Coconut source)
                        if not _coconut_match_kwargs:  #195 (line in Coconut source)
                            _coconut_match_check_4 = True  #195 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #195 (line in Coconut source)
                        _coconut_match_check_4 = None  #195 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_18, Left, 'Left', 1, ())  #195 (line in Coconut source)
            if _coconut_match_check_4:  #195 (line in Coconut source)
                err = _coconut_match_set_name_err  #195 (line in Coconut source)

                return _coconut_tail_call_of(Left)(str(err))  #195 (line in Coconut source)

        if not _coconut_match_check_4:  #196 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("result" in _coconut_match_kwargs)):  #196 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("result")  #196 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_20  #196 (line in Coconut source)
                if not _coconut_match_kwargs:  #196 (line in Coconut source)
                    _coconut_match_check_4 = True  #196 (line in Coconut source)
            if _coconut_match_check_4:  #196 (line in Coconut source)
                result = _coconut_match_set_name_result  #196 (line in Coconut source)

                return result  #196 (line in Coconut source)



        if not _coconut_match_check_4:  #193 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_text', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_0)  #193 (line in Coconut source)




def _just(build: _coconut.typing.Callable[[T.Any], bytes]) -> _coconut.typing.Callable[[AnyRPC, T.Any], bytes]:  #199 (line in Coconut source)
    return lambda _rpc, x: build(x)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_just)  #199 (line in Coconut source)


_CONTENT_TYPE: _coconut.typing.Callable[[str], _Field] = lambda attribute: _Field(  #202 (line in Coconut source)
    b"content-type",  #203 (line in Coconut source)
    attribute,  #204 (line in Coconut source)
    chooseContentType,  #205 (line in Coconut source)
    _parse_content_type,  #206 (line in Coconut source)
    Just(unsupportedMediaType415))  #207 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #202 (line in Coconut source)

_ENCODINGS: _coconut.typing.Callable[[str], T.Tuple[_Field, ...]] = lambda prefix: (  #210 (line in Coconut source)
    _Field(  #211 (line in Coconut source)
        b"grpc-encoding",  #212 (line in Coconut source)
        f"{prefix}Compression",  #213 (line in Coconut source)
        _just(((lambda _coconut_obj: _coconut_obj.encode()) if TYPE_CHECKING else _coconut.operator.methodcaller("encode"))),  #214 (line in Coconut source)
        _only(lambda value: Right(value.decode("latin-1")))),  #215 (line in Coconut source)
    _Field(  #217 (line in Coconut source)
        b"grpc-accept-encoding",  #218 (line in Coconut source)
        f"{prefix}AcceptCompression",  #219 (line in Coconut source)
        _just(lambda names: ",".join(names).encode()),  #220 (line in Coconut source)
        _list))  #221 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #210 (line in Coconut source)


# Requests:


class RequestHeaders(_coconut.NamedTuple("RequestHeaders", [("requestTimeout", 'Maybe[Timeout]'), ("requestCompression", 'Maybe[CompressionId]'), ("requestAcceptCompression", 'Maybe[_coconut.typing.Sequence[CompressionId]]'), ("requestContentType", 'Maybe[ContentType]'), ("requestMessageType", 'Maybe[MessageType]'), ("requestUserAgent", 'Maybe[bytes]'), ("requestIncludeTE", 'bool'), ("requestTraceContext", 'Maybe[TraceContext]'), ("requestPreviousRpcAttempts", 'Maybe[int]'), ("requestMetadata", '_coconut.typing.Sequence[CustomMetadata]'), ("requestInvalid", '_coconut.typing.Sequence[AnyInvalidHeader]')])):  #229 (line in Coconut source)
    """
    data RequestHeaders = RequestHeaders {
        requestTimeout :: Maybe Timeout,
        requestCompression :: Maybe CompressionId,      -- of the inputs
        requestAcceptCompression :: Maybe (NonEmpty CompressionId),
        requestContentType :: Maybe ContentType,
        requestMessageType :: Maybe MessageType,
        requestUserAgent :: Maybe ByteString,
        requestIncludeTE :: Bool,                       -- that it knows trailers
        requestTraceContext :: Maybe TraceContext,
        requestPreviousRpcAttempts :: Maybe Int,
        requestMetadata :: [CustomMetadata],
        requestInvalid :: [InvalidHeader]               -- (what couldn't be read)
    }
    """  #256 (line in Coconut source)
    __slots__ = ()  #229 (line in Coconut source)
    _coconut_is_data = True  #229 (line in Coconut source)
    __match_args__ = ('requestTimeout', 'requestCompression', 'requestAcceptCompression', 'requestContentType', 'requestMessageType', 'requestUserAgent', 'requestIncludeTE', 'requestTraceContext', 'requestPreviousRpcAttempts', 'requestMetadata', 'requestInvalid')  #229 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #229 (line in Coconut source)
    def __eq__(self, other):  #229 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #229 (line in Coconut source)
    def __hash__(self):  #229 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #229 (line in Coconut source)
    if not TYPE_CHECKING:  #229 (line in Coconut source)
        requestTimeout: Maybe[Timeout]  #229 (line in Coconut source)
        requestCompression: Maybe[CompressionId]  #229 (line in Coconut source)
        requestAcceptCompression: Maybe[_coconut.typing.Sequence[CompressionId]]  #229 (line in Coconut source)
        requestContentType: Maybe[ContentType]  #229 (line in Coconut source)
        requestMessageType: Maybe[MessageType]  #229 (line in Coconut source)
        requestUserAgent: Maybe[bytes]  #229 (line in Coconut source)
        requestIncludeTE: bool  #229 (line in Coconut source)
        requestTraceContext: Maybe[TraceContext]  #229 (line in Coconut source)
        requestPreviousRpcAttempts: Maybe[int]  #229 (line in Coconut source)
        requestMetadata: _coconut.typing.Sequence[CustomMetadata]  #229 (line in Coconut source)
        requestInvalid: _coconut.typing.Sequence[AnyInvalidHeader]  #229 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #229 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #229 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #229 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #229 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #229 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (requestTimeout, requestCompression, requestAcceptCompression, requestContentType, requestMessageType, requestUserAgent, requestIncludeTE, requestTraceContext, requestPreviousRpcAttempts, requestMetadata, requestInvalid,) = _coconut.data_field_getters(11)  #229 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #229 (line in Coconut source)
    def __new__(cls,  #229 (line in Coconut source)
        requestTimeout: Maybe[Timeout]=nothing,  #230 (line in Coconut source)
        requestCompression: Maybe[CompressionId]=nothing,  #231 (line in Coconut source)
        requestAcceptCompression: Maybe[_coconut.typing.Sequence[CompressionId]]=nothing,  #232 (line in Coconut source)
        requestContentType: Maybe[ContentType]=nothing,  #233 (line in Coconut source)
        requestMessageType: Maybe[MessageType]=nothing,  #234 (line in Coconut source)
        requestUserAgent: Maybe[bytes]=nothing,  #235 (line in Coconut source)
        requestIncludeTE: bool=False,  #236 (line in Coconut source)
        requestTraceContext: Maybe[TraceContext]=nothing,  #237 (line in Coconut source)
        requestPreviousRpcAttempts: Maybe[int]=nothing,  #238 (line in Coconut source)
        requestMetadata: _coconut.typing.Sequence[CustomMetadata]=(),  #239 (line in Coconut source)
        requestInvalid: _coconut.typing.Sequence[AnyInvalidHeader]=()):  #240 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (requestTimeout, requestCompression, requestAcceptCompression, requestContentType, requestMessageType, requestUserAgent, requestIncludeTE, requestTraceContext, requestPreviousRpcAttempts, requestMetadata, requestInvalid))  #229 (line in Coconut source)
    if not TYPE_CHECKING:  #229 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10]}  #229 (line in Coconut source)
        _field_defaults = {"requestTimeout": __new__.__defaults__[0], "requestCompression": __new__.__defaults__[1], "requestAcceptCompression": __new__.__defaults__[2], "requestContentType": __new__.__defaults__[3], "requestMessageType": __new__.__defaults__[4], "requestUserAgent": __new__.__defaults__[5], "requestIncludeTE": __new__.__defaults__[6], "requestTraceContext": __new__.__defaults__[7], "requestPreviousRpcAttempts": __new__.__defaults__[8], "requestMetadata": __new__.__defaults__[9], "requestInvalid": __new__.__defaults__[10]}  #229 (line in Coconut source)
    __record_syntax__ = True  #257 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('requestTimeout', 'requestCompression', 'requestAcceptCompression', 'requestContentType', 'requestMessageType', 'requestUserAgent', 'requestIncludeTE', 'requestTraceContext', 'requestPreviousRpcAttempts', 'requestMetadata', 'requestInvalid'))  #257 (line in Coconut source)

_REQUEST: T.Tuple[_Field, ...] = (  #260 (line in Coconut source)
    _Field(b"grpc-timeout", "requestTimeout", _just(buildTimeout), _only(parseTimeout)),  #261 (line in Coconut source)
    _Field(  #262 (line in Coconut source)
        b"te",  #263 (line in Coconut source)
        "requestIncludeTE",  #264 (line in Coconut source)
        _just(lambda _: b"trailers"),  #265 (line in Coconut source)
        _only(lambda value: (  #266 (line in Coconut source)
            Right(True) if value == b"trailers" else Left('Expected "trailers".')))),  #267 (line in Coconut source)
    _CONTENT_TYPE("requestContentType"),  #270 (line in Coconut source)
    _Field(  #271 (line in Coconut source)
        b"grpc-message-type",  #272 (line in Coconut source)
        "requestMessageType",  #273 (line in Coconut source)
        _build_message_type,  #274 (line in Coconut source)
        _parse_message_type),  #275 (line in Coconut source)
    *_ENCODINGS("request"),  #277 (line in Coconut source)
    _Field(b"user-agent", "requestUserAgent", _just(ident), _only(Right)),  #278 (line in Coconut source)
    _Field(  #279 (line in Coconut source)
        b"grpc-trace-bin",  #280 (line in Coconut source)
        "requestTraceContext",  #281 (line in Coconut source)
        _just(_coconut_base_compose(buildTraceContext, (buildBinaryValue, 0, False))),  #282 (line in Coconut source)
        _only(lambda value: parseBinaryValue(value).__bind__(parseTraceContext))),  #283 (line in Coconut source)
    _Field(  #285 (line in Coconut source)
        b"grpc-previous-rpc-attempts",  #286 (line in Coconut source)
        "requestPreviousRpcAttempts",  #287 (line in Coconut source)
        _just(lambda n: str(n).encode()),  #288 (line in Coconut source)
        _coconut_partial(_number, "grpc-previous-rpc-attempts")))  #289 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #260 (line in Coconut source)


def _built(  #294 (line in Coconut source)
    fields: _coconut.typing.Sequence[_Field],  #295 (line in Coconut source)
    rpc: AnyRPC,  #296 (line in Coconut source)
    record: T.Any,  #297 (line in Coconut source)
    metadata: _coconut.typing.Sequence[CustomMetadata]) -> _coconut.typing.Sequence[Header]:  #298 (line in Coconut source)
    return [*(  #300 (line in Coconut source)
            (mk(field.name), value)  #302 (line in Coconut source)
            for field in fields  #303 (line in Coconut source)
            for given in [getattr(record, field.attribute),] if  #304 (line in Coconut source)
            # (a status is a number here, also if it's 0)
            not (isinstance)(given, Nothing) and given is not False  #306 (line in Coconut source)
            for value in [  #307 (line in Coconut source)
                field.build(rpc, given.x if (isinstance)(given, Just) else given),]  #308 (line in Coconut source)
            if value is not None),  #310 (line in Coconut source)
        *map(buildCustomMetadata, metadata)]  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_built)  #294 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def buildRequestHeaders(rpc: AnyRPC, headers: RequestHeaders) -> _coconut.typing.Sequence[Header]:  #316 (line in Coconut source)
    """
    buildRequestHeaders :: IsRPC rpc => Proxy rpc -> RequestHeaders -> [Header]
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(_built)(_REQUEST, rpc, headers, headers.requestMetadata)  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildRequestHeaders)  #316 (line in Coconut source)


class _Read(_coconut.NamedTuple("_Read", [("fields", 'T.Mapping[str, T.Any]'), ("metadata", 'T.Tuple[CustomMetadata, ...]'), ("invalid", 'T.Tuple[AnyInvalidHeader, ...]')])):  #323 (line in Coconut source)
    __slots__ = ()  #323 (line in Coconut source)
    _coconut_is_data = True  #323 (line in Coconut source)
    __match_args__ = ('fields', 'metadata', 'invalid')  #323 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #323 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #323 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #323 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #323 (line in Coconut source)
    def __eq__(self, other):  #323 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #323 (line in Coconut source)
    def __hash__(self):  #323 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #323 (line in Coconut source)
    if not TYPE_CHECKING:  #323 (line in Coconut source)
        fields: T.Mapping[str, T.Any]  #323 (line in Coconut source)
        metadata: T.Tuple[CustomMetadata, ...]  #323 (line in Coconut source)
        invalid: T.Tuple[AnyInvalidHeader, ...]  #323 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #323 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #323 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #323 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #323 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #323 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fields, metadata, invalid,) = _coconut.data_field_getters(3)  #323 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #323 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fields', 'metadata', 'invalid'))  #323 (line in Coconut source)


def _parsed(fields: _coconut.typing.Sequence[_Field], rpc: AnyRPC, headers: _coconut.typing.Iterable[Header]) -> _Read:  #330 (line in Coconut source)
    _coconut_where_known_0 = {field.name: field for field in fields}  #332 (line in Coconut source)


    return reduce(_coconut_partial(_with_header, _coconut_where_known_0, rpc), headers, _Read(_coconut_frozendict(), (), ()))  #331 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #330 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def _with_header(  #335 (line in Coconut source)
    known: T.Mapping[bytes, _Field],  #336 (line in Coconut source)
    rpc: AnyRPC,  #337 (line in Coconut source)
    before: _Read,  #338 (line in Coconut source)
    header: Header  #339 (line in Coconut source)
    ) -> _Read:  #340 (line in Coconut source)
    name = header[0].foldedCase  #341 (line in Coconut source)
    value = _trimmed(header[1])  #342 (line in Coconut source)
    field = known.get(name)  #343 (line in Coconut source)
    result = (  #344 (line in Coconut source)
        parseCustomMetadata((header[0], value)) if field is None  #345 (line in Coconut source)
        else field.parse(rpc, value))  #346 (line in Coconut source)
    _coconut_case_match_to_0 = result  #348 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #349 (line in Coconut source)
    if TYPE_CHECKING:  #349 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #349 (line in Coconut source)
        _coconut_match_set_name_reason = _coconut.unmatched  #349 (line in Coconut source)
        reason = _coconut.unmatched  #349 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #349 (line in Coconut source)
        _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #349 (line in Coconut source)
        if _coconut_match_temp_21 is not None:  #349 (line in Coconut source)
            _coconut_match_set_name_reason = _coconut_match_temp_21[0]  #349 (line in Coconut source)
            _coconut_case_match_check_0 = True  #349 (line in Coconut source)
    if _coconut_case_match_check_0:  #349 (line in Coconut source)
        reason = _coconut_match_set_name_reason  #349 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #349 (line in Coconut source)
        status = nothing if field is None else field.status  #350 (line in Coconut source)
        return _coconut_tail_call_of(before._replace)(  #351 (line in Coconut source)
            invalid=before.invalid + (InvalidHeader(status, name, value, reason),))  #352 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #354 (line in Coconut source)
        if TYPE_CHECKING:  #354 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #354 (line in Coconut source)
            _coconut_match_set_name_read = _coconut.unmatched  #354 (line in Coconut source)
            read = _coconut.unmatched  #354 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #354 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #354 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #354 (line in Coconut source)
                _coconut_match_set_name_read = _coconut_match_temp_22[0]  #354 (line in Coconut source)
                _coconut_case_match_check_0 = True  #354 (line in Coconut source)
        if _coconut_case_match_check_0:  #354 (line in Coconut source)
            read = _coconut_match_set_name_read  #354 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #354 (line in Coconut source)
            if field is None:  #356 (line in Coconut source)
                return _coconut_tail_call_of(before._replace)(metadata=before.metadata + (read,))  #356 (line in Coconut source)
            return _coconut_tail_call_of(before._replace)(fields={  #357 (line in Coconut source)
                    **before.fields,  #358 (line in Coconut source)
                    field.attribute: read if read is True else Just(read)})  #359 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #348 (line in Coconut source)
        if TYPE_CHECKING:  #348 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #348 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #348 (line in Coconut source)
                _coconut.match_already_handled()  #348 (line in Coconut source)
            else:  #348 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #348 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #348 (line in Coconut source)
            assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Left, 1)[0] or Left, _coconut.unhandled_data_type(Right, 1)[0] or Right))  #348 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_header)  #335 (line in Coconut source)


def parseRequestHeaders(rpc: AnyRPC, headers: _coconut.typing.Iterable[Header]) -> RequestHeaders:  #364 (line in Coconut source)
    """
    parseRequestHeaders' :: IsRPC rpc => Proxy rpc -> [Header] -> RequestHeaders'
    """  #367 (line in Coconut source)
    _coconut_where_read_0 = _parsed(_REQUEST, rpc, headers)  #378 (line in Coconut source)


    return RequestHeaders(  #368 (line in Coconut source)
        **{"requestMessageType": Just(MessageTypeDefault()), **_coconut_where_read_0.fields}  #369 (line in Coconut source)
        if rpc.rpcMessageType == nothing  #370 (line in Coconut source)
        else _coconut_where_read_0.fields,  #371 (line in Coconut source)
        requestMetadata=_coconut_where_read_0.metadata,  #372 (line in Coconut source)
        requestInvalid=_coconut_where_read_0.invalid + (  #373 (line in Coconut source)
            () if _has(headers, b"content-type")  #374 (line in Coconut source)
            else (MissingHeader(Just(unsupportedMediaType415), b"content-type"),)))  #375 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRequestHeaders)  #364 (line in Coconut source)


def _has(headers: _coconut.typing.Iterable[Header], name: bytes) -> bool:  #381 (line in Coconut source)
    return any(  #381 (line in Coconut source)
        (header[0].foldedCase == name for header in headers))  #382 (line in Coconut source)


# Responses:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has)  #381 (line in Coconut source)


class ResponseHeaders(_coconut.NamedTuple("ResponseHeaders", [("responseCompression", 'Maybe[CompressionId]'), ("responseAcceptCompression", 'Maybe[_coconut.typing.Sequence[CompressionId]]'), ("responseContentType", 'Maybe[ContentType]'), ("responseTrailerNames", 'Maybe[_coconut.typing.Sequence[str]]'), ("responseMetadata", '_coconut.typing.Sequence[CustomMetadata]'), ("responseInvalid", '_coconut.typing.Sequence[AnyInvalidHeader]')])):  #389 (line in Coconut source)
    """
    data ResponseHeaders = ResponseHeaders {
        responseCompression :: Maybe CompressionId,     -- of the outputs
        responseAcceptCompression :: Maybe (NonEmpty CompressionId),
        responseContentType :: Maybe ContentType,
        responseTrailerNames :: Maybe [HeaderName],
        responseMetadata :: [CustomMetadata],
        responseInvalid :: [InvalidHeader]              -- (what couldn't be read)
    }
    """  #406 (line in Coconut source)
    __slots__ = ()  #389 (line in Coconut source)
    _coconut_is_data = True  #389 (line in Coconut source)
    __match_args__ = ('responseCompression', 'responseAcceptCompression', 'responseContentType', 'responseTrailerNames', 'responseMetadata', 'responseInvalid')  #389 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #389 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #389 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #389 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #389 (line in Coconut source)
    def __eq__(self, other):  #389 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #389 (line in Coconut source)
    def __hash__(self):  #389 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #389 (line in Coconut source)
    if not TYPE_CHECKING:  #389 (line in Coconut source)
        responseCompression: Maybe[CompressionId]  #389 (line in Coconut source)
        responseAcceptCompression: Maybe[_coconut.typing.Sequence[CompressionId]]  #389 (line in Coconut source)
        responseContentType: Maybe[ContentType]  #389 (line in Coconut source)
        responseTrailerNames: Maybe[_coconut.typing.Sequence[str]]  #389 (line in Coconut source)
        responseMetadata: _coconut.typing.Sequence[CustomMetadata]  #389 (line in Coconut source)
        responseInvalid: _coconut.typing.Sequence[AnyInvalidHeader]  #389 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #389 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #389 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #389 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #389 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #389 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (responseCompression, responseAcceptCompression, responseContentType, responseTrailerNames, responseMetadata, responseInvalid,) = _coconut.data_field_getters(6)  #389 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #389 (line in Coconut source)
    def __new__(cls,  #389 (line in Coconut source)
        responseCompression: Maybe[CompressionId]=nothing,  #390 (line in Coconut source)
        responseAcceptCompression: Maybe[_coconut.typing.Sequence[CompressionId]]=nothing,  #391 (line in Coconut source)
        responseContentType: Maybe[ContentType]=nothing,  #392 (line in Coconut source)
        responseTrailerNames: Maybe[_coconut.typing.Sequence[str]]=nothing,  #393 (line in Coconut source)
        responseMetadata: _coconut.typing.Sequence[CustomMetadata]=(),  #394 (line in Coconut source)
        responseInvalid: _coconut.typing.Sequence[AnyInvalidHeader]=()):  #395 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (responseCompression, responseAcceptCompression, responseContentType, responseTrailerNames, responseMetadata, responseInvalid))  #389 (line in Coconut source)
    if not TYPE_CHECKING:  #389 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #389 (line in Coconut source)
        _field_defaults = {"responseCompression": __new__.__defaults__[0], "responseAcceptCompression": __new__.__defaults__[1], "responseContentType": __new__.__defaults__[2], "responseTrailerNames": __new__.__defaults__[3], "responseMetadata": __new__.__defaults__[4], "responseInvalid": __new__.__defaults__[5]}  #389 (line in Coconut source)
    __record_syntax__ = True  #407 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('responseCompression', 'responseAcceptCompression', 'responseContentType', 'responseTrailerNames', 'responseMetadata', 'responseInvalid'))  #407 (line in Coconut source)

_RESPONSE: T.Tuple[_Field, ...] = (  #410 (line in Coconut source)
    _CONTENT_TYPE("responseContentType"),  #411 (line in Coconut source)
    *_ENCODINGS("response"),  #412 (line in Coconut source)
    _Field(  #413 (line in Coconut source)
        b"trailer",  #414 (line in Coconut source)
        "responseTrailerNames",  #415 (line in Coconut source)
        _just(lambda names: ", ".join(names).encode()),  #416 (line in Coconut source)
        _list))  #417 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #410 (line in Coconut source)


def allPotentialTrailers(additional: _coconut.typing.Sequence[str]) -> _coconut.typing.Sequence[str]:  #422 (line in Coconut source)
    """
    allPotentialTrailers :: [HeaderName] -> [HeaderName]
    """  #425 (line in Coconut source)
    return ["grpc-status", "grpc-message", "grpc-retry-pushback-ms", *additional]  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allPotentialTrailers)  #422 (line in Coconut source)


@_coconut_tco  #429 (line in Coconut source)
def buildResponseHeaders(rpc: AnyRPC, headers: ResponseHeaders) -> _coconut.typing.Sequence[Header]:  #429 (line in Coconut source)
    """
    buildResponseHeaders :: SupportsServerRpc rpc => Proxy rpc -> ResponseHeaders -> [Header]
    """  #432 (line in Coconut source)
    return _coconut_tail_call_of(_built)(_RESPONSE, rpc, headers, headers.responseMetadata)  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildResponseHeaders)  #429 (line in Coconut source)


@_coconut_tco  #436 (line in Coconut source)
def checkContentType(  #436 (line in Coconut source)
    rpc: AnyRPC,  #437 (line in Coconut source)
    headers: _coconut.typing.Iterable[Header]  #438 (line in Coconut source)
    ) -> Either[GrpcException, ContentType]:  #439 (line in Coconut source)
    """An exception if a response's headers don't say that it's to a call."""  #440 (line in Coconut source)
    values = [  #441 (line in Coconut source)
        _trimmed(value) for name, value in headers if name.foldedCase == b"content-type"]  #442 (line in Coconut source)
    found = (  #444 (line in Coconut source)
        _parse_content_type(rpc, values[0])  #445 (line in Coconut source)
        if values  #446 (line in Coconut source)
        else Left("Missing content-type header"))  #447 (line in Coconut source)
    if (isinstance)(found, Left):  #451 (line in Coconut source)
        return _coconut_tail_call_of(Left)(GrpcException(GrpcUnknown(), Just(found.x)))  #450 (line in Coconut source)
    return _coconut_tail_call_of(Right)(found.x)  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkContentType)  #436 (line in Coconut source)


@_coconut_tco  #456 (line in Coconut source)
def parseResponseHeaders(  #456 (line in Coconut source)
    rpc: AnyRPC,  #457 (line in Coconut source)
    headers: _coconut.typing.Iterable[Header]  #458 (line in Coconut source)
    ) -> Either[GrpcException, ResponseHeaders]:  #459 (line in Coconut source)
    """
    parseResponseHeaders' :: IsRPC rpc => Proxy rpc -> [Header] -> Either GrpcException ResponseHeaders'
    -- an exception if it isn't a response to a call at all
    """  #463 (line in Coconut source)
    _coconut_where_tp_0 = checkContentType(rpc, headers)  #471 (line in Coconut source)
    _coconut_where_read_1 = _parsed(_RESPONSE, rpc, headers)  #472 (line in Coconut source)


    # Trailers:


    if (isinstance)(_coconut_where_tp_0, Left):  #466 (line in Coconut source)
        return _coconut_tail_call_of(Left)(_coconut_where_tp_0.x)  #465 (line in Coconut source)
    return _coconut_tail_call_of(Right)(ResponseHeaders(  #467 (line in Coconut source)
            **_coconut_where_read_1.fields, responseMetadata=_coconut_where_read_1.metadata, responseInvalid=_coconut_where_read_1.invalid))  #468 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseResponseHeaders)  #456 (line in Coconut source)


@deriving(Ord)  #478 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Pushback'))  #479 (line in Coconut source)
class _coconut_union_Pushback(_coconut.union_base):  #479 (line in Coconut source)
    """
    data Pushback = RetryAfter Word | DoNotRetry
    -- when to try again, in milliseconds
    """  #483 (line in Coconut source)
    __slots__ = ()  #479 (line in Coconut source)
    if TYPE_CHECKING:  #479 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[RetryAfter], _coconut.typing.Type[DoNotRetry]], ...]]'  #479 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Pushback]]'  #479 (line in Coconut source)
    else:  #479 (line in Coconut source)
        _coconut_union_variants = ('RetryAfter', 'DoNotRetry')  #479 (line in Coconut source)
class RetryAfter(_coconut_union_Pushback, _coconut.NamedTuple("RetryAfter", [("millis", 'int')]), _coconut.union_variant):  #484 (line in Coconut source)
    __slots__ = ()  #484 (line in Coconut source)
    _coconut_is_data = True  #484 (line in Coconut source)
    __match_args__ = ('millis',)  #484 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #484 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #484 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #484 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #484 (line in Coconut source)
    def __eq__(self, other):  #484 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #484 (line in Coconut source)
    def __hash__(self):  #484 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #484 (line in Coconut source)
    if not TYPE_CHECKING:  #484 (line in Coconut source)
        millis: int  #484 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #484 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #484 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #484 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #484 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #484 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (millis,) = _coconut.data_field_getters(1)  #484 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #484 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('millis',))  #484 (line in Coconut source)
class DoNotRetry(_coconut_union_Pushback, _coconut.collections.namedtuple("DoNotRetry", ()), _coconut.union_variant):  #485 (line in Coconut source)
    __slots__ = ()  #485 (line in Coconut source)
    _coconut_is_data = True  #485 (line in Coconut source)
    __match_args__ = ()  #485 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #485 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #485 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #485 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #485 (line in Coconut source)
    def __eq__(self, other):  #485 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #485 (line in Coconut source)
    def __hash__(self):  #485 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #485 (line in Coconut source)
    if not TYPE_CHECKING:  #485 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #485 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #485 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #485 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #485 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #485 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #485 (line in Coconut source)



if TYPE_CHECKING:  #479 (line in Coconut source)
    Pushback: _coconut.typing.TypeAlias = RetryAfter | DoNotRetry  #479 (line in Coconut source)
else:  #479 (line in Coconut source)
    _coconut_union_Pushback.__union_variants__ = (RetryAfter, DoNotRetry)  #479 (line in Coconut source)
    _coconut_union_Pushback.__union__ = _coconut_union_Pushback  #479 (line in Coconut source)
    Pushback = _coconut_union_Pushback  #479 (line in Coconut source)

if TYPE_CHECKING:  #488 (line in Coconut source)
    @_coconut_tco  #488 (line in Coconut source)
    def buildPushback(pushback: Pushback) -> bytes:  #488 (line in Coconut source)
        """
    buildPushback :: Pushback -> ByteString
    """  #488 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #488 (line in Coconut source)
            if _coconut.isinstance(pushback, RetryAfter) or _coconut.isinstance(pushback, DoNotRetry):  #488 (line in Coconut source)
                pass  #488 (line in Coconut source)
            else:  #488 (line in Coconut source)
                _coconut.match_must_be_total(pushback)  #488 (line in Coconut source)
        if _coconut.isinstance(pushback, RetryAfter):  #493 (line in Coconut source)
            n = pushback.millis  #493 (line in Coconut source)
            return str(n).encode()  #493 (line in Coconut source)
        if _coconut.isinstance(pushback, DoNotRetry):  #494 (line in Coconut source)
            return b"-1"  #494 (line in Coconut source)


        raise _coconut.NotImplementedError  #488 (line in Coconut source)
else:  #488 (line in Coconut source)
    @_coconut_tco  #488 (line in Coconut source)
    @_coconut_match_params('1 pushback', {"pushback": 'Pushback', "return": 'bytes'})  #488 (line in Coconut source)
    def buildPushback(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #488 (line in Coconut source)
        """
    buildPushback :: Pushback -> ByteString
    """  #488 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #488 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #488 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #488 (line in Coconut source)
        if not _coconut_match_check_5:  #493 (line in Coconut source)
            if _coconut_match_args_len == 1:  #493 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #493 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, RetryAfter):  #493 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_data_fields(_coconut_match_temp_23, RetryAfter, 'RetryAfter', 1)  #493 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #493 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_24[0]  #493 (line in Coconut source)
                        if not _coconut_match_kwargs:  #493 (line in Coconut source)
                            _coconut_match_check_5 = True  #493 (line in Coconut source)
            if _coconut_match_check_5:  #493 (line in Coconut source)
                n = _coconut_match_set_name_n  #493 (line in Coconut source)

                return _coconut_tail_call_of(str(n).encode)()  #493 (line in Coconut source)

        if not _coconut_match_check_5:  #494 (line in Coconut source)
            if _coconut_match_args_len == 1:  #494 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #494 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, DoNotRetry):  #494 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_match_temp_25, DoNotRetry, 'DoNotRetry', 0)  #494 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #494 (line in Coconut source)
                        if not _coconut_match_kwargs:  #494 (line in Coconut source)
                            _coconut_match_check_5 = True  #494 (line in Coconut source)
            if _coconut_match_check_5:  #494 (line in Coconut source)

                return b"-1"  #494 (line in Coconut source)



        if _coconut_match_check_5 is False:  #488 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def buildPushback', _coconut_match_args, _coconut_match_kwargs)  #488 (line in Coconut source)




def parsePushback(value: bytes) -> Pushback:  #497 (line in Coconut source)
    """
    parsePushback :: ByteString -> Pushback
    -- anything but a number means not to
    """  #501 (line in Coconut source)
    return RetryAfter(int(value)) if value.isdigit() else DoNotRetry()  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsePushback)  #497 (line in Coconut source)


class ProperTrailers(_coconut.NamedTuple("ProperTrailers", [("properTrailersGrpcStatus", 'GrpcStatus'), ("properTrailersGrpcMessage", 'Maybe[str]'), ("properTrailersStatusDetails", 'Maybe[bytes]'), ("properTrailersPushback", 'Maybe[Pushback]'), ("properTrailersMetadata", '_coconut.typing.Sequence[CustomMetadata]'), ("properTrailersInvalid", '_coconut.typing.Sequence[AnyInvalidHeader]')])):  #505 (line in Coconut source)
    """
    data ProperTrailers = ProperTrailers {
        properTrailersGrpcStatus :: GrpcStatus,
        properTrailersGrpcMessage :: Maybe Text,
        properTrailersStatusDetails :: Maybe ByteString,
        properTrailersPushback :: Maybe Pushback,
        properTrailersMetadata :: [CustomMetadata],
        properTrailersInvalid :: [InvalidHeader]    -- (what couldn't be read)
    }
    -- how a call ended. Without any messages, these are in the head of the
    --  response (which Haskell has another type for, TrailersOnly)
    """  #524 (line in Coconut source)
    __slots__ = ()  #505 (line in Coconut source)
    _coconut_is_data = True  #505 (line in Coconut source)
    __match_args__ = ('properTrailersGrpcStatus', 'properTrailersGrpcMessage', 'properTrailersStatusDetails', 'properTrailersPushback', 'properTrailersMetadata', 'properTrailersInvalid')  #505 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #505 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #505 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #505 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #505 (line in Coconut source)
    def __eq__(self, other):  #505 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #505 (line in Coconut source)
    def __hash__(self):  #505 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #505 (line in Coconut source)
    if not TYPE_CHECKING:  #505 (line in Coconut source)
        properTrailersGrpcStatus: GrpcStatus  #505 (line in Coconut source)
        properTrailersGrpcMessage: Maybe[str]  #505 (line in Coconut source)
        properTrailersStatusDetails: Maybe[bytes]  #505 (line in Coconut source)
        properTrailersPushback: Maybe[Pushback]  #505 (line in Coconut source)
        properTrailersMetadata: _coconut.typing.Sequence[CustomMetadata]  #505 (line in Coconut source)
        properTrailersInvalid: _coconut.typing.Sequence[AnyInvalidHeader]  #505 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #505 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #505 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #505 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #505 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #505 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (properTrailersGrpcStatus, properTrailersGrpcMessage, properTrailersStatusDetails, properTrailersPushback, properTrailersMetadata, properTrailersInvalid,) = _coconut.data_field_getters(6)  #505 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #505 (line in Coconut source)
    def __new__(cls,  #505 (line in Coconut source)
        properTrailersGrpcStatus: GrpcStatus=nothing,  #506 (line in Coconut source)
        properTrailersGrpcMessage: Maybe[str]=nothing,  #507 (line in Coconut source)
        properTrailersStatusDetails: Maybe[bytes]=nothing,  #508 (line in Coconut source)
        properTrailersPushback: Maybe[Pushback]=nothing,  #509 (line in Coconut source)
        properTrailersMetadata: _coconut.typing.Sequence[CustomMetadata]=(),  #510 (line in Coconut source)
        properTrailersInvalid: _coconut.typing.Sequence[AnyInvalidHeader]=()):  #511 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (properTrailersGrpcStatus, properTrailersGrpcMessage, properTrailersStatusDetails, properTrailersPushback, properTrailersMetadata, properTrailersInvalid))  #505 (line in Coconut source)
    if not TYPE_CHECKING:  #505 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #505 (line in Coconut source)
        _field_defaults = {"properTrailersGrpcStatus": __new__.__defaults__[0], "properTrailersGrpcMessage": __new__.__defaults__[1], "properTrailersStatusDetails": __new__.__defaults__[2], "properTrailersPushback": __new__.__defaults__[3], "properTrailersMetadata": __new__.__defaults__[4], "properTrailersInvalid": __new__.__defaults__[5]}  #505 (line in Coconut source)
    __record_syntax__ = True  #525 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('properTrailersGrpcStatus', 'properTrailersGrpcMessage', 'properTrailersStatusDetails', 'properTrailersPushback', 'properTrailersMetadata', 'properTrailersInvalid'))  #525 (line in Coconut source)

class _RawTrailers(_coconut.NamedTuple("_RawTrailers", [("status", 'GrpcStatus'), ("message", 'Maybe[str]'), ("details", 'Maybe[bytes]'), ("pushback", 'Maybe[Pushback]'), ("contentType", 'Maybe[ContentType]')])):  #528 (line in Coconut source)
    __slots__ = ()  #528 (line in Coconut source)
    _coconut_is_data = True  #528 (line in Coconut source)
    __match_args__ = ('status', 'message', 'details', 'pushback', 'contentType')  #528 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #528 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #528 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #528 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #528 (line in Coconut source)
    def __eq__(self, other):  #528 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #528 (line in Coconut source)
    def __hash__(self):  #528 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #528 (line in Coconut source)
    if not TYPE_CHECKING:  #528 (line in Coconut source)
        status: GrpcStatus  #528 (line in Coconut source)
        message: Maybe[str]  #528 (line in Coconut source)
        details: Maybe[bytes]  #528 (line in Coconut source)
        pushback: Maybe[Pushback]  #528 (line in Coconut source)
        contentType: Maybe[ContentType]  #528 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #528 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #528 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #528 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #528 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #528 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (status, message, details, pushback, contentType,) = _coconut.data_field_getters(5)  #528 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #528 (line in Coconut source)
    def __new__(cls,  #528 (line in Coconut source)
        status: GrpcStatus,  #529 (line in Coconut source)
        message: Maybe[str],  #530 (line in Coconut source)
        details: Maybe[bytes],  #531 (line in Coconut source)
        pushback: Maybe[Pushback],  #532 (line in Coconut source)
        contentType: Maybe[ContentType]=nothing):  #533 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (status, message, details, pushback, contentType))  #528 (line in Coconut source)
    if not TYPE_CHECKING:  #528 (line in Coconut source)
        _coconut_data_defaults = {4: __new__.__defaults__[0]}  #528 (line in Coconut source)
        _field_defaults = {"contentType": __new__.__defaults__[0]}  #528 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('status', 'message', 'details', 'pushback', 'contentType'))  #528 (line in Coconut source)


@_coconut_tco  #537 (line in Coconut source)
def _parse_status(_rpc: AnyRPC, value: bytes) -> Either[str, GrpcStatus]:  #537 (line in Coconut source)
    _coconut_where_status_0 = toGrpcStatus(int(value)) if value.isdigit() else nothing  #542 (line in Coconut source)


    if (isinstance)(_coconut_where_status_0, Just):  #539 (line in Coconut source)
        return _coconut_tail_call_of(Right)(_coconut_where_status_0.x)  #538 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"Invalid status: {value!r}")  #540 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_status)  #537 (line in Coconut source)


_TRAILERS: T.Tuple[_Field, ...] = (  #545 (line in Coconut source)
    _Field(  #546 (line in Coconut source)
        b"content-type",  #547 (line in Coconut source)
        "contentType",  #548 (line in Coconut source)
        chooseContentType,  #549 (line in Coconut source)
        _parse_content_type),  #550 (line in Coconut source)
    _Field(  #552 (line in Coconut source)
        b"grpc-status", "status", _just(lambda n: str(n).encode()), _parse_status),  #553 (line in Coconut source)
    _Field(  #555 (line in Coconut source)
        b"grpc-message",  #556 (line in Coconut source)
        "message",  #557 (line in Coconut source)
        _just(_PercentEncoding.encode),  #558 (line in Coconut source)
        _only(_PercentEncoding.decode)),  #559 (line in Coconut source)
    _Field(  #561 (line in Coconut source)
        b"grpc-status-details-bin",  #562 (line in Coconut source)
        "details",  #563 (line in Coconut source)
        _just(buildBinaryValue),  #564 (line in Coconut source)
        _only(parseBinaryValue)),  #565 (line in Coconut source)
    _Field(  #567 (line in Coconut source)
        b"grpc-retry-pushback-ms",  #568 (line in Coconut source)
        "pushback",  #569 (line in Coconut source)
        _just(buildPushback),  #570 (line in Coconut source)
        _only(lambda value: Right(parsePushback(value)))))  #571 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #545 (line in Coconut source)


@_coconut_tco  #576 (line in Coconut source)
def buildTrailers(  #576 (line in Coconut source)
    rpc: _coconut.typing.Optional[AnyRPC],  #577 (line in Coconut source)
    contentType: Maybe[ContentType],  #578 (line in Coconut source)
    trailers: ProperTrailers) -> _coconut.typing.Sequence[Header]:  #579 (line in Coconut source)
    """
    buildTrailersOnly :: (ContentType -> Maybe ByteString) -> TrailersOnly -> [Header]
    -- without a procedure (if there's none of that name), its type is gRPC's own
    """  #584 (line in Coconut source)
    return _coconut_tail_call_of(_built)(  #585 (line in Coconut source)
        _TRAILERS,  #586 (line in Coconut source)
        T.cast(T.Any, rpc),  #587 (line in Coconut source)
        _RawTrailers(  #588 (line in Coconut source)
            T.cast(T.Any, fromGrpcStatus(trailers.properTrailersGrpcStatus)),  #589 (line in Coconut source)
            trailers.properTrailersGrpcMessage,  #590 (line in Coconut source)
            trailers.properTrailersStatusDetails,  #591 (line in Coconut source)
            trailers.properTrailersPushback, (  #592 (line in Coconut source)
                Just(ContentTypeOverride(b"application/grpc"))  #594 (line in Coconut source)
                if rpc is None and contentType == Just(ContentTypeDefault())  #595 (line in Coconut source)
                else contentType)),  #596 (line in Coconut source)
        trailers.properTrailersMetadata)  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildTrailers)  #576 (line in Coconut source)


@_coconut_tco  #603 (line in Coconut source)
def buildProperTrailers(trailers: ProperTrailers) -> _coconut.typing.Sequence[Header]:  #603 (line in Coconut source)
    """
    buildProperTrailers :: ProperTrailers -> [Header]
    """  #606 (line in Coconut source)
    return _coconut_tail_call_of(buildTrailers)(None, nothing, trailers)  #607 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildProperTrailers)  #603 (line in Coconut source)


def parseProperTrailers(rpc: AnyRPC, headers: _coconut.typing.Iterable[Header]) -> ProperTrailers:  #610 (line in Coconut source)
    """
    parseProperTrailers' :: IsRPC rpc => Proxy rpc -> [Header] -> ProperTrailers'
    """  #613 (line in Coconut source)
    _coconut_where_read_2 = _parsed(_TRAILERS, rpc, headers)  #625 (line in Coconut source)


    return ProperTrailers(  #614 (line in Coconut source)
        fromMaybe(Just(GrpcUnknown()), _coconut_where_read_2.fields.get("status", nothing)),  #615 (line in Coconut source)
        _coconut_where_read_2.fields.get("message", nothing),  #616 (line in Coconut source)
        _coconut_where_read_2.fields.get("details", nothing),  #617 (line in Coconut source)
        _coconut_where_read_2.fields.get("pushback", nothing),  #618 (line in Coconut source)
        _coconut_where_read_2.metadata,  #619 (line in Coconut source)
        _coconut_where_read_2.invalid + (  #620 (line in Coconut source)
            () if _has(headers, b"grpc-status")  #621 (line in Coconut source)
            else (MissingHeader(nothing, b"grpc-status"),)))  #622 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseProperTrailers)  #610 (line in Coconut source)


if TYPE_CHECKING:  #628 (line in Coconut source)
    def _wrong_name(invalid: AnyInvalidHeader) -> bytes:  #628 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #628 (line in Coconut source)
            if _coconut.isinstance(invalid, InvalidHeader) or _coconut.isinstance(invalid, MissingHeader) or _coconut.isinstance(invalid, UnexpectedHeader):  #628 (line in Coconut source)
                pass  #628 (line in Coconut source)
            else:  #628 (line in Coconut source)
                _coconut.match_must_be_total(invalid)  #628 (line in Coconut source)
        if _coconut.isinstance(invalid, InvalidHeader):  #630 (line in Coconut source)
            _coconut_case_name_3 = invalid.name  #630 (line in Coconut source)
            return _coconut_case_name_3  #630 (line in Coconut source)
        if _coconut.isinstance(invalid, MissingHeader):  #631 (line in Coconut source)
            _coconut_case_name_4 = invalid.name  #631 (line in Coconut source)
            return _coconut_case_name_4  #631 (line in Coconut source)
        if _coconut.isinstance(invalid, UnexpectedHeader):  #632 (line in Coconut source)
            _coconut_case_name_5 = invalid.name  #632 (line in Coconut source)
            return _coconut_case_name_5  #632 (line in Coconut source)


        raise _coconut.NotImplementedError  #628 (line in Coconut source)
else:  #628 (line in Coconut source)
    @_coconut_match_params('1 invalid', {"invalid": 'AnyInvalidHeader', "return": 'bytes'})  #628 (line in Coconut source)
    def _wrong_name(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #628 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #628 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #628 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #628 (line in Coconut source)
        if not _coconut_match_check_6:  #630 (line in Coconut source)
            if _coconut_match_args_len == 1:  #630 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #630 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, InvalidHeader):  #630 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is InvalidHeader and _coconut.len(_coconut_match_temp_27) == 4 else _coconut_match_data_fields(_coconut_match_temp_27, InvalidHeader, 'InvalidHeader', 4)  #630 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #630 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_28[1]  #630 (line in Coconut source)
                        if not _coconut_match_kwargs:  #630 (line in Coconut source)
                            _coconut_match_check_6 = True  #630 (line in Coconut source)
            if _coconut_match_check_6:  #630 (line in Coconut source)
                name = _coconut_match_set_name_name  #630 (line in Coconut source)

                return name  #630 (line in Coconut source)

        if not _coconut_match_check_6:  #631 (line in Coconut source)
            if _coconut_match_args_len == 1:  #631 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #631 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, MissingHeader):  #631 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is MissingHeader and _coconut.len(_coconut_match_temp_29) == 2 else _coconut_match_data_fields(_coconut_match_temp_29, MissingHeader, 'MissingHeader', 2)  #631 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #631 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_30[1]  #631 (line in Coconut source)
                        if not _coconut_match_kwargs:  #631 (line in Coconut source)
                            _coconut_match_check_6 = True  #631 (line in Coconut source)
            if _coconut_match_check_6:  #631 (line in Coconut source)
                name = _coconut_match_set_name_name  #631 (line in Coconut source)

                return name  #631 (line in Coconut source)

        if not _coconut_match_check_6:  #632 (line in Coconut source)
            if _coconut_match_args_len == 1:  #632 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #632 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, UnexpectedHeader):  #632 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is UnexpectedHeader and _coconut.len(_coconut_match_temp_31) == 1 else _coconut_match_data_fields(_coconut_match_temp_31, UnexpectedHeader, 'UnexpectedHeader', 1)  #632 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #632 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_32[0]  #632 (line in Coconut source)
                        if not _coconut_match_kwargs:  #632 (line in Coconut source)
                            _coconut_match_check_6 = True  #632 (line in Coconut source)
            if _coconut_match_check_6:  #632 (line in Coconut source)
                name = _coconut_match_set_name_name  #632 (line in Coconut source)

                return name  #632 (line in Coconut source)



        if _coconut_match_check_6 is False:  #628 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _wrong_name', _coconut_match_args, _coconut_match_kwargs)  #628 (line in Coconut source)




@_coconut_tco  #635 (line in Coconut source)
def grpcClassifyTermination(  #635 (line in Coconut source)
    trailers: ProperTrailers  #636 (line in Coconut source)
    ) -> Either[GrpcException, _coconut.typing.Sequence[CustomMetadata]]:  #637 (line in Coconut source)
    """
    grpcClassifyTermination :: ProperTrailers' -> Either GrpcException GrpcNormalTermination
    -- what a call ended with (here, the metadata itself)
    """  #641 (line in Coconut source)
    wrong = [_wrong_name(x) for x in trailers.properTrailersInvalid]  #642 (line in Coconut source)
    metadata = trailers.properTrailersMetadata  #643 (line in Coconut source)
    if b"grpc-status" in wrong:  #644 (line in Coconut source)
        return _coconut_tail_call_of(Left)(GrpcException(  #645 (line in Coconut source)
            GrpcUnknown(), Just("Invalid grpc-status"), nothing, metadata))  #646 (line in Coconut source)
    _coconut_case_match_to_1 = trailers.properTrailersGrpcStatus  #648 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #649 (line in Coconut source)
    if TYPE_CHECKING:  #649 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #649 (line in Coconut source)
        _coconut_match_set_name_err = _coconut.unmatched  #649 (line in Coconut source)
        err = _coconut.unmatched  #649 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #649 (line in Coconut source)
        _coconut_match_temp_33 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #649 (line in Coconut source)
        if _coconut_match_temp_33 is not None:  #649 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_33[0]  #649 (line in Coconut source)
            _coconut_case_match_check_1 = True  #649 (line in Coconut source)
    if _coconut_case_match_check_1:  #649 (line in Coconut source)
        err = _coconut_match_set_name_err  #649 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #649 (line in Coconut source)
        return _coconut_tail_call_of(Left)(GrpcException(  #650 (line in Coconut source)
            err,  #651 (line in Coconut source)
            _message_of(trailers.properTrailersGrpcMessage, [  #652 (line in Coconut source)
                name  #653 (line in Coconut source)
                for name in (b"grpc-message", b"grpc-status-details-bin")  #654 (line in Coconut source)
                if name in wrong]),  #655 (line in Coconut source)
            trailers.properTrailersStatusDetails,  #657 (line in Coconut source)
            metadata))  #658 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #660 (line in Coconut source)
        if TYPE_CHECKING:  #660 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #660 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #660 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #660 (line in Coconut source)
            if _coconut_match_temp_34 is not None:  #660 (line in Coconut source)
                _coconut_case_match_check_1 = True  #660 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #660 (line in Coconut source)
            return _coconut_tail_call_of(Right)(metadata)  #661 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #648 (line in Coconut source)
        if TYPE_CHECKING:  #648 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #648 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #648 (line in Coconut source)
                _coconut.match_already_handled()  #648 (line in Coconut source)
            else:  #648 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #648 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #648 (line in Coconut source)
            assert not _coconut.isinstance(trailers.properTrailersGrpcStatus, (_coconut.unhandled_data_type(Just, 1)[0] or Just, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing))  #648 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(grpcClassifyTermination)  #635 (line in Coconut source)


@_coconut_tco  #664 (line in Coconut source)
def _message_of(message: Maybe[str], wrong: _coconut.typing.Sequence[bytes]) -> Maybe[str]:  #664 (line in Coconut source)
    if wrong:  #669 (line in Coconut source)
        return _coconut_tail_call_of(Just)("\n".join([  #665 (line in Coconut source)
                *([message.x,] if (isinstance)(message, Just) else []),  #666 (line in Coconut source)
                " and ".join([f"'{name.decode()}'" for name in wrong]) + " invalid"]))  #667 (line in Coconut source)
    return message  #669 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_message_of)  #664 (line in Coconut source)


def grpcExceptionToTrailers(err: GrpcException) -> ProperTrailers:  #674 (line in Coconut source)
    """
    grpcExceptionToTrailers :: GrpcException -> ProperTrailers
    """  #677 (line in Coconut source)
    return ProperTrailers(  #678 (line in Coconut source)
        Just(err.grpcError),  #679 (line in Coconut source)
        err.grpcErrorMessage,  #680 (line in Coconut source)
        err.grpcErrorDetails,  #681 (line in Coconut source)
        nothing,  #682 (line in Coconut source)
        err.grpcErrorMetadata)  #683 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(grpcExceptionToTrailers)  #674 (line in Coconut source)


_BY_HTTP: T.Mapping[int, GrpcError] = _coconut_frozendict({400: GrpcInternal(),  #687 (line in Coconut source)
    401: GrpcUnauthenticated(),  #689 (line in Coconut source)
    403: GrpcPermissionDenied(),  #690 (line in Coconut source)
    404: GrpcUnimplemented(),  #691 (line in Coconut source)
    429: GrpcUnavailable(),  #692 (line in Coconut source)
    502: GrpcUnavailable(),  #693 (line in Coconut source)
    503: GrpcUnavailable(),  #694 (line in Coconut source)
    504: GrpcUnavailable()})  #695 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #687 (line in Coconut source)


@_coconut_tco  #699 (line in Coconut source)
def classifyServerResponse(  #699 (line in Coconut source)
    rpc: AnyRPC,  #700 (line in Coconut source)
    status: Status,  #701 (line in Coconut source)
    headers: _coconut.typing.Sequence[Header],  #702 (line in Coconut source)
    body: bytes=b""  #703 (line in Coconut source)
    ) -> Either[GrpcException, Either[ProperTrailers, ResponseHeaders]]:  #704 (line in Coconut source)
    """
    classifyServerResponse :: IsRPC rpc => Proxy rpc -> Status -> [Header] -> Maybe ByteString -> Either TrailersOnly' ResponseHeaders'
    -- the trailers if there won't be any messages, which are made up if it's
    --  a response from something that doesn't know gRPC (the body tells what it
    --  says)
    """  #710 (line in Coconut source)
    if _has(headers, b"grpc-status"):  #711 (line in Coconut source)
        return _coconut_tail_call_of(Right)(Left(parseProperTrailers(rpc, headers)))  #712 (line in Coconut source)
    if status.statusCode == 200:  #713 (line in Coconut source)
        return _coconut_tail_call_of(parseResponseHeaders(rpc, headers).__fmap__)(Right)  #714 (line in Coconut source)
    said = parseProperTrailers(rpc, headers)  #715 (line in Coconut source)
    message = "".join([  #716 (line in Coconut source)
        f"Unexpected HTTP status code {status.statusCode}",  #717 (line in Coconut source)
        f" ({status.statusMessage.decode('utf-8', 'replace')})" if status.statusMessage else "",  #718 (line in Coconut source)
        "\nResponse body:\n" + body.decode("utf-8", "replace") if body else ""])  #719 (line in Coconut source)
    return _coconut_tail_call_of(Right)(Left(said._replace(  #721 (line in Coconut source)
        properTrailersGrpcStatus=Just(  #722 (line in Coconut source)
            _BY_HTTP.get(status.statusCode, GrpcUnknown())),  #723 (line in Coconut source)
        properTrailersGrpcMessage=Just(  #725 (line in Coconut source)
            fromMaybe(message, said.properTrailersGrpcMessage)),  #726 (line in Coconut source)
        properTrailersInvalid=())))  #728 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classifyServerResponse)  #699 (line in Coconut source)


__all__ = [  #732 (line in Coconut source)
    "allPotentialTrailers",  #733 (line in Coconut source)
    "AnyInvalidHeader",  #734 (line in Coconut source)
    "AnyRPC",  #735 (line in Coconut source)
    "buildProperTrailers",  #736 (line in Coconut source)
    "buildPushback",  #737 (line in Coconut source)
    "buildRequestHeaders",  #738 (line in Coconut source)
    "buildResponseHeaders",  #739 (line in Coconut source)
    "buildTrailers",  #740 (line in Coconut source)
    "checkContentType",  #741 (line in Coconut source)
    "chooseContentType",  #742 (line in Coconut source)
    "classifyServerResponse",  #743 (line in Coconut source)
    "ContentType",  #744 (line in Coconut source)
    "ContentTypeDefault",  #745 (line in Coconut source)
    "ContentTypeOverride",  #746 (line in Coconut source)
    "DoNotRetry",  #747 (line in Coconut source)
    "grpcClassifyTermination",  #748 (line in Coconut source)
    "grpcExceptionToTrailers",  #749 (line in Coconut source)
    "InvalidHeader",  #750 (line in Coconut source)
    "MessageType",  #751 (line in Coconut source)
    "MessageTypeDefault",  #752 (line in Coconut source)
    "MessageTypeOverride",  #753 (line in Coconut source)
    "MissingHeader",  #754 (line in Coconut source)
    "parseProperTrailers",  #755 (line in Coconut source)
    "parsePushback",  #756 (line in Coconut source)
    "parseRequestHeaders",  #757 (line in Coconut source)
    "parseResponseHeaders",  #758 (line in Coconut source)
    "prettyInvalidHeaders",  #759 (line in Coconut source)
    "ProperTrailers",  #760 (line in Coconut source)
    "Pushback",  #761 (line in Coconut source)
    "RequestHeaders",  #762 (line in Coconut source)
    "ResponseHeaders",  #763 (line in Coconut source)
    "RetryAfter",  #764 (line in Coconut source)
    "statusInvalidHeaders",  #765 (line in Coconut source)
    "UnexpectedHeader"]  #766 (line in Coconut source)
