#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc50a1be8

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Control/Distributed/Static.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Distributed.Static (the distributed-static package): functions that
other nodes know too, by their names, and closures, which are such a function
with what it's to be applied to.

    from prelude.Control.Distributed.Static import (
        initRemoteTable, mkClosure, remotable, unclosure,
    )
    from prelude.base.types import Right

    @remotable
    def plus(x: int, y: int) -> int = x + y

    unclosure(initRemoteTable, mkClosure(plus)(1, 2)) == Right(3)

A closure can be sent to a node that has the same functions, which looks them up
in its RemoteTable. What Haskell needs Template Haskell for, a decorator does
here: everything that's remotable is in every table. Only what's in the table can
be called from elsewhere.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #22 (line in Coconut source)

from prelude.base.deriving import deriving  #24 (line in Coconut source)
from prelude.base.deriving import Ord  #24 (line in Coconut source)
from prelude.base.serializable import decode  #25 (line in Coconut source)
from prelude.base.serializable import encode  #25 (line in Coconut source)
from prelude.base.serializable import module_name  #25 (line in Coconut source)
from prelude.base.types import Either  #26 (line in Coconut source)
from prelude.base.types import Left  #26 (line in Coconut source)
from prelude.base.types import Right  #26 (line in Coconut source)


class _coconut_union_StaticLabel(_coconut.union_base):  #29 (line in Coconut source)
    """
    data StaticLabel = StaticLabel String | StaticApply StaticLabel StaticLabel
    """  #32 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    if TYPE_CHECKING:  #29 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Label], _coconut.typing.Type[Apply]], ...]]'  #29 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_StaticLabel]]'  #29 (line in Coconut source)
    else:  #29 (line in Coconut source)
        _coconut_union_variants = ('Label', 'Apply')  #29 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_StaticLabel = _coconut.class_named(_coconut_py_str('StaticLabel'))(_coconut_union_StaticLabel)  #29 (line in Coconut source)
class Label(_coconut_union_StaticLabel, _coconut.NamedTuple("Label", [("label", 'str')]), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('label',)  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        label: str  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (label,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('label',))  #33 (line in Coconut source)
class Apply(_coconut_union_StaticLabel, _coconut.NamedTuple("Apply", [("func", 'StaticLabel'), ("arg", 'StaticLabel')]), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('func', 'arg')  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        func: StaticLabel  #34 (line in Coconut source)
        arg: StaticLabel  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, arg,) = _coconut.data_field_getters(2)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'arg'))  #34 (line in Coconut source)


if TYPE_CHECKING:  #29 (line in Coconut source)
    StaticLabel: _coconut.typing.TypeAlias = Label | Apply  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    _coconut_union_StaticLabel.__union_variants__ = (Label, Apply)  #29 (line in Coconut source)
    _coconut_union_StaticLabel.__union__ = _coconut_union_StaticLabel  #29 (line in Coconut source)
    StaticLabel = _coconut_union_StaticLabel  #29 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #37 (line in Coconut source)
if TYPE_CHECKING:  #37 (line in Coconut source)
    class _coconut_data_fields_Static(_coconut.typing.Tuple['StaticLabel'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #37 (line in Coconut source)
        __match_args__ = ('label',)  #37 (line in Coconut source)
        def __new__(cls, label: 'StaticLabel') -> 'Static[_coconut.typing.Any]':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def label(self) -> 'StaticLabel':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    class _coconut_data_fields_Static(_coconut.NamedTuple("Static", [("label", 'StaticLabel')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #37 (line in Coconut source)
        __slots__ = ()  #37 (line in Coconut source)
class Static(_coconut_data_fields_Static[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #37 (line in Coconut source)
    """
    newtype Static a
    """  #40 (line in Coconut source)


    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('label',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        label: StaticLabel  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (label,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('label',))  #37 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #44 (line in Coconut source)
if TYPE_CHECKING:  #44 (line in Coconut source)
    class _coconut_data_fields_Closure(_coconut.typing.Tuple['Static[_coconut.typing.Callable[[bytes], _coconut_typevar_A_1]]', 'bytes'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #44 (line in Coconut source)
        __match_args__ = ('decoder', 'environment')  #44 (line in Coconut source)
        def __new__(cls, decoder: 'Static[_coconut.typing.Callable[[bytes], _coconut_typevar_A_1]]', environment: 'bytes'):  #44 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #44 (line in Coconut source)
        @_coconut.property  #44 (line in Coconut source)
        def decoder(self) -> 'Static[_coconut.typing.Callable[[bytes], _coconut_typevar_A_1]]':  #44 (line in Coconut source)
            raise _coconut.NotImplementedError()  #44 (line in Coconut source)
        @_coconut.property  #44 (line in Coconut source)
        def environment(self) -> 'bytes':  #44 (line in Coconut source)
            raise _coconut.NotImplementedError()  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    class _coconut_data_fields_Closure(_coconut.NamedTuple("Closure", [("decoder", 'Static[_coconut.typing.Callable[[bytes], _coconut_typevar_A_1]]'), ("environment", 'bytes')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #44 (line in Coconut source)
        __slots__ = ()  #44 (line in Coconut source)
@deriving(Ord)  #43 (line in Coconut source)
class Closure(_coconut_data_fields_Closure[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #44 (line in Coconut source)
    """
    data Closure a = Closure (Static (ByteString -> a)) ByteString
    -- how to make an a from some bytes, and those
    """  #48 (line in Coconut source)


    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('decoder', 'environment')  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        decoder: Static[_coconut.typing.Callable[[bytes], _coconut_typevar_A_1]]  #44 (line in Coconut source)
        environment: bytes  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (decoder, environment,) = _coconut.data_field_getters(2)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('decoder', 'environment'))  #44 (line in Coconut source)

class RemoteTable(_coconut.NamedTuple("RemoteTable", [("table", 'T.Mapping[str, T.Any]')])):  #51 (line in Coconut source)
    """
    newtype RemoteTable = RemoteTable (Map String Dynamic)
    """  #54 (line in Coconut source)

    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('table',)  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        table: T.Mapping[str, T.Any]  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (table,) = _coconut.data_field_getters(1)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

    def __repr__(self) -> str:  #56 (line in Coconut source)
        return "<RemoteTable>"  #56 (line in Coconut source)


    #: what's remotable, by its name

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('table',))  #56 (line in Coconut source)

_remotable: T.Dict[str, T.Any] = {}  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)


def _label(func: T.Any) -> str:  #63 (line in Coconut source)
    return f"{module_name(func.__module__)}:{func.__qualname__}"  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_label)  #63 (line in Coconut source)


_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #66 (line in Coconut source)

def remotable(func: _coconut_typevar_F_0) -> _coconut_typevar_F_0:  #66 (line in Coconut source)
    """
    remotable :: [Name] -> Q [Dec]
    -- a decorator for a function that other nodes can run
    """  #70 (line in Coconut source)
    _remotable[_label(func)] = func  # NOQA (a registry)  #71 (line in Coconut source)
    return func  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(remotable)  #66 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def _apply_pair(pair: (_coconut.typing.Tuple[T.Any, T.Any])) -> T.Any:  #75 (line in Coconut source)
    return _coconut_tail_call_of(pair[0])(pair[1])  #75 (line in Coconut source)


#: initRemoteTable :: RemoteTable
#: -- everything that's remotable
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply_pair)  #75 (line in Coconut source)


initRemoteTable = RemoteTable(frozendict({  #80 (line in Coconut source)
    "$compose": lambda g: lambda f: lambda x: g(f(x)),  #81 (line in Coconut source)
    "$const": lambda x: lambda _: x,  #82 (line in Coconut source)
    "$split": lambda f: lambda g: lambda pair: (f(pair[0]), g(pair[1])),  #83 (line in Coconut source)
    "$app": _apply_pair,  #84 (line in Coconut source)
    "$flip": lambda f: lambda y: lambda x: f(x)(y),  #85 (line in Coconut source)
    "$decode": decode,  #86 (line in Coconut source)
    "$apply": lambda func: lambda args: func(*args)}))  #87 (line in Coconut source)


def registerStatic(label: str, value: T.Any) -> _coconut.typing.Callable[[RemoteTable], RemoteTable]:  #91 (line in Coconut source)
    """
    registerStatic :: String -> Dynamic -> RemoteTable -> RemoteTable
    """  #94 (line in Coconut source)
    return lambda table: RemoteTable(frozendict({**table.table, label: value}))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(registerStatic)  #91 (line in Coconut source)


def staticLabel(label: str) -> Static[T.Any]:  #98 (line in Coconut source)
    """
    staticLabel :: String -> Static a
    """  #101 (line in Coconut source)
    return Static(Label(label))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(staticLabel)  #98 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #105 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #105 (line in Coconut source)

def staticApply(func: Static[_coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_0]], arg: Static[_coconut_typevar_A_2]) -> Static[_coconut_typevar_B_0]:  #105 (line in Coconut source)
    """
    staticApply :: Static (a -> b) -> Static a -> Static b
    """  #108 (line in Coconut source)
    return Static(Apply(func.label, arg.label))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(staticApply)  #105 (line in Coconut source)


if TYPE_CHECKING:  #112 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    def _resolve(table: RemoteTable, label: StaticLabel) -> Either[str, T.Any]:  #112 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #112 (line in Coconut source)
            if _coconut.isinstance(label, Label) or _coconut.isinstance(label, Apply):  #112 (line in Coconut source)
                pass  #112 (line in Coconut source)
            else:  #112 (line in Coconut source)
                _coconut.match_must_be_total(label)  #112 (line in Coconut source)
        if _coconut.isinstance(table, RemoteTable) and _coconut.isinstance(label, Label):  #114 (line in Coconut source)
            _coconut_case_table_0 = table.table  #114 (line in Coconut source)
            _coconut_case_label_0 = label.label  #114 (line in Coconut source)
            if _coconut_case_label_0 in _coconut_case_table_0:  #114 (line in Coconut source)
                return Right(_coconut_case_table_0[_coconut_case_label_0])  #114 (line in Coconut source)
        if _coconut.isinstance(label, Label):  #115 (line in Coconut source)
            _coconut_case_label_1 = label.label  #115 (line in Coconut source)
            if _coconut_case_label_1 in _remotable:  #115 (line in Coconut source)
                return Right(_remotable[_coconut_case_label_1])  #115 (line in Coconut source)
        if _coconut.isinstance(label, Label):  #116 (line in Coconut source)
            _coconut_case_label_2 = _coconut_sentinel  #116 (line in Coconut source)
            return Left(f"Invalid static label '{_coconut_case_label_2}'")  #116 (line in Coconut source)
        if _coconut.isinstance(label, Apply):  #117 (line in Coconut source)
            func = label.func  #117 (line in Coconut source)
            arg = label.arg  #117 (line in Coconut source)
            return _resolve(table, func).__bind__(  #117 (line in Coconut source)
                lambda f: _resolve(table, arg).__fmap__(lambda x: f(x)))  #118 (line in Coconut source)


        raise _coconut.NotImplementedError  #112 (line in Coconut source)
else:  #112 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    @_coconut_match_params('2 table, label', {"table": 'RemoteTable', "label": 'StaticLabel', "return": 'Either[str, T.Any]'})  #112 (line in Coconut source)
    def _resolve(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #112 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #112 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #112 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #112 (line in Coconut source)
        if not _coconut_match_check_0:  #114 (line in Coconut source)
            if _coconut_match_args_len == 2:  #114 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #114 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #114 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_0, RemoteTable)) and (_coconut.isinstance(_coconut_match_temp_1, Label)):  #114 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is RemoteTable and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, RemoteTable, 'RemoteTable', 1)  #114 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is Label and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_data_fields(_coconut_match_temp_1, Label, 'Label', 1)  #114 (line in Coconut source)
                    if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #114 (line in Coconut source)
                        _coconut_match_set_name_table = _coconut_match_temp_2[0]  #114 (line in Coconut source)
                        _coconut_match_set_name_label = _coconut_match_temp_3[0]  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_0 = True  #114 (line in Coconut source)
            if _coconut_match_check_0:  #114 (line in Coconut source)
                table = _coconut_match_set_name_table  #114 (line in Coconut source)
                label = _coconut_match_set_name_label  #114 (line in Coconut source)
                if label in table:  #114 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(table[label])  #114 (line in Coconut source)
                else:  #114 (line in Coconut source)
                    _coconut_match_check_0 = False  #114 (line in Coconut source)

        if not _coconut_match_check_0:  #115 (line in Coconut source)
            if _coconut_match_args_len == 2:  #115 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #115 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Label):  #115 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Label and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, Label, 'Label', 1)  #115 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #115 (line in Coconut source)
                        _coconut_match_set_name_label = _coconut_match_temp_5[0]  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_0 = True  #115 (line in Coconut source)
            if _coconut_match_check_0:  #115 (line in Coconut source)
                label = _coconut_match_set_name_label  #115 (line in Coconut source)
                if label in _remotable:  #115 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(_remotable[label])  #115 (line in Coconut source)
                else:  #115 (line in Coconut source)
                    _coconut_match_check_0 = False  #115 (line in Coconut source)

        if not _coconut_match_check_0:  #116 (line in Coconut source)
            if _coconut_match_args_len == 2:  #116 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #116 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Label):  #116 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Label and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, Label, 'Label', 1)  #116 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #116 (line in Coconut source)
                        _coconut_match_set_name_label = _coconut_match_temp_7[0]  #116 (line in Coconut source)
                        if not _coconut_match_kwargs:  #116 (line in Coconut source)
                            _coconut_match_check_0 = True  #116 (line in Coconut source)
            if _coconut_match_check_0:  #116 (line in Coconut source)
                label = _coconut_match_set_name_label  #116 (line in Coconut source)

                return _coconut_tail_call_of(Left)(f"Invalid static label '{label}'")  #116 (line in Coconut source)

        if not _coconut_match_check_0:  #117 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("table" not in _coconut_match_kwargs):  #117 (line in Coconut source)
                _coconut_match_set_name_table = _coconut_match_args[0]  #117 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #117 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Apply):  #117 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Apply and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, Apply, 'Apply', 2)  #117 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #117 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_9[0]  #117 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_9[1]  #117 (line in Coconut source)
                        if not _coconut_match_kwargs:  #117 (line in Coconut source)
                            _coconut_match_check_0 = True  #117 (line in Coconut source)
            if _coconut_match_check_0:  #117 (line in Coconut source)
                table = _coconut_match_set_name_table  #117 (line in Coconut source)
                func = _coconut_match_set_name_func  #117 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #117 (line in Coconut source)

                return _coconut_tail_call_of(_resolve(table, func).__bind__)(  #117 (line in Coconut source)
                    lambda f: _resolve(table, arg).__fmap__(lambda x: f(x)))  #118 (line in Coconut source)



        if _coconut_match_check_0 is False:  #112 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _resolve', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #122 (line in Coconut source)

@_coconut_tco  #125 (line in Coconut source)
def unstatic(table: RemoteTable, static: Static[_coconut_typevar_A_3]) -> Either[str, _coconut_typevar_A_3]:  #122 (line in Coconut source)
    """
    unstatic :: Typeable a => RemoteTable -> Static a -> Either String a
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(_resolve)(table, static.label)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unstatic)  #122 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #129 (line in Coconut source)

@_coconut_tco  #132 (line in Coconut source)
def closure(decoder: Static[_coconut.typing.Callable[[bytes], _coconut_typevar_A_4]], environment: bytes) -> Closure[_coconut_typevar_A_4]:  #129 (line in Coconut source)
    """
    closure :: Static (ByteString -> a) -> ByteString -> Closure a
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(Closure)(decoder, environment)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closure)  #129 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #136 (line in Coconut source)

@_coconut_tco  #139 (line in Coconut source)
def unclosure(table: RemoteTable, clos: Closure[_coconut_typevar_A_5]) -> Either[str, _coconut_typevar_A_5]:  #136 (line in Coconut source)
    """
    unclosure :: Typeable a => RemoteTable -> Closure a -> Either String a
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(unstatic(table, clos.decoder).__fmap__)(lambda func: func(clos.environment))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unclosure)  #136 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def mkStatic(func: T.Any) -> Static[T.Any]:  #143 (line in Coconut source)
    """
    mkStatic :: Name -> Q Exp
    -- something remotable
    """  #147 (line in Coconut source)
    label = _label(func)  #148 (line in Coconut source)
    if label not in _remotable:  #149 (line in Coconut source)
        raise ValueError(f"{label} isn't remotable")  #150 (line in Coconut source)
    return _coconut_tail_call_of(staticLabel)(label)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkStatic)  #143 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #154 (line in Coconut source)

def mkClosure(func: _coconut.typing.Callable[..., _coconut_typevar_A_6]) -> _coconut.typing.Callable[..., Closure[_coconut_typevar_A_6]]:  #154 (line in Coconut source)
    """
    mkClosure :: Name -> Q Exp
    -- given a remotable function's arguments, what it's going to be with those
    """  #158 (line in Coconut source)
    decoder = staticCompose(  #159 (line in Coconut source)
        staticApply(staticLabel("$apply"), mkStatic(func)), staticLabel("$decode"))  #160 (line in Coconut source)
    return lambda *args: closure(decoder, encode(args))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkClosure)  #154 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #165 (line in Coconut source)

@_coconut_tco  #168 (line in Coconut source)
def staticClosure(static: Static[_coconut_typevar_A_7]) -> Closure[_coconut_typevar_A_7]:  #165 (line in Coconut source)
    """
    staticClosure :: Static a -> Closure a
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(closure)(staticConst(static), b"")  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(staticClosure)  #165 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def mkStaticClosure(func: T.Any) -> Closure[T.Any]:  #172 (line in Coconut source)
    """
    mkStaticClosure :: Name -> Q Exp
    -- something remotable itself, as a closure
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(staticClosure)(mkStatic(func))  #177 (line in Coconut source)


# Making static values and closures from others:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkStaticClosure)  #172 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #183 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #183 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #183 (line in Coconut source)

@_coconut_tco  #186 (line in Coconut source)
def staticCompose(g: Static[_coconut.typing.Callable[[_coconut_typevar_B_1], _coconut_typevar_C_0]], f: Static[_coconut.typing.Callable[[_coconut_typevar_A_8], _coconut_typevar_B_1]]) -> Static[_coconut.typing.Callable[[_coconut_typevar_A_8], _coconut_typevar_C_0]]:  #183 (line in Coconut source)
    """
    staticCompose :: Static (b -> c) -> Static (a -> b) -> Static (a -> c)
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(staticApply)(staticApply(staticLabel("$compose"), g), f)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(staticCompose)  #183 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def staticSplit(f: Static[T.Any], g: Static[T.Any]) -> Static[T.Any]:  #190 (line in Coconut source)
    """
    staticSplit :: Static (a -> b) -> Static (a' -> b') -> Static ((a, a') -> (b, b'))
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(staticApply)(staticApply(staticLabel("$split"), f), g)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(staticSplit)  #190 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #197 (line in Coconut source)

@_coconut_tco  #200 (line in Coconut source)
def staticConst(x: Static[_coconut_typevar_A_9]) -> Static[_coconut.typing.Callable[[T.Any], _coconut_typevar_A_9]]:  #197 (line in Coconut source)
    """
    staticConst :: Static a -> Static (b -> a)
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(staticApply)(staticLabel("$const"), x)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(staticConst)  #197 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def staticFlip(f: Static[T.Any]) -> Static[T.Any]:  #204 (line in Coconut source)
    """
    staticFlip :: Static (a -> b -> c) -> Static (b -> a -> c)
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(staticApply)(staticLabel("$flip"), f)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(staticFlip)  #204 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #211 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #211 (line in Coconut source)

@_coconut_tco  #214 (line in Coconut source)
def closureApplyStatic(func: Static[_coconut.typing.Callable[[_coconut_typevar_A_10], _coconut_typevar_B_2]], clos: Closure[_coconut_typevar_A_10]) -> Closure[_coconut_typevar_B_2]:  #211 (line in Coconut source)
    """
    closureApplyStatic :: Static (a -> b) -> Closure a -> Closure b
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(closure)(staticCompose(func, clos.decoder), clos.environment)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closureApplyStatic)  #211 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #218 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #218 (line in Coconut source)

@_coconut_tco  #221 (line in Coconut source)
def closureApply(func: Closure[_coconut.typing.Callable[[_coconut_typevar_A_11], _coconut_typevar_B_3]], arg: Closure[_coconut_typevar_A_11]) -> Closure[_coconut_typevar_B_3]:  #218 (line in Coconut source)
    """
    closureApply :: Closure (a -> b) -> Closure a -> Closure b
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(closure)(  #222 (line in Coconut source)
        staticCompose(  #223 (line in Coconut source)
            staticCompose(staticLabel("$app"), staticSplit(func.decoder, arg.decoder)),  #224 (line in Coconut source)
            staticLabel("$decode")),  #225 (line in Coconut source)
        encode((func.environment, arg.environment)))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closureApply)  #218 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #231 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #231 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #231 (line in Coconut source)

@_coconut_tco  #234 (line in Coconut source)
def closureCompose(g: Closure[_coconut.typing.Callable[[_coconut_typevar_B_4], _coconut_typevar_C_1]], f: Closure[_coconut.typing.Callable[[_coconut_typevar_A_12], _coconut_typevar_B_4]]) -> Closure[_coconut.typing.Callable[[_coconut_typevar_A_12], _coconut_typevar_C_1]]:  #231 (line in Coconut source)
    """
    closureCompose :: Closure (b -> c) -> Closure (a -> b) -> Closure (a -> c)
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(closureApply)(closureApplyStatic(staticLabel("$compose"), g), f)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closureCompose)  #231 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def closureSplit(f: Closure[T.Any], g: Closure[T.Any]) -> Closure[T.Any]:  #238 (line in Coconut source)
    """
    closureSplit :: Closure (a -> b) -> Closure (a' -> b') -> Closure ((a, a') -> (b, b'))
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(closureApply)(closureApplyStatic(staticLabel("$split"), f), g)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closureSplit)  #238 (line in Coconut source)


__all__ = [  #245 (line in Coconut source)
    "StaticLabel",  #246 (line in Coconut source)
    "Label",  #247 (line in Coconut source)
    "Apply",  #248 (line in Coconut source)
    "Static",  #249 (line in Coconut source)
    "Closure",  #250 (line in Coconut source)
    "RemoteTable",  #251 (line in Coconut source)
    "remotable",  #252 (line in Coconut source)
    "initRemoteTable",  #253 (line in Coconut source)
    "registerStatic",  #254 (line in Coconut source)
    "staticLabel",  #255 (line in Coconut source)
    "staticApply",  #256 (line in Coconut source)
    "unstatic",  #257 (line in Coconut source)
    "closure",  #258 (line in Coconut source)
    "unclosure",  #259 (line in Coconut source)
    "mkStatic",  #260 (line in Coconut source)
    "mkClosure",  #261 (line in Coconut source)
    "staticClosure",  #262 (line in Coconut source)
    "mkStaticClosure",  #263 (line in Coconut source)
    "staticCompose",  #264 (line in Coconut source)
    "staticSplit",  #265 (line in Coconut source)
    "staticConst",  #266 (line in Coconut source)
    "staticFlip",  #267 (line in Coconut source)
    "closureApplyStatic",  #268 (line in Coconut source)
    "closureApply",  #269 (line in Coconut source)
    "closureCompose",  #270 (line in Coconut source)
    "closureSplit"]  #271 (line in Coconut source)
