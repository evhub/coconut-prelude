#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4006c697

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/PostgreSQL/Binary/Range.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
PostgreSQL.Binary.Range: everything between two bounds.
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



from prelude.base.deriving import deriving  #5 (line in Coconut source)
from prelude.base.deriving import Ord  #5 (line in Coconut source)
from prelude.base.deriving import Read  #5 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #9 (line in Coconut source)
@deriving(Ord, Read)  #8 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Bound'))  #9 (line in Coconut source)
class _coconut_union_Bound(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #9 (line in Coconut source)
    """
    data Bound a = Incl a | Excl a | Inf
    -- where a range ends: at a value that's still in it, at one that isn't, or nowhere
    """  #13 (line in Coconut source)
    __slots__ = ()  #9 (line in Coconut source)
    if TYPE_CHECKING:  #9 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Bound[_coconut.typing.Any]], ...]]'  #9 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Bound[_coconut.typing.Any]]]'  #9 (line in Coconut source)
    else:  #9 (line in Coconut source)
        _coconut_union_variants = ('Incl', 'Excl', 'Inf')  #9 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    class _coconut_data_fields_Incl(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #14 (line in Coconut source)
        __match_args__ = ('x',)  #14 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #14 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #14 (line in Coconut source)
        @_coconut.property  #14 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #14 (line in Coconut source)
            raise _coconut.NotImplementedError()  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    class _coconut_data_fields_Incl(_coconut.NamedTuple("Incl", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #14 (line in Coconut source)
        __slots__ = ()  #14 (line in Coconut source)
class Incl(_coconut_union_Bound[_coconut_typevar_A_0], _coconut_data_fields_Incl[_coconut_typevar_A_0], _coconut.union_variant):  #14 (line in Coconut source)
    __slots__ = ()  #14 (line in Coconut source)
    _coconut_is_data = True  #14 (line in Coconut source)
    __match_args__ = ('x',)  #14 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #14 (line in Coconut source)
    def __eq__(self, other):  #14 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #14 (line in Coconut source)
    def __hash__(self):  #14 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #14 (line in Coconut source)
    if not TYPE_CHECKING:  #14 (line in Coconut source)
        x: _coconut_typevar_A_0  #14 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #14 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #14 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #14 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #14 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #14 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #14 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #14 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #14 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #14 (line in Coconut source)
if TYPE_CHECKING:  #15 (line in Coconut source)
    class _coconut_data_fields_Excl(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #15 (line in Coconut source)
        __match_args__ = ('x',)  #15 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #15 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #15 (line in Coconut source)
        @_coconut.property  #15 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #15 (line in Coconut source)
            raise _coconut.NotImplementedError()  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    class _coconut_data_fields_Excl(_coconut.NamedTuple("Excl", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #15 (line in Coconut source)
        __slots__ = ()  #15 (line in Coconut source)
class Excl(_coconut_union_Bound[_coconut_typevar_A_0], _coconut_data_fields_Excl[_coconut_typevar_A_0], _coconut.union_variant):  #15 (line in Coconut source)
    __slots__ = ()  #15 (line in Coconut source)
    _coconut_is_data = True  #15 (line in Coconut source)
    __match_args__ = ('x',)  #15 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #15 (line in Coconut source)
    def __eq__(self, other):  #15 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #15 (line in Coconut source)
    def __hash__(self):  #15 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #15 (line in Coconut source)
    if not TYPE_CHECKING:  #15 (line in Coconut source)
        x: _coconut_typevar_A_0  #15 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #15 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #15 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #15 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #15 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #15 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #15 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #15 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #15 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #15 (line in Coconut source)
class Inf(_coconut_union_Bound[_coconut_typevar_A_0], _coconut.collections.namedtuple("Inf", ()), _coconut.union_variant):  #16 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ()  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)



if TYPE_CHECKING:  #9 (line in Coconut source)
    Bound: _coconut.typing.TypeAlias = _coconut.typing.Union[Incl[_coconut_typevar_A_0], Excl[_coconut_typevar_A_0], Inf[_coconut_typevar_A_0]]  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    _coconut_union_Bound.__union_variants__ = (Incl, Excl, Inf)  #9 (line in Coconut source)
    _coconut_union_Bound.__union__ = _coconut_union_Bound  #9 (line in Coconut source)
    Bound = _coconut_union_Bound  #9 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #20 (line in Coconut source)
if TYPE_CHECKING:  #20 (line in Coconut source)
    class _coconut_type_first_AnyRange(_coconut.type_first['AnyRange']): pass  # pyright: ignore[reportMissingTypeArgument]  #20 (line in Coconut source)
@deriving(Ord, Read)  #19 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('AnyRange'))  #20 (line in Coconut source)
class _coconut_union_AnyRange(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_1]):  #20 (line in Coconut source)
    """
    data Range a = Empty | Range (Bound a) (Bound a)
    """  #23 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    if TYPE_CHECKING:  #20 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_AnyRange[_coconut.typing.Any]], ...]]'  #20 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AnyRange[_coconut.typing.Any]]]'  #20 (line in Coconut source)
    else:  #20 (line in Coconut source)
        _coconut_union_variants = ('Empty', 'Range')  #20 (line in Coconut source)
class Empty(_coconut_union_AnyRange[_coconut_typevar_A_1], _coconut.collections.namedtuple("Empty", ()), _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ()  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

if TYPE_CHECKING:  #25 (line in Coconut source)
    class _coconut_data_tuple_Range(_coconut.typing.Tuple[_coconut.typing.Union['Bound[_coconut_typevar_A_1]', '_coconut_never_type_AnyRange'], 'Bound[_coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #25 (line in Coconut source)
        pass  #25 (line in Coconut source)
    class _coconut_data_fields_Range(_coconut_type_first_AnyRange, _coconut_data_tuple_Range[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #25 (line in Coconut source)
        __match_args__ = ('lower', 'upper')  #25 (line in Coconut source)
        def __new__(cls, lower: 'Bound[_coconut_typevar_A_1]', upper: 'Bound[_coconut_typevar_A_1]'):  #25 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def lower(self) -> 'Bound[_coconut_typevar_A_1]':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def upper(self) -> 'Bound[_coconut_typevar_A_1]':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    class _coconut_data_fields_Range(_coconut.NamedTuple("Range", [("lower", 'Bound[_coconut_typevar_A_1]'), ("upper", 'Bound[_coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #25 (line in Coconut source)
        __slots__ = ()  #25 (line in Coconut source)
class Range(_coconut_union_AnyRange[_coconut_typevar_A_1], _coconut_data_fields_Range[_coconut_typevar_A_1], _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('lower', 'upper')  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        lower: Bound[_coconut_typevar_A_1]  #25 (line in Coconut source)
        upper: Bound[_coconut_typevar_A_1]  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lower, upper,) = _coconut.data_field_getters(2)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lower', 'upper'))  #25 (line in Coconut source)


#: several ranges, such as an int4multirange's
if TYPE_CHECKING:  #20 (line in Coconut source)
    _coconut_never_type_AnyRange: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_Range[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #20 (line in Coconut source)
    AnyRange: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_AnyRange, Empty[_coconut_typevar_A_1], Range[_coconut_typevar_A_1]]  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    _coconut_union_AnyRange.__union_variants__ = (Empty, Range)  #20 (line in Coconut source)
    _coconut_union_AnyRange.__union__ = _coconut_union_AnyRange  #20 (line in Coconut source)
    AnyRange = _coconut_union_AnyRange  #20 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #29 (line in Coconut source)
if TYPE_CHECKING:  #29 (line in Coconut source)
    Multirange = _coconut.TypeAliasType("Multirange", '_coconut.typing.Sequence[AnyRange[_coconut_typevar_A_2]]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    Multirange = _coconut_type_alias('Multirange', '_coconut.typing.Sequence[AnyRange[_coconut_typevar_A_2]]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #29 (line in Coconut source)



__all__ = [  #32 (line in Coconut source)
    "Bound", "Incl", "Excl", "Inf", "AnyRange", "Empty", "Range", "Multirange"]  #33 (line in Coconut source)
