#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x59a83b4a

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Network/GRPC/Spec/Status.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.GRPC.Spec.Status (the grpc-spec package): how a call ends.

    throwIO(GrpcException(GrpcNotFound(), Just("There's no such feature.")))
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.deriving import Ord  #9 (line in Coconut source)
from prelude.base.deriving import Read  #9 (line in Coconut source)
from prelude.base.deriving import deriving  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.show import show  #11 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Nothing  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Control.Exception import throwIO  #13 (line in Coconut source)
from prelude.Network.GRPC.Spec.CustomMetadata import CustomMetadata  #14 (line in Coconut source)


@deriving(Ord, Read)  #17 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('GrpcError'))  #18 (line in Coconut source)
class _coconut_union_GrpcError(_coconut.union_base):  #18 (line in Coconut source)
    """
    data GrpcError = GrpcCancelled
                   | GrpcUnknown
                   | GrpcInvalidArgument
                   | GrpcDeadlineExceeded
                   | GrpcNotFound
                   | GrpcAlreadyExists
                   | GrpcPermissionDenied
                   | GrpcResourceExhausted
                   | GrpcFailedPrecondition
                   | GrpcAborted
                   | GrpcOutOfRange
                   | GrpcUnimplemented
                   | GrpcInternal
                   | GrpcUnavailable
                   | GrpcDataLoss
                   | GrpcUnauthenticated
    """  #36 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    if TYPE_CHECKING:  #18 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[GrpcCancelled], _coconut.typing.Type[GrpcUnknown], _coconut.typing.Type[GrpcInvalidArgument], _coconut.typing.Type[GrpcDeadlineExceeded], _coconut.typing.Type[GrpcNotFound], _coconut.typing.Type[GrpcAlreadyExists], _coconut.typing.Type[GrpcPermissionDenied], _coconut.typing.Type[GrpcResourceExhausted], _coconut.typing.Type[GrpcFailedPrecondition], _coconut.typing.Type[GrpcAborted], _coconut.typing.Type[GrpcOutOfRange], _coconut.typing.Type[GrpcUnimplemented], _coconut.typing.Type[GrpcInternal], _coconut.typing.Type[GrpcUnavailable], _coconut.typing.Type[GrpcDataLoss], _coconut.typing.Type[GrpcUnauthenticated]], ...]]'  #18 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_GrpcError]]'  #18 (line in Coconut source)
    else:  #18 (line in Coconut source)
        _coconut_union_variants = ('GrpcCancelled', 'GrpcUnknown', 'GrpcInvalidArgument', 'GrpcDeadlineExceeded', 'GrpcNotFound', 'GrpcAlreadyExists', 'GrpcPermissionDenied', 'GrpcResourceExhausted', 'GrpcFailedPrecondition', 'GrpcAborted', 'GrpcOutOfRange', 'GrpcUnimplemented', 'GrpcInternal', 'GrpcUnavailable', 'GrpcDataLoss', 'GrpcUnauthenticated')  #18 (line in Coconut source)
class GrpcCancelled(_coconut_union_GrpcError, _coconut.collections.namedtuple("GrpcCancelled", ()), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ()  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)

class GrpcUnknown(_coconut_union_GrpcError, _coconut.collections.namedtuple("GrpcUnknown", ()), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ()  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)

class GrpcInvalidArgument(_coconut_union_GrpcError, _coconut.collections.namedtuple("GrpcInvalidArgument", ()), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ()  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)

class GrpcDeadlineExceeded(_coconut_union_GrpcError, _coconut.collections.namedtuple("GrpcDeadlineExceeded", ()), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ()  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)

class GrpcNotFound(_coconut_union_GrpcError, _coconut.collections.namedtuple("GrpcNotFound", ()), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ()  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)

class GrpcAlreadyExists(_coconut_union_GrpcError, _coconut.collections.namedtuple("GrpcAlreadyExists", ()), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ()  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)

class GrpcPermissionDenied(_coconut_union_GrpcError, _coconut.collections.namedtuple("GrpcPermissionDenied", ()), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ()  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)

class GrpcResourceExhausted(_coconut_union_GrpcError, _coconut.collections.namedtuple("GrpcResourceExhausted", ()), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ()  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)

class GrpcFailedPrecondition(_coconut_union_GrpcError, _coconut.collections.namedtuple("GrpcFailedPrecondition", ()), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ()  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

class GrpcAborted(_coconut_union_GrpcError, _coconut.collections.namedtuple("GrpcAborted", ()), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ()  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)

class GrpcOutOfRange(_coconut_union_GrpcError, _coconut.collections.namedtuple("GrpcOutOfRange", ()), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ()  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)

class GrpcUnimplemented(_coconut_union_GrpcError, _coconut.collections.namedtuple("GrpcUnimplemented", ()), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ()  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)

class GrpcInternal(_coconut_union_GrpcError, _coconut.collections.namedtuple("GrpcInternal", ()), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ()  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)

class GrpcUnavailable(_coconut_union_GrpcError, _coconut.collections.namedtuple("GrpcUnavailable", ()), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ()  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

class GrpcDataLoss(_coconut_union_GrpcError, _coconut.collections.namedtuple("GrpcDataLoss", ()), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ()  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

class GrpcUnauthenticated(_coconut_union_GrpcError, _coconut.collections.namedtuple("GrpcUnauthenticated", ()), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ()  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)



#: data GrpcStatus = GrpcOk | GrpcError GrpcError   (here, Nothing is GrpcOk)
if TYPE_CHECKING:  #18 (line in Coconut source)
    GrpcError: _coconut.typing.TypeAlias = GrpcCancelled | GrpcUnknown | GrpcInvalidArgument | GrpcDeadlineExceeded | GrpcNotFound | GrpcAlreadyExists | GrpcPermissionDenied | GrpcResourceExhausted | GrpcFailedPrecondition | GrpcAborted | GrpcOutOfRange | GrpcUnimplemented | GrpcInternal | GrpcUnavailable | GrpcDataLoss | GrpcUnauthenticated  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    _coconut_union_GrpcError.__union_variants__ = (GrpcCancelled, GrpcUnknown, GrpcInvalidArgument, GrpcDeadlineExceeded, GrpcNotFound, GrpcAlreadyExists, GrpcPermissionDenied, GrpcResourceExhausted, GrpcFailedPrecondition, GrpcAborted, GrpcOutOfRange, GrpcUnimplemented, GrpcInternal, GrpcUnavailable, GrpcDataLoss, GrpcUnauthenticated)  #18 (line in Coconut source)
    _coconut_union_GrpcError.__union__ = _coconut_union_GrpcError  #18 (line in Coconut source)
    GrpcError = _coconut_union_GrpcError  #18 (line in Coconut source)

if TYPE_CHECKING:  #56 (line in Coconut source)
    GrpcStatus = _coconut.TypeAliasType("GrpcStatus", 'Maybe[GrpcError]')  # type: _coconut.typing.TypeAlias  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    GrpcStatus = _coconut_type_alias('GrpcStatus', 'Maybe[GrpcError]', _coconut.globals())  #56 (line in Coconut source)


_ERRORS: T.Tuple[GrpcError, ...] = (  #58 (line in Coconut source)
    GrpcCancelled(),  #59 (line in Coconut source)
    GrpcUnknown(),  #60 (line in Coconut source)
    GrpcInvalidArgument(),  #61 (line in Coconut source)
    GrpcDeadlineExceeded(),  #62 (line in Coconut source)
    GrpcNotFound(),  #63 (line in Coconut source)
    GrpcAlreadyExists(),  #64 (line in Coconut source)
    GrpcPermissionDenied(),  #65 (line in Coconut source)
    GrpcResourceExhausted(),  #66 (line in Coconut source)
    GrpcFailedPrecondition(),  #67 (line in Coconut source)
    GrpcAborted(),  #68 (line in Coconut source)
    GrpcOutOfRange(),  #69 (line in Coconut source)
    GrpcUnimplemented(),  #70 (line in Coconut source)
    GrpcInternal(),  #71 (line in Coconut source)
    GrpcUnavailable(),  #72 (line in Coconut source)
    GrpcDataLoss(),  #73 (line in Coconut source)
    GrpcUnauthenticated())  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)


def fromGrpcError(err: GrpcError) -> int:  #78 (line in Coconut source)
    """
    fromGrpcError :: GrpcError -> Word
    """  #81 (line in Coconut source)
    return _ERRORS.index(err) + 1  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromGrpcError)  #78 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def toGrpcError(code: int) -> Maybe[GrpcError]:  #85 (line in Coconut source)
    """
    toGrpcError :: Word -> Maybe GrpcError
    """  #88 (line in Coconut source)
    if 1 <= code <= len(_ERRORS):  #89 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_ERRORS[code - 1])  #89 (line in Coconut source)
    return nothing  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toGrpcError)  #85 (line in Coconut source)


if TYPE_CHECKING:  #92 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    def fromGrpcStatus(status: GrpcStatus) -> int:  #92 (line in Coconut source)
        """
    fromGrpcStatus :: GrpcStatus -> Word
    """  #92 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #92 (line in Coconut source)
            if _coconut.isinstance(status, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(status, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #92 (line in Coconut source)
                pass  #92 (line in Coconut source)
            else:  #92 (line in Coconut source)
                _coconut.match_must_be_total(status)  #92 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #97 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #98 (line in Coconut source)
        if _coconut.isinstance(status, Just):  #97 (line in Coconut source)
            err = _coconut.data_fields_tuple(_coconut.fields_of(Just)(status))[0]  #97 (line in Coconut source)
            return fromGrpcError(err)  #97 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #98 (line in Coconut source)
        if _coconut.is_instance(status, _coconut_case_instance_0):  #98 (line in Coconut source)
            return 0  #98 (line in Coconut source)


        raise _coconut.NotImplementedError  #92 (line in Coconut source)
else:  #92 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    @_coconut_match_params('1 status', {"status": 'GrpcStatus', "return": 'int'})  #92 (line in Coconut source)
    def fromGrpcStatus(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #92 (line in Coconut source)
        """
    fromGrpcStatus :: GrpcStatus -> Word
    """  #92 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #92 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #92 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #92 (line in Coconut source)
        if not _coconut_match_check_0:  #97 (line in Coconut source)
            if _coconut_match_args_len == 1:  #97 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #97 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #97 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #97 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #97 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_1[0]  #97 (line in Coconut source)
                        if not _coconut_match_kwargs:  #97 (line in Coconut source)
                            _coconut_match_check_0 = True  #97 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #97 (line in Coconut source)
                        _coconut_match_check_0 = None  #97 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #97 (line in Coconut source)
            if _coconut_match_check_0:  #97 (line in Coconut source)
                err = _coconut_match_set_name_err  #97 (line in Coconut source)

                return _coconut_tail_call_of(fromGrpcError)(err)  #97 (line in Coconut source)

        if not _coconut_match_check_0:  #98 (line in Coconut source)
            if _coconut_match_args_len == 1:  #98 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #98 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #98 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #98 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #98 (line in Coconut source)
                        if not _coconut_match_kwargs:  #98 (line in Coconut source)
                            _coconut_match_check_0 = True  #98 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #98 (line in Coconut source)
                        _coconut_match_check_0 = None  #98 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Nothing, 'Nothing', 0, ())  #98 (line in Coconut source)
            if _coconut_match_check_0:  #98 (line in Coconut source)

                return 0  #98 (line in Coconut source)



        if not _coconut_match_check_0:  #92 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromGrpcStatus', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #92 (line in Coconut source)




if TYPE_CHECKING:  #101 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    def toGrpcStatus(code: int) -> Maybe[GrpcStatus]:  #101 (line in Coconut source)
        """
    toGrpcStatus :: Word -> Maybe GrpcStatus
    """  #101 (line in Coconut source)

        if code == 0:  #106 (line in Coconut source)
            return Just(nothing)  #106 (line in Coconut source)
        return toGrpcError(code).__fmap__(Just)  #107 (line in Coconut source)


else:  #101 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    @_coconut_match_params('0 code', {"code": 'int', "return": 'Maybe[GrpcStatus]'})  #101 (line in Coconut source)
    def toGrpcStatus(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #101 (line in Coconut source)
        """
    toGrpcStatus :: Word -> Maybe GrpcStatus
    """  #101 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #101 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #101 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #101 (line in Coconut source)
        if not _coconut_match_check_1:  #106 (line in Coconut source)
            if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #106 (line in Coconut source)
                    if not _coconut_match_kwargs:  #106 (line in Coconut source)
                        _coconut_match_check_1 = True  #106 (line in Coconut source)
            if _coconut_match_check_1:  #106 (line in Coconut source)

                return _coconut_tail_call_of(Just)(nothing)  #106 (line in Coconut source)

        if not _coconut_match_check_1:  #107 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("code" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("code")  #107 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_4  #107 (line in Coconut source)
                if not _coconut_match_kwargs:  #107 (line in Coconut source)
                    _coconut_match_check_1 = True  #107 (line in Coconut source)
            if _coconut_match_check_1:  #107 (line in Coconut source)
                code = _coconut_match_set_name_code  #107 (line in Coconut source)

                return _coconut_tail_call_of(toGrpcError(code).__fmap__)(Just)  #107 (line in Coconut source)



        if _coconut_match_check_1 is False:  #101 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toGrpcStatus', _coconut_match_args, _coconut_match_kwargs)  #101 (line in Coconut source)




class GrpcException(Exception):  #110 (line in Coconut source)
    """
    data GrpcException = GrpcException {
        grpcError :: GrpcError,
        grpcErrorMessage :: Maybe Text,
        grpcErrorDetails :: Maybe ByteString,
            -- by convention a google.rpc.Status, which Network.GRPC.Common.Protobuf
            --  reads and writes
        grpcErrorMetadata :: [CustomMetadata]
    }
    -- a handler that throws one gives it to the client, where it's thrown again
    """  #121 (line in Coconut source)
    __match_args__ = (  #122 (line in Coconut source)
        "grpcError", "grpcErrorMessage", "grpcErrorDetails", "grpcErrorMetadata")  #123 (line in Coconut source)

    def __init__(  #126 (line in Coconut source)
        self,  #127 (line in Coconut source)
        grpcError: GrpcError,  #128 (line in Coconut source)
        grpcErrorMessage: Maybe[str]=nothing,  #129 (line in Coconut source)
        grpcErrorDetails: Maybe[bytes]=nothing,  #130 (line in Coconut source)
        grpcErrorMetadata: _coconut.typing.Sequence[CustomMetadata]=()):  #131 (line in Coconut source)
        super().__init__(  #133 (line in Coconut source)
            grpcError, grpcErrorMessage, grpcErrorDetails, tuple(grpcErrorMetadata))  #134 (line in Coconut source)
        self.grpcError = grpcError  # NOQA (an exception's fields)  #136 (line in Coconut source)
        self.grpcErrorMessage = grpcErrorMessage  # NOQA (as above)  #137 (line in Coconut source)
        self.grpcErrorDetails = grpcErrorDetails  # NOQA (as above)  #138 (line in Coconut source)
        self.grpcErrorMetadata = tuple(grpcErrorMetadata)  # NOQA (as above)  #139 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #141 (line in Coconut source)
        return ((_coconut.isinstance)(other, GrpcException) and self.args == other.args)  #142 (line in Coconut source)


    def __hash__(self) -> int:  #145 (line in Coconut source)
        return hash(self.args)  #145 (line in Coconut source)


    def __str__(self) -> str:  #147 (line in Coconut source)
        return "\n".join([  #147 (line in Coconut source)
            f"gRPC exception {show(self.grpcError)} ({fromGrpcError(self.grpcError)})", *(  #148 (line in Coconut source)
                ["Error message:", *(  #150 (line in Coconut source)
                    f"| {line}" for line in self.grpcErrorMessage.x.splitlines())]  #151 (line in Coconut source)
                if (isinstance)(self.grpcErrorMessage, Just)  #153 (line in Coconut source)
                else []), *(  #154 (line in Coconut source)
                ["Additional details are available (see 'grpcErrorDetails').",] if  #157 (line in Coconut source)
                (isinstance)(self.grpcErrorDetails, Just)  #158 (line in Coconut source)
                else []),  #159 (line in Coconut source)
            *map(show, self.grpcErrorMetadata)])  #161 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #147 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #147 (line in Coconut source)

@_coconut_tco  #165 (line in Coconut source)
def throwGrpcError(err: GrpcError) -> IO[T.Any]:  #165 (line in Coconut source)
    """
    throwGrpcError :: GrpcError -> IO a
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(throwIO)(GrpcException(err))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwGrpcError)  #165 (line in Coconut source)


__all__ = [  #172 (line in Coconut source)
    "fromGrpcError",  #173 (line in Coconut source)
    "fromGrpcStatus",  #174 (line in Coconut source)
    "GrpcAborted",  #175 (line in Coconut source)
    "GrpcAlreadyExists",  #176 (line in Coconut source)
    "GrpcCancelled",  #177 (line in Coconut source)
    "GrpcDataLoss",  #178 (line in Coconut source)
    "GrpcDeadlineExceeded",  #179 (line in Coconut source)
    "GrpcError",  #180 (line in Coconut source)
    "GrpcException",  #181 (line in Coconut source)
    "GrpcFailedPrecondition",  #182 (line in Coconut source)
    "GrpcInternal",  #183 (line in Coconut source)
    "GrpcInvalidArgument",  #184 (line in Coconut source)
    "GrpcNotFound",  #185 (line in Coconut source)
    "GrpcOutOfRange",  #186 (line in Coconut source)
    "GrpcPermissionDenied",  #187 (line in Coconut source)
    "GrpcResourceExhausted",  #188 (line in Coconut source)
    "GrpcStatus",  #189 (line in Coconut source)
    "GrpcUnauthenticated",  #190 (line in Coconut source)
    "GrpcUnavailable",  #191 (line in Coconut source)
    "GrpcUnimplemented",  #192 (line in Coconut source)
    "GrpcUnknown",  #193 (line in Coconut source)
    "throwGrpcError",  #194 (line in Coconut source)
    "toGrpcError",  #195 (line in Coconut source)
    "toGrpcStatus"]  #196 (line in Coconut source)
