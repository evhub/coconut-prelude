#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd06d46e7

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Text/Pandoc/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Pandoc.Internal: what the types of a document are made of, from their
annotations, which both reading their JSON and walking a document go by.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #7 (line in Coconut source)
from collections.abc import Sequence as _Sequence  #7 (line in Coconut source)

from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Nothing  #9 (line in Coconut source)
from prelude.util import _union_of  #10 (line in Coconut source)
from prelude.util import _union_variants  #10 (line in Coconut source)
from prelude.util import field_types  #10 (line in Coconut source)
from prelude.util import type_parts  #10 (line in Coconut source)


class _coconut_union_Shape(_coconut.union_base):  #13 (line in Coconut source)
    """
    How a type is made from others: a list, a tuple, a Maybe, or a mapping from
    strs of them, a data type or a union, or anything else, such as a str.
    """  #17 (line in Coconut source)
    __slots__ = ()  #13 (line in Coconut source)
    if TYPE_CHECKING:  #13 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ListOf], _coconut.typing.Type[TupleOf], _coconut.typing.Type[MaybeOf], _coconut.typing.Type[FieldsOf], _coconut.typing.Type[DataOf], _coconut.typing.Type[Other]], ...]]'  #13 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Shape]]'  #13 (line in Coconut source)
    else:  #13 (line in Coconut source)
        _coconut_union_variants = ('ListOf', 'TupleOf', 'MaybeOf', 'FieldsOf', 'DataOf', 'Other')  #13 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Shape = _coconut.class_named(_coconut_py_str('Shape'))(_coconut_union_Shape)  #13 (line in Coconut source)
class ListOf(_coconut_union_Shape, _coconut.NamedTuple("ListOf", [("elem", 'T.Any')]), _coconut.union_variant):  #18 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('elem',)  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        elem: T.Any  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elem,) = _coconut.data_field_getters(1)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elem',))  #18 (line in Coconut source)
class TupleOf(_coconut_union_Shape, _coconut.NamedTuple("TupleOf", [("elems", 'T.Tuple[T.Any, ...]')]), _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('elems',)  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        elems: T.Tuple[T.Any, ...]  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elems,) = _coconut.data_field_getters(1)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elems',))  #19 (line in Coconut source)
class MaybeOf(_coconut_union_Shape, _coconut.NamedTuple("MaybeOf", [("elem", 'T.Any')]), _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('elem',)  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        elem: T.Any  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elem,) = _coconut.data_field_getters(1)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elem',))  #20 (line in Coconut source)
class FieldsOf(_coconut_union_Shape, _coconut.NamedTuple("FieldsOf", [("elem", 'T.Any')]), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('elem',)  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        elem: T.Any  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elem,) = _coconut.data_field_getters(1)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elem',))  #21 (line in Coconut source)
class DataOf(_coconut_union_Shape, _coconut.NamedTuple("DataOf", [("cls", 'T.Any')]), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('cls',)  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        cls: T.Any  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cls,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cls',))  #22 (line in Coconut source)
class Other(_coconut_union_Shape, _coconut.NamedTuple("Other", [("tp", 'T.Any')]), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('tp',)  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        tp: T.Any  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tp,) = _coconut.data_field_getters(1)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tp',))  #23 (line in Coconut source)


if TYPE_CHECKING:  #13 (line in Coconut source)
    Shape: _coconut.typing.TypeAlias = ListOf | TupleOf | MaybeOf | FieldsOf | DataOf | Other  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    _coconut_union_Shape.__union_variants__ = (ListOf, TupleOf, MaybeOf, FieldsOf, DataOf, Other)  #13 (line in Coconut source)
    _coconut_union_Shape.__union__ = _coconut_union_Shape  #13 (line in Coconut source)
    Shape = _coconut_union_Shape  #13 (line in Coconut source)

@memoize(None)  #26 (line in Coconut source)
@_coconut_lazy_annotated  #27 (line in Coconut source)
def shapeOf(tp: T.Any) -> Shape:  #27 (line in Coconut source)
    """The Shape of a type."""  #28 (line in Coconut source)
    origin, args = type_parts(tp)  #29 (line in Coconut source)
    if origin is Maybe or origin is Just:  #30 (line in Coconut source)
        return MaybeOf(args[0])  #31 (line in Coconut source)
    if origin is tuple:  #32 (line in Coconut source)
        return TupleOf(args)  #33 (line in Coconut source)
    if origin in (_Sequence, list):  #34 (line in Coconut source)
        return ListOf(args[0])  #35 (line in Coconut source)
    if origin is _Mapping:  #36 (line in Coconut source)
        return FieldsOf(args[1])  #37 (line in Coconut source)
    return (  #38 (line in Coconut source)
        DataOf(origin)  #39 (line in Coconut source)
        if _union_variants(origin)  #40 (line in Coconut source)
        or (_coconut.isinstance)(origin, type) and  #41 (line in Coconut source)
        _coconut.issubclass(origin, tuple)  #42 (line in Coconut source)
        and (hasattr)(origin, "_fields")  #43 (line in Coconut source)
        else Other(origin))  #44 (line in Coconut source)



@memoize(None)  #48 (line in Coconut source)
@_coconut_lazy_annotated  #49 (line in Coconut source)
def constructorsOf(cls: T.Any) -> T.Dict[str, T.Any]:  #49 (line in Coconut source)
    """The constructors of a data type by their names."""  #50 (line in Coconut source)
    return {c.__name__: c for c in _union_variants(cls) or (cls,)}  #51 (line in Coconut source)



@memoize(None)  #54 (line in Coconut source)
@_coconut_lazy_annotated  #55 (line in Coconut source)
def fieldsOf(constructor: T.Any) -> T.Tuple[T.Any, ...]:  #55 (line in Coconut source)
    """The types of a constructor's fields."""  #56 (line in Coconut source)
    return tuple(field_types(constructor).values())  #57 (line in Coconut source)



def partsOf(tp: T.Any) -> T.Tuple[T.Any, ...]:  #60 (line in Coconut source)
    """The types of everything that's directly in something of a type."""  #61 (line in Coconut source)
    _coconut_case_match_to_0 = shapeOf(tp)  #62 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #63 (line in Coconut source)
    if TYPE_CHECKING:  #63 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #63 (line in Coconut source)
        _coconut_match_set_name_elem = _coconut.unmatched  #63 (line in Coconut source)
        elem = _coconut.unmatched  #63 (line in Coconut source)
    _coconut_case_match_check_0 = True  #63 (line in Coconut source)
    if _coconut_case_match_check_0:  #63 (line in Coconut source)
        _coconut_case_match_check_0 = False  #63 (line in Coconut source)
        if not _coconut_case_match_check_0:  #63 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, ListOf):  #63 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is ListOf and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, ListOf, 'ListOf', 1)  #63 (line in Coconut source)
                if _coconut_match_temp_0 is not None:  #63 (line in Coconut source)
                    _coconut_match_set_name_elem = _coconut_match_temp_0[0]  #63 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_case_match_check_0:  #63 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #63 (line in Coconut source)

        if not _coconut_case_match_check_0:  #63 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, MaybeOf):  #63 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is MaybeOf and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, MaybeOf, 'MaybeOf', 1)  #63 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #63 (line in Coconut source)
                    _coconut_match_set_name_elem = _coconut_match_temp_1[0]  #63 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_case_match_check_0:  #63 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #63 (line in Coconut source)

        if not _coconut_case_match_check_0:  #63 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, FieldsOf):  #63 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is FieldsOf and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, FieldsOf, 'FieldsOf', 1)  #63 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #63 (line in Coconut source)
                    _coconut_match_set_name_elem = _coconut_match_temp_2[0]  #63 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_case_match_check_0:  #63 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #63 (line in Coconut source)

    if _coconut_case_match_check_0 is True:  #63 (line in Coconut source)
        return (elem,)  #63 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #64 (line in Coconut source)
        if TYPE_CHECKING:  #64 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #64 (line in Coconut source)
            _coconut_match_set_name_elems = _coconut.unmatched  #64 (line in Coconut source)
            elems = _coconut.unmatched  #64 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, TupleOf):  #64 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is TupleOf and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, TupleOf, 'TupleOf', 1)  #64 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #64 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_match_temp_3[0]  #64 (line in Coconut source)
                _coconut_case_match_check_0 = True  #64 (line in Coconut source)
        if _coconut_case_match_check_0:  #64 (line in Coconut source)
            elems = _coconut_match_set_name_elems  #64 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #64 (line in Coconut source)
            return elems  #64 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #65 (line in Coconut source)
        if TYPE_CHECKING:  #65 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #65 (line in Coconut source)
            _coconut_match_set_name_cls = _coconut.unmatched  #65 (line in Coconut source)
            cls = _coconut.unmatched  #65 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, DataOf):  #65 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is DataOf and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, DataOf, 'DataOf', 1)  #65 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #65 (line in Coconut source)
                _coconut_match_set_name_cls = _coconut_match_temp_4[0]  #65 (line in Coconut source)
                _coconut_case_match_check_0 = True  #65 (line in Coconut source)
        if _coconut_case_match_check_0:  #65 (line in Coconut source)
            cls = _coconut_match_set_name_cls  #65 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #65 (line in Coconut source)
            return tuple(flatten(map(fieldsOf, constructorsOf(cls).values())))  #65 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #66 (line in Coconut source)
        if TYPE_CHECKING:  #66 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #66 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Other):  #66 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Other and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Other, 'Other', 1)  #66 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #66 (line in Coconut source)
                _coconut_case_match_check_0 = True  #66 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #66 (line in Coconut source)
            return ()  #66 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #62 (line in Coconut source)
        if TYPE_CHECKING:  #62 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #62 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, ListOf) or _coconut.isinstance(_coconut_case_match_to_0, MaybeOf) or _coconut.isinstance(_coconut_case_match_to_0, FieldsOf) or _coconut.isinstance(_coconut_case_match_to_0, TupleOf) or _coconut.isinstance(_coconut_case_match_to_0, DataOf) or _coconut.isinstance(_coconut_case_match_to_0, Other):  #62 (line in Coconut source)
                _coconut.match_already_handled()  #62 (line in Coconut source)
            else:  #62 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #62 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #62 (line in Coconut source)

    raise _coconut_MatchError('match shapeOf(tp):', _coconut_case_match_to_0)  #62 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(partsOf)  #60 (line in Coconut source)


@memoize(None)  #69 (line in Coconut source)
@_coconut_tco  #70 (line in Coconut source)
@_coconut_lazy_annotated  #70 (line in Coconut source)
def within(tp: T.Any) -> T.FrozenSet[Shape]:  #70 (line in Coconut source)
    """The Shapes of everything that can be in something of a type, itself included."""  #71 (line in Coconut source)
    return _coconut_tail_call_of(_reached)((tp,), frozenset())  #72 (line in Coconut source)



@_coconut_tco  #75 (line in Coconut source)
def _reached(tps: _coconut.typing.Sequence[T.Any], found: T.FrozenSet[Shape]) -> T.FrozenSet[Shape]:  #75 (line in Coconut source)
    while True:  #75 (line in Coconut source)
        _coconut_where_new_0 = [tp for tp in tps if shapeOf(tp) not in found]  #79 (line in Coconut source)


        if not tps:  #76 (line in Coconut source)
            return found  #76 (line in Coconut source)
        try:  #76 (line in Coconut source)
            _coconut_tre_check_0 = _reached is _coconut_recursive_func_0  #76 (line in Coconut source)
        except _coconut.NameError:  #76 (line in Coconut source)
            _coconut_tre_check_0 = False  #76 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #76 (line in Coconut source)
            (tps, found,) = (  #76 (line in Coconut source)
                tuple((part for tp in _coconut_where_new_0 for part in partsOf(tp))), found | set(map(shapeOf, _coconut_where_new_0)),)  #77 (line in Coconut source)
            continue  #76 (line in Coconut source)
        else:  #76 (line in Coconut source)
            return _coconut_tail_call_of(_reached)(  #76 (line in Coconut source)
                tuple((part for tp in _coconut_where_new_0 for part in partsOf(tp))), found | set(map(shapeOf, _coconut_where_new_0)))  #77 (line in Coconut source)
        return None  #75 (line in Coconut source)

_coconut_recursive_func_0 = _reached  #75 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reached)  #75 (line in Coconut source)


if TYPE_CHECKING:  #82 (line in Coconut source)
    def typeOf(x: T.Any, wanted: T.Any) -> T.Any:  #82 (line in Coconut source)
        """
    The type of a value, where a list without anything in it is given one: the
    type that's being looked for.
    """  #82 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #89 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #88 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #88 (line in Coconut source)
            return Maybe[typeOf(_coconut_case_x_0, wanted)]  #88 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #89 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #89 (line in Coconut source)
            return Maybe[wanted]  #89 (line in Coconut source)
        _coconut_case_x_1 = x  #90 (line in Coconut source)
        if (hasattr)(_coconut_case_x_1, "_fields"):  #90 (line in Coconut source)
            return (type(_coconut_case_x_1) if (__coconut_none_coalesce_0__ := _union_of(type(_coconut_case_x_1))) is None else __coconut_none_coalesce_0__)  #90 (line in Coconut source)
        if _coconut.isinstance(x, tuple):  #91 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #91 (line in Coconut source)
            return T.Tuple[tuple((typeOf(y, wanted) for y in _coconut_case_x_2))]  #91 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #92 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #92 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #92 (line in Coconut source)
            return T.Mapping[str, typeOf(next(iter(_coconut_case_x_3.values())), wanted) if _coconut_case_x_3 else wanted]  #93 (line in Coconut source)
        if _coconut.isinstance(x, list):  #94 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #94 (line in Coconut source)
            return T.Sequence[typeOf(_coconut_case_x_4[0], wanted)] if _coconut_case_x_4 else (  #95 (line in Coconut source)
                wanted if (_coconut.isinstance)(shapeOf(wanted), ListOf) else T.Sequence[wanted])  #96 (line in Coconut source)
        _coconut_case_x_5 = _coconut_sentinel  #98 (line in Coconut source)
        return type(_coconut_case_x_5)  #98 (line in Coconut source)


else:  #82 (line in Coconut source)
    @_coconut_match_params('0 x, wanted', {"x": 'T.Any', "wanted": 'T.Any', "return": 'T.Any'})  #82 (line in Coconut source)
    def typeOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #82 (line in Coconut source)
        """
    The type of a value, where a list without anything in it is given one: the
    type that's being looked for.
    """  #82 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #82 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #82 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #82 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #82 (line in Coconut source)
        if not _coconut_match_check_0:  #88 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #88 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("wanted" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #88 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("wanted")  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #88 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                    _coconut_match_set_name_wanted = _coconut_match_temp_7  #88 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #88 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8[0]  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_0 = True  #88 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #88 (line in Coconut source)
                        _coconut_match_check_0 = None  #88 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Just, 'Just', 1, ())  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                x = _coconut_match_set_name_x  #88 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #88 (line in Coconut source)

                return Maybe[typeOf(x, wanted)]  #88 (line in Coconut source)

        if not _coconut_match_check_0:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #89 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("wanted" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #89 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("wanted")  #89 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #89 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_9, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #89 (line in Coconut source)
                    _coconut_match_set_name_wanted = _coconut_match_temp_10  #89 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_0 = True  #89 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #89 (line in Coconut source)
                        _coconut_match_check_0 = None  #89 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, Nothing, 'Nothing', 0, ())  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #89 (line in Coconut source)

                return Maybe[wanted]  #89 (line in Coconut source)

        if not _coconut_match_check_0:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #90 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #90 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #90 (line in Coconut source)
                if not _coconut_match_kwargs:  #90 (line in Coconut source)
                    _coconut_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)
                x = _coconut_match_set_name_x  #90 (line in Coconut source)
                if (hasattr)(x, "_fields"):  #90 (line in Coconut source)

                    return (type(x) if (__coconut_none_coalesce_0__ := _union_of(type(x))) is None else __coconut_none_coalesce_0__)  #90 (line in Coconut source)
                else:  #90 (line in Coconut source)
                    _coconut_match_check_0 = False  #90 (line in Coconut source)

        if not _coconut_match_check_0:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #91 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("wanted" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #91 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("wanted")  #91 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_12, tuple):  #91 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_12  #91 (line in Coconut source)
                    _coconut_match_set_name_wanted = _coconut_match_temp_13  #91 (line in Coconut source)
                    if not _coconut_match_kwargs:  #91 (line in Coconut source)
                        _coconut_match_check_0 = True  #91 (line in Coconut source)
            if _coconut_match_check_0:  #91 (line in Coconut source)
                x = _coconut_match_set_name_x  #91 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #91 (line in Coconut source)

                return T.Tuple[tuple((typeOf(y, wanted) for y in x))]  #91 (line in Coconut source)

        if not _coconut_match_check_0:  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #92 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("wanted" in _coconut_match_kwargs)):  #92 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #92 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("wanted")  #92 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_14, _Mapping):  #92 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14  #92 (line in Coconut source)
                    _coconut_match_set_name_wanted = _coconut_match_temp_15  #92 (line in Coconut source)
                    if not _coconut_match_kwargs:  #92 (line in Coconut source)
                        _coconut_match_check_0 = True  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)
                x = _coconut_match_set_name_x  #92 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #92 (line in Coconut source)

                return T.Mapping[str, typeOf(next(iter(x.values())), wanted) if x else wanted]  #93 (line in Coconut source)

        if not _coconut_match_check_0:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #94 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("wanted" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #94 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("wanted")  #94 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_16, list):  #94 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_16  #94 (line in Coconut source)
                    _coconut_match_set_name_wanted = _coconut_match_temp_17  #94 (line in Coconut source)
                    if not _coconut_match_kwargs:  #94 (line in Coconut source)
                        _coconut_match_check_0 = True  #94 (line in Coconut source)
            if _coconut_match_check_0:  #94 (line in Coconut source)
                x = _coconut_match_set_name_x  #94 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #94 (line in Coconut source)

                return T.Sequence[typeOf(x[0], wanted)] if x else (  #95 (line in Coconut source)
                    wanted if (_coconut.isinstance)(shapeOf(wanted), ListOf) else T.Sequence[wanted])  #96 (line in Coconut source)

        if not _coconut_match_check_0:  #98 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #98 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #98 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #98 (line in Coconut source)
                if not _coconut_match_kwargs:  #98 (line in Coconut source)
                    _coconut_match_check_0 = True  #98 (line in Coconut source)
            if _coconut_match_check_0:  #98 (line in Coconut source)
                x = _coconut_match_set_name_x  #98 (line in Coconut source)

                return type(x)  #98 (line in Coconut source)



        if not _coconut_match_check_0:  #82 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def typeOf', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #82 (line in Coconut source)




if TYPE_CHECKING:  #101 (line in Coconut source)
    def layer(shape: Shape, x: T.Any) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, T.Any])], _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], T.Any]]):  #101 (line in Coconut source)
        """
    What's directly in something of a Shape, each with its type, and a function
    that puts it together again from others in their places.
    """  #101 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #109 (line in Coconut source)
        if _coconut.isinstance(shape, ListOf):  #107 (line in Coconut source)
            _coconut_case_elem_0 = shape.elem  #107 (line in Coconut source)
            _coconut_case_xs_0 = x  #107 (line in Coconut source)
            return ([(_coconut_case_elem_0, x) for x in _coconut_case_xs_0], list)  #107 (line in Coconut source)
        if _coconut.isinstance(shape, TupleOf):  #108 (line in Coconut source)
            elems = shape.elems  #108 (line in Coconut source)
            _coconut_case_xs_1 = x  #108 (line in Coconut source)
            return (tuple(zip(elems, _coconut_case_xs_1)), tuple)  #108 (line in Coconut source)
        _coconut_case_item_0 = x  #109 (line in Coconut source)
        if _coconut.isinstance(shape, MaybeOf) and _coconut.bool():  #109 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Just)  #109 (line in Coconut source)
            _coconut_case_elem_1 = shape.elem  #109 (line in Coconut source)
            _coconut_case_x_6 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_0))[0]  #109 (line in Coconut source)
            return ([(_coconut_case_elem_1, _coconut_case_x_6),], _coconut_base_compose(_coconut.operator.itemgetter((0)), (Just, 0, False)))  #109 (line in Coconut source)
        if _coconut.isinstance(shape, FieldsOf):  #110 (line in Coconut source)
            _coconut_case_elem_2 = shape.elem  #111 (line in Coconut source)
            _coconut_case_fields_3 = x  #111 (line in Coconut source)
            return ([(_coconut_case_elem_2, x) for x in _coconut_case_fields_3.values()],  #111 (line in Coconut source)
                lambda xs: frozendict(zip(_coconut_case_fields_3, xs)))  #112 (line in Coconut source)
        if _coconut.isinstance(shape, DataOf):  #114 (line in Coconut source)
            return (tuple(zip(fieldsOf(type(x)), tuple.__iter__(x))),  #115 (line in Coconut source)
                lambda fields: makedata(type(x), *fields))  #116 (line in Coconut source)
        return ((), const(x))  #118 (line in Coconut source)


else:  #101 (line in Coconut source)
    @_coconut_match_params('1 shape, x', {"shape": 'Shape', "x": 'T.Any', "return": '(_coconut.typing.Tuple[_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, T.Any])], _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], T.Any]])'})  #101 (line in Coconut source)
    def layer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #101 (line in Coconut source)
        """
    What's directly in something of a Shape, each with its type, and a function
    that puts it together again from others in their places.
    """  #101 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #101 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #101 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #101 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #101 (line in Coconut source)
        if not _coconut_match_check_1:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #107 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #107 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #107 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, ListOf):  #107 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is ListOf and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, ListOf, 'ListOf', 1)  #107 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_19  #107 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #107 (line in Coconut source)
                        _coconut_match_set_name_elem = _coconut_match_temp_20[0]  #107 (line in Coconut source)
                        if not _coconut_match_kwargs:  #107 (line in Coconut source)
                            _coconut_match_check_1 = True  #107 (line in Coconut source)
            if _coconut_match_check_1:  #107 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #107 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #107 (line in Coconut source)

                return ([(elem, x) for x in xs], list)  #107 (line in Coconut source)

        if not _coconut_match_check_1:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #108 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #108 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, TupleOf):  #108 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is TupleOf and _coconut.len(_coconut_match_temp_21) == 1 else _coconut_match_data_fields(_coconut_match_temp_21, TupleOf, 'TupleOf', 1)  #108 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_22  #108 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #108 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_23[0]  #108 (line in Coconut source)
                        if not _coconut_match_kwargs:  #108 (line in Coconut source)
                            _coconut_match_check_1 = True  #108 (line in Coconut source)
            if _coconut_match_check_1:  #108 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #108 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #108 (line in Coconut source)

                return (tuple(zip(elems, xs)), tuple)  #108 (line in Coconut source)

        if not _coconut_match_check_1:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #109 (line in Coconut source)
            if _coconut_match_args_len == 2:  #109 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #109 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1]  #109 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_24, MaybeOf)) and (_coconut.isinstance(_coconut_match_temp_25, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #109 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is MaybeOf and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, MaybeOf, 'MaybeOf', 1)  #109 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_25, Just, 'Just', 1)  # type: _coconut_matched_fields  #109 (line in Coconut source)
                    if (_coconut_match_temp_26 is not None) and (_coconut_match_temp_27 is not None):  #109 (line in Coconut source)
                        _coconut_match_set_name_elem = _coconut_match_temp_26[0]  #109 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_27[0]  #109 (line in Coconut source)
                        if not _coconut_match_kwargs:  #109 (line in Coconut source)
                            _coconut_match_check_1 = True  #109 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #109 (line in Coconut source)
                        _coconut_match_check_1 = None  #109 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_25, Just, 'Just', 1, ())  #109 (line in Coconut source)
            if _coconut_match_check_1:  #109 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #109 (line in Coconut source)
                x = _coconut_match_set_name_x  #109 (line in Coconut source)

                return ([(elem, x),], _coconut_base_compose(_coconut.operator.itemgetter((0)), (Just, 0, False)))  #109 (line in Coconut source)

        if not _coconut_match_check_1:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #110 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, FieldsOf):  #110 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is FieldsOf and _coconut.len(_coconut_match_temp_28) == 1 else _coconut_match_data_fields(_coconut_match_temp_28, FieldsOf, 'FieldsOf', 1)  #110 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_29  #110 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #110 (line in Coconut source)
                        _coconut_match_set_name_elem = _coconut_match_temp_30[0]  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_1 = True  #110 (line in Coconut source)
            if _coconut_match_check_1:  #110 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #110 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #110 (line in Coconut source)

                return ([(elem, x) for x in fields.values()],  #111 (line in Coconut source)
                    lambda xs: frozendict(zip(fields, xs)))  #112 (line in Coconut source)

        if not _coconut_match_check_1:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #114 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #114 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, DataOf):  #114 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is DataOf and _coconut.len(_coconut_match_temp_31) == 1 else _coconut_match_data_fields(_coconut_match_temp_31, DataOf, 'DataOf', 1)  #114 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_32  #114 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_1 = True  #114 (line in Coconut source)
            if _coconut_match_check_1:  #114 (line in Coconut source)
                x = _coconut_match_set_name_x  #114 (line in Coconut source)

                return (tuple(zip(fieldsOf(type(x)), tuple.__iter__(x))),  #115 (line in Coconut source)
                    lambda fields: makedata(type(x), *fields))  #116 (line in Coconut source)

        if not _coconut_match_check_1:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #118 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #118 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_34  #118 (line in Coconut source)
                if not _coconut_match_kwargs:  #118 (line in Coconut source)
                    _coconut_match_check_1 = True  #118 (line in Coconut source)
            if _coconut_match_check_1:  #118 (line in Coconut source)
                x = _coconut_match_set_name_x  #118 (line in Coconut source)

                return ((), const(x))  #118 (line in Coconut source)



        if not _coconut_match_check_1:  #101 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def layer', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #101 (line in Coconut source)




__all__ = [  #121 (line in Coconut source)
    "Shape",  #122 (line in Coconut source)
    "ListOf",  #123 (line in Coconut source)
    "TupleOf",  #124 (line in Coconut source)
    "MaybeOf",  #125 (line in Coconut source)
    "FieldsOf",  #126 (line in Coconut source)
    "DataOf",  #127 (line in Coconut source)
    "Other",  #128 (line in Coconut source)
    "shapeOf",  #129 (line in Coconut source)
    "constructorsOf",  #130 (line in Coconut source)
    "fieldsOf",  #131 (line in Coconut source)
    "partsOf",  #132 (line in Coconut source)
    "within",  #133 (line in Coconut source)
    "typeOf",  #134 (line in Coconut source)
    "layer"]  #135 (line in Coconut source)
