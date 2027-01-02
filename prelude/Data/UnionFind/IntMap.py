#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa4bcd796

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/UnionFind/IntMap.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.UnionFind.IntMap (the union-find package): sets of points that can be
joined, without mutation. Each change gives another PointSupply:

    supply, (a, b, c) = freshes(newPointSupply(), "abc")
    joined = union(supply, a, b)
    equivalent(joined, a, b)            # True
    equivalent(supply, a, b)            # False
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

import prelude.base.inttree as _inttree  #13 (line in Coconut source)


class _coconut_union__Link(_coconut.union_base):  #16 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    if TYPE_CHECKING:  #16 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Info], _coconut.typing.Type[_Joined]], ...]]'  #16 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Link]]'  #16 (line in Coconut source)
    else:  #16 (line in Coconut source)
        _coconut_union_variants = ('_Info', '_Joined')  #16 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Link = _coconut.class_named(_coconut_py_str('_Link'))(_coconut_union__Link)  #16 (line in Coconut source)
class _Info(_coconut_union__Link, _coconut.NamedTuple("_Info", [("rank", 'int'), ("descriptor", 'T.Any')]), _coconut.union_variant):  #17 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('rank', 'descriptor')  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        rank: int  #17 (line in Coconut source)
        descriptor: T.Any  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rank, descriptor,) = _coconut.data_field_getters(2)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rank', 'descriptor'))  #17 (line in Coconut source)
class _Joined(_coconut_union__Link, _coconut.NamedTuple("_Joined", [("to", 'int')]), _coconut.union_variant):  #18 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('to',)  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        to: int  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (to,) = _coconut.data_field_getters(1)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('to',))  #18 (line in Coconut source)


if TYPE_CHECKING:  #16 (line in Coconut source)
    _Link: _coconut.typing.TypeAlias = _Info | _Joined  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    _coconut_union__Link.__union_variants__ = (_Info, _Joined)  #16 (line in Coconut source)
    _coconut_union__Link.__union__ = _coconut_union__Link  #16 (line in Coconut source)
    _Link = _coconut_union__Link  #16 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #21 (line in Coconut source)
if TYPE_CHECKING:  #21 (line in Coconut source)
    class _coconut_data_fields_Point(_coconut.typing.Tuple['int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
        __match_args__ = ('number',)  #21 (line in Coconut source)
        def __new__(cls, number: 'int') -> 'Point[_coconut.typing.Any]':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def number(self) -> 'int':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    class _coconut_data_fields_Point(_coconut.NamedTuple("Point", [("number", 'int')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
        __slots__ = ()  #21 (line in Coconut source)
class Point(_coconut_data_fields_Point[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
    """
    newtype Point a
    """  #24 (line in Coconut source)


    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('number',)  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        number: int  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number,) = _coconut.data_field_getters(1)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number',))  #21 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #27 (line in Coconut source)
if TYPE_CHECKING:  #27 (line in Coconut source)
    class _coconut_data_fields_PointSupply(_coconut.typing.Tuple['int', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #27 (line in Coconut source)
        __match_args__ = ('next', 'links')  #27 (line in Coconut source)
        def __new__(cls, next: 'int', links: 'T.Any') -> 'PointSupply[_coconut.typing.Any]':  #27 (line in Coconut source)
            raise _coconut.NotImplementedError()  #27 (line in Coconut source)
        @_coconut.property  #27 (line in Coconut source)
        def next(self) -> 'int':  #27 (line in Coconut source)
            raise _coconut.NotImplementedError()  #27 (line in Coconut source)
        @_coconut.property  #27 (line in Coconut source)
        def links(self) -> 'T.Any':  #27 (line in Coconut source)
            raise _coconut.NotImplementedError()  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    class _coconut_data_fields_PointSupply(_coconut.NamedTuple("PointSupply", [("next", 'int'), ("links", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #27 (line in Coconut source)
        __slots__ = ()  #27 (line in Coconut source)
class PointSupply(_coconut_data_fields_PointSupply[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #27 (line in Coconut source)
    """
    data PointSupply a
    -- some points, and which of them have been joined
    """  #31 (line in Coconut source)

    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('next', 'links')  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        next: int  #27 (line in Coconut source)
        links: T.Any  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (next, links,) = _coconut.data_field_getters(2)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)

    def __repr__(self) -> str:  #33 (line in Coconut source)
        return f"<PointSupply of {self.next}>"  #33 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('next', 'links'))  #33 (line in Coconut source)

def newPointSupply() -> PointSupply[T.Any]:  #36 (line in Coconut source)
    """
    newPointSupply :: PointSupply a
    """  #39 (line in Coconut source)
    return PointSupply(0, None)  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newPointSupply)  #36 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #43 (line in Coconut source)

def fresh(supply: PointSupply[_coconut_typevar_A_2], x: _coconut_typevar_A_2) -> (_coconut.typing.Tuple[PointSupply[_coconut_typevar_A_2], Point[_coconut_typevar_A_2]]):  #43 (line in Coconut source)
    """
    fresh :: PointSupply a -> a -> (PointSupply a, Point a)
    -- with another point, which has a descriptor
    """  #47 (line in Coconut source)
    return (  #48 (line in Coconut source)
        PointSupply(  #49 (line in Coconut source)
            supply.next + 1, _inttree.insert(supply.next, _Info(0, x), supply.links)),  #50 (line in Coconut source)
        Point(supply.next))  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fresh)  #43 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #56 (line in Coconut source)

def freshes(supply: PointSupply[_coconut_typevar_A_3], xs: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> (_coconut.typing.Tuple[PointSupply[_coconut_typevar_A_3], T.List[Point[_coconut_typevar_A_3]]]):  #56 (line in Coconut source)
    """
    -- with a point for each of these (an addition of the prelude)
    """  #59 (line in Coconut source)
    supplies = (list)(scan(lambda so_far, x: fresh(so_far, x)[0], xs, supply))  #60 (line in Coconut source)
    return (supplies[-1], [Point(before.next) for before in supplies[:-1]])  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(freshes)  #56 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def _find(supply: PointSupply[T.Any], number: int) -> (_coconut.typing.Tuple[int, _Info]):  #64 (line in Coconut source)
    while True:  #64 (line in Coconut source)
        _coconut_case_match_to_0 = _inttree.lookup(number, supply.links)  #65 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #66 (line in Coconut source)
        if TYPE_CHECKING:  #66 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #66 (line in Coconut source)
            _coconut_match_set_name_to = _coconut.unmatched  #66 (line in Coconut source)
            to = _coconut.unmatched  #66 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Joined):  #66 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Joined and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Joined, '_Joined', 1)  #66 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #66 (line in Coconut source)
                _coconut_match_set_name_to = _coconut_match_temp_0[0]  #66 (line in Coconut source)
                _coconut_case_match_check_0 = True  #66 (line in Coconut source)
        if _coconut_case_match_check_0:  #66 (line in Coconut source)
            to = _coconut_match_set_name_to  #66 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #66 (line in Coconut source)
            try:  #66 (line in Coconut source)
                _coconut_tre_check_0 = _find is _coconut_recursive_func_0  #66 (line in Coconut source)
            except _coconut.NameError:  #66 (line in Coconut source)
                _coconut_tre_check_0 = False  #66 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #66 (line in Coconut source)
                (supply, number,) = (supply, to,)  #66 (line in Coconut source)
                continue  #66 (line in Coconut source)
            else:  #66 (line in Coconut source)
                return _coconut_tail_call_of(_find)(supply, to)  #66 (line in Coconut source)

        if TYPE_CHECKING:  #67 (line in Coconut source)
            info = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #67 (line in Coconut source)
            assert not _coconut.isinstance(_coconut_case_match_to_0, _Joined)  #67 (line in Coconut source)
        info = _coconut_case_match_to_0  #67 (line in Coconut source)
        return (number, info)  #67 (line in Coconut source)
        return None  #64 (line in Coconut source)


_coconut_recursive_func_0 = _find  #64 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find)  #64 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #70 (line in Coconut source)

def repr(supply: PointSupply[_coconut_typevar_A_4], point: Point[_coconut_typevar_A_4]) -> Point[_coconut_typevar_A_4]:  #70 (line in Coconut source)
    """
    repr :: PointSupply a -> Point a -> Point a
    -- the same point for everything that's in the set
    """  #74 (line in Coconut source)
    return Point(_find(supply, point.number)[0])  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repr)  #70 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #78 (line in Coconut source)

def descriptor(supply: PointSupply[_coconut_typevar_A_5], point: Point[_coconut_typevar_A_5]) -> _coconut_typevar_A_5:  #78 (line in Coconut source)
    """
    descriptor :: PointSupply a -> Point a -> a
    """  #81 (line in Coconut source)
    return _find(supply, point.number)[1].descriptor  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(descriptor)  #78 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #85 (line in Coconut source)

def equivalent(supply: PointSupply[_coconut_typevar_A_6], p1: Point[_coconut_typevar_A_6], p2: Point[_coconut_typevar_A_6]) -> bool:  #85 (line in Coconut source)
    """
    equivalent :: PointSupply a -> Point a -> Point a -> Bool
    """  #88 (line in Coconut source)
    return repr(supply, p1) == repr(supply, p2)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(equivalent)  #85 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #92 (line in Coconut source)

def union(supply: PointSupply[_coconut_typevar_A_7], p1: Point[_coconut_typevar_A_7], p2: Point[_coconut_typevar_A_7]) -> PointSupply[_coconut_typevar_A_7]:  #92 (line in Coconut source)
    """
    union :: PointSupply a -> Point a -> Point a -> PointSupply a
    -- with their sets joined, and the second one's descriptor
    """  #96 (line in Coconut source)
    a, x = _find(supply, p1.number)  #97 (line in Coconut source)
    b, y = _find(supply, p2.number)  #98 (line in Coconut source)
    if a == b:  #99 (line in Coconut source)
        return supply  #100 (line in Coconut source)
    smaller, larger = (b, a) if x.rank > y.rank else (a, b)  #101 (line in Coconut source)
    info = _Info(max(x.rank, y.rank) + (x.rank == y.rank), y.descriptor)  #102 (line in Coconut source)
    links = _inttree.insert(  #103 (line in Coconut source)
        larger, info, _inttree.insert(smaller, _Joined(larger), supply.links))  #104 (line in Coconut source)
    return PointSupply(supply.next, links)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #92 (line in Coconut source)


__all__ = [  #109 (line in Coconut source)
    "PointSupply",  #110 (line in Coconut source)
    "Point",  #111 (line in Coconut source)
    "newPointSupply",  #112 (line in Coconut source)
    "fresh",  #113 (line in Coconut source)
    "freshes",  #114 (line in Coconut source)
    "repr",  #115 (line in Coconut source)
    "descriptor",  #116 (line in Coconut source)
    "union",  #117 (line in Coconut source)
    "equivalent"]  #118 (line in Coconut source)
