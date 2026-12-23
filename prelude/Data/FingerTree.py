#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x549a8ce8

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../prelude-source/Data/FingerTree.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.FingerTree (the fingertree package): sequences that are quick to change
at both ends, to join, and to split by a measure of their elements.

The type of the elements says what an element's measure is, and the measures
are combined with their Monoid. What the measure is decides what the tree is:

    data Word_(text: str):
        def __measure__(self) = (Sum(1), Sum(len(self.text)))

    words = fromList(map(Word_, ["finger", "trees", "are", "fun"]))
    measure(words) == (Sum(4), Sum(17))
    before, after = split((def ((count, length)) => length.getSum > 12), words)
    # before has "finger" and "trees", which are 11 letters long

With a count, it's a list with random access; with a maximum, a priority queue
(see Data.PriorityQueue.FingerTree); and with the largest key, an ordered
sequence (see Data.IntervalMap.FingerTree).

viewl, viewr, cons, and snoc take constant time (amortized), and append,
split, and search logarithmic time. (<|) and (|>) are cons and snoc, since
Coconut has pipes with those names.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #25 (line in Coconut source)
    import typing as T  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    try:  #25 (line in Coconut source)
        T = _coconut.typing  #25 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #25 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #25 (line in Coconut source)

from prelude.base.classes import fmap  #27 (line in Coconut source)
from prelude.base.classes import asTypeOf  #27 (line in Coconut source)
from prelude.base.classes import mappend  #27 (line in Coconut source)
from prelude.base.classes import mempty  #27 (line in Coconut source)
from prelude.base.foldable import foldr  #28 (line in Coconut source)
from prelude.base.foldable import toList  #28 (line in Coconut source)
from prelude.base.foldable import traverse  #28 (line in Coconut source)
from prelude.base.instances import method  #29 (line in Coconut source)
from prelude.base.instances import defines  #29 (line in Coconut source)
from prelude.base.instances import noInstance  #29 (line in Coconut source)
from prelude.base.show import showParen  #30 (line in Coconut source)
from prelude.base.show import showsPrec  #30 (line in Coconut source)
from prelude.base.show import showString  #30 (line in Coconut source)
from prelude.base.types import error  #31 (line in Coconut source)


# Elements:


@_coconut_tco  #37 (line in Coconut source)
def measure(x: T.Any) -> T.Any:  #37 (line in Coconut source)
    """
    class Monoid v => Measured v a | a -> v where measure :: a -> v
    -- the __measure__ method of an element's type, and the measures of all of
    --  the elements of a FingerTree together, in constant time
    """  #42 (line in Coconut source)
    if (defines)(x, "__measure__"):  #43 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__measure__"))()  #43 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("Measured", x)  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(measure)  #37 (line in Coconut source)


class _Node(_coconut.typing.NamedTuple("_Node", [("total", 'T.Any'), ("items", 'T.Tuple[T.Any, ...]')])):  #46 (line in Coconut source)
    """Two or three elements, or nodes, which are the elements of the middle of a tree."""  #47 (line in Coconut source)

    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('total', 'items')  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        total: T.Any  #46 (line in Coconut source)
        items: T.Tuple[T.Any, ...]  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (total, items,) = _coconut.data_field_getters(2)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)

    def __measure__(self) -> T.Any:  #49 (line in Coconut source)
        return self.total  #49 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('total', 'items'))  #49 (line in Coconut source)

if TYPE_CHECKING:  # one to four elements, at either end of a tree  #52 (line in Coconut source)
    _Digit = _coconut.TypeAliasType("_Digit", 'T.Tuple[T.Any, ...]')  # type: _coconut.typing.TypeAlias  # one to four elements, at either end of a tree  #52 (line in Coconut source)
else:  # one to four elements, at either end of a tree  #52 (line in Coconut source)
    _Digit = _coconut_type_alias('_Digit', 'T.Tuple[T.Any, ...]', _coconut.globals())  # one to four elements, at either end of a tree  #52 (line in Coconut source)



class _coconut_union__Tree(_coconut.union_base):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    if TYPE_CHECKING:  #55 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Empty], _coconut.typing.Type[_Single], _coconut.typing.Type[_Deep]], ...]]'  #55 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Tree]]'  #55 (line in Coconut source)
    else:  #55 (line in Coconut source)
        _coconut_union_variants = ('_Empty', '_Single', '_Deep')  #55 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Tree'))(_coconut_union__Tree)  #55 (line in Coconut source)
class _Empty(_coconut_union__Tree, _coconut.collections.namedtuple("_Empty", ()), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ()  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)

class _Single(_coconut_union__Tree, _coconut.typing.NamedTuple("_Single", [("x", 'T.Any')]), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('x',)  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        x: T.Any  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #57 (line in Coconut source)
class _Deep(_coconut_union__Tree, _coconut.typing.NamedTuple("_Deep", [("total", 'T.Any'), ("front", '_Digit'), ("middle", '_Tree'), ("back", '_Digit')]), _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('total', 'front', 'middle', 'back')  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        total: T.Any  #58 (line in Coconut source)
        front: _Digit  #58 (line in Coconut source)
        middle: _Tree  #58 (line in Coconut source)
        back: _Digit  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (total, front, middle, back,) = _coconut.data_field_getters(4)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('total', 'front', 'middle', 'back'))  #58 (line in Coconut source)


if TYPE_CHECKING:  #55 (line in Coconut source)
    _Tree = _Empty | _Single | _Deep  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    _coconut_union__Tree.__union_variants__ = (_Empty, _Single, _Deep)  #55 (line in Coconut source)
    _coconut_union__Tree.__union__ = _coconut_union__Tree  #55 (line in Coconut source)
    _Tree = _coconut_union__Tree  #55 (line in Coconut source)

_empty = _Empty()  #61 (line in Coconut source)


def _total(xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #64 (line in Coconut source)
    return reduce(mappend, map(measure, xs))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_total)  #64 (line in Coconut source)


def _node(*items: T.Any) -> _Node:  #67 (line in Coconut source)
    return _Node(_total(items), items)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_node)  #67 (line in Coconut source)


if TYPE_CHECKING:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def _measure_tree(tree: _Tree) -> T.Any:  #70 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #70 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(tree: _Tree) -> None:  #70 (line in Coconut source)
        if _coconut.isinstance(tree, _Empty) or _coconut.isinstance(tree, _Single) or _coconut.isinstance(tree, _Deep):  #70 (line in Coconut source)
            pass  #70 (line in Coconut source)
        else:  #70 (line in Coconut source)
            _coconut.match_must_be_total(tree)  #70 (line in Coconut source)

else:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    @_coconut_match_params('1 tree', {"tree": '_Tree', "return": 'T.Any'})  #71 (line in Coconut source)
    def _measure_tree(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #70 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #70 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #70 (line in Coconut source)

        if TYPE_CHECKING:  #70 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #70 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #70 (line in Coconut source)
        if not _coconut_match_check_0:  #72 (line in Coconut source)
            if _coconut_match_args_len == 1:  #72 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #72 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, _Empty):  #72 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _Empty and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, _Empty, '_Empty', 0)  #72 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #72 (line in Coconut source)
                        if not _coconut_match_kwargs:  #72 (line in Coconut source)
                            _coconut_match_check_0 = True  #72 (line in Coconut source)
            if _coconut_match_check_0:  #72 (line in Coconut source)

                return mempty  #72 (line in Coconut source)

        if not _coconut_match_check_0:  #73 (line in Coconut source)
            if TYPE_CHECKING:  #73 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #73 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #73 (line in Coconut source)
                x = _coconut_sentinel  #73 (line in Coconut source)
            if _coconut_match_args_len == 1:  #73 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #73 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, _Single):  #73 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _Single and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, _Single, '_Single', 1)  #73 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #73 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #73 (line in Coconut source)
                        if not _coconut_match_kwargs:  #73 (line in Coconut source)
                            _coconut_match_check_0 = True  #73 (line in Coconut source)
            if _coconut_match_check_0:  #73 (line in Coconut source)
                x = _coconut_match_set_name_x  #73 (line in Coconut source)

                return _coconut_tail_call_of(measure)(x)  #73 (line in Coconut source)

        if not _coconut_match_check_0:  #74 (line in Coconut source)
            if TYPE_CHECKING:  #74 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #74 (line in Coconut source)
                _coconut_match_set_name_total = _coconut_sentinel  #74 (line in Coconut source)
                total = _coconut_sentinel  #74 (line in Coconut source)
            if _coconut_match_args_len == 1:  #74 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #74 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, _Deep):  #74 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is _Deep and _coconut.len(_coconut_match_temp_4) == 4 else _coconut_match_data_fields(_coconut_match_temp_4, _Deep, '_Deep', 4)  #74 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #74 (line in Coconut source)
                        _coconut_match_set_name_total = _coconut_match_temp_5[0]  #74 (line in Coconut source)
                        if not _coconut_match_kwargs:  #74 (line in Coconut source)
                            _coconut_match_check_0 = True  #74 (line in Coconut source)
            if _coconut_match_check_0:  #74 (line in Coconut source)
                total = _coconut_match_set_name_total  #74 (line in Coconut source)

                return total  #74 (line in Coconut source)



        if _coconut_match_check_0 is False:  #70 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _measure_tree:', _coconut_match_args, _coconut_match_kwargs)  #70 (line in Coconut source)




def _deep(front: _Digit, middle: _Tree, back: _Digit) -> _Tree:  #77 (line in Coconut source)
    return _Deep((mappend)((mappend)(_total(front), _measure_tree(middle)), _total(back)), front, middle, back)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_deep)  #77 (line in Coconut source)


if TYPE_CHECKING:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    def _build(xs: T.Tuple[T.Any, ...]) -> _Tree:  #81 (line in Coconut source)
        """The tree of any number of elements, a layer at a time."""  #81 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    @_coconut_match_params('0 xs', {"xs": 'T.Tuple[T.Any, ...]', "return": '_Tree'})  #82 (line in Coconut source)
    def _build(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #81 (line in Coconut source)
        """The tree of any number of elements, a layer at a time."""  #81 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #81 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #81 (line in Coconut source)

        if TYPE_CHECKING:  #81 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #81 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #81 (line in Coconut source)
        if not _coconut_match_check_1:  #84 (line in Coconut source)
            if _coconut_match_args_len == 1:  #84 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #84 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 0):  #84 (line in Coconut source)
                    if not _coconut_match_kwargs:  #84 (line in Coconut source)
                        _coconut_match_check_1 = True  #84 (line in Coconut source)
            if _coconut_match_check_1:  #84 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #84 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _build:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #84 (line in Coconut source)

                return _empty  #84 (line in Coconut source)

        if not _coconut_match_check_1:  #85 (line in Coconut source)
            if TYPE_CHECKING:  #85 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #85 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #85 (line in Coconut source)
                x = _coconut_sentinel  #85 (line in Coconut source)
            if _coconut_match_args_len == 1:  #85 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #85 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 1):  #85 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7[0]  #85 (line in Coconut source)
                    if not _coconut_match_kwargs:  #85 (line in Coconut source)
                        _coconut_match_check_1 = True  #85 (line in Coconut source)
            if _coconut_match_check_1:  #85 (line in Coconut source)
                x = _coconut_match_set_name_x  #85 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #85 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _build:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #85 (line in Coconut source)

                return _Single(x)  #85 (line in Coconut source)

        if not _coconut_match_check_1:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #86 (line in Coconut source)
            if TYPE_CHECKING:  #86 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #86 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #86 (line in Coconut source)
                xs = _coconut_sentinel  #86 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #86 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_8  #86 (line in Coconut source)
                if not _coconut_match_kwargs:  #86 (line in Coconut source)
                    _coconut_match_check_1 = True  #86 (line in Coconut source)
            if _coconut_match_check_1:  #86 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #86 (line in Coconut source)
                if len(xs) <= 8:  #86 (line in Coconut source)

                    return _coconut_tail_call_of(_deep)(xs[:len(xs) // 2], _empty, xs[len(xs) // 2:])  #86 (line in Coconut source)
                else:  #86 (line in Coconut source)
                    _coconut_match_check_1 = False  #86 (line in Coconut source)

        if not _coconut_match_check_1:  #87 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #87 (line in Coconut source)
            if TYPE_CHECKING:  #87 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #87 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #87 (line in Coconut source)
                xs = _coconut_sentinel  #87 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #87 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_9  #87 (line in Coconut source)
                if not _coconut_match_kwargs:  #87 (line in Coconut source)
                    _coconut_match_check_1 = True  #87 (line in Coconut source)
            if _coconut_match_check_1:  #87 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #87 (line in Coconut source)

                _coconut_where_front_0 = 2 + (len(xs) - 2) % 3  #88 (line in Coconut source)


                return _coconut_tail_call_of(_deep)(xs[:_coconut_where_front_0], _build(tuple(starmap(_node, groupsof(3, xs[_coconut_where_front_0:-3])))), xs[-3:])  #87 (line in Coconut source)


        if _coconut_match_check_1 is False:  #81 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _build:', _coconut_match_args, _coconut_match_kwargs)  #81 (line in Coconut source)




if TYPE_CHECKING:  #91 (line in Coconut source)
    def _items(tree: _Tree) -> _coconut.typing.Iterable[T.Any]:  #91 (line in Coconut source)
        """The elements of a tree."""  #91 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #91 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(tree: _Tree) -> None:  #91 (line in Coconut source)
        if _coconut.isinstance(tree, _Empty) or _coconut.isinstance(tree, _Single) or _coconut.isinstance(tree, _Deep):  #91 (line in Coconut source)
            pass  #91 (line in Coconut source)
        else:  #91 (line in Coconut source)
            _coconut.match_must_be_total(tree)  #91 (line in Coconut source)

else:  #91 (line in Coconut source)
    @_coconut_match_params('1 tree', {"tree": '_Tree', "return": '_coconut.typing.Iterable[T.Any]'})  #91 (line in Coconut source)
    def _items(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #91 (line in Coconut source)
        """The elements of a tree."""  #91 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #91 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #91 (line in Coconut source)

        if TYPE_CHECKING:  #91 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #91 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #91 (line in Coconut source)
        if not _coconut_match_check_2:  #94 (line in Coconut source)
            if _coconut_match_args_len == 1:  #94 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #94 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, _Empty):  #94 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is _Empty and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, _Empty, '_Empty', 0)  #94 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_2 = True  #94 (line in Coconut source)
            if _coconut_match_check_2:  #94 (line in Coconut source)

                return ()  #94 (line in Coconut source)

        if not _coconut_match_check_2:  #95 (line in Coconut source)
            if TYPE_CHECKING:  #95 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #95 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #95 (line in Coconut source)
                x = _coconut_sentinel  #95 (line in Coconut source)
            if _coconut_match_args_len == 1:  #95 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #95 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, _Single):  #95 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is _Single and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, _Single, '_Single', 1)  #95 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #95 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_13[0]  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_2 = True  #95 (line in Coconut source)
            if _coconut_match_check_2:  #95 (line in Coconut source)
                x = _coconut_match_set_name_x  #95 (line in Coconut source)

                return (x,)  #95 (line in Coconut source)

        if not _coconut_match_check_2:  #96 (line in Coconut source)
            if TYPE_CHECKING:  #96 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #96 (line in Coconut source)
                _coconut_match_set_name_front = _coconut_sentinel  #96 (line in Coconut source)
                _coconut_match_set_name_middle = _coconut_sentinel  #96 (line in Coconut source)
                _coconut_match_set_name_back = _coconut_sentinel  #96 (line in Coconut source)
                front = _coconut_sentinel  #96 (line in Coconut source)
                middle = _coconut_sentinel  #96 (line in Coconut source)
                back = _coconut_sentinel  #96 (line in Coconut source)
            if _coconut_match_args_len == 1:  #96 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #96 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, _Deep):  #96 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is _Deep and _coconut.len(_coconut_match_temp_14) == 4 else _coconut_match_data_fields(_coconut_match_temp_14, _Deep, '_Deep', 4)  #96 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #96 (line in Coconut source)
                        _coconut_match_set_name_front = _coconut_match_temp_15[1]  #96 (line in Coconut source)
                        _coconut_match_set_name_middle = _coconut_match_temp_15[2]  #96 (line in Coconut source)
                        _coconut_match_set_name_back = _coconut_match_temp_15[3]  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_2 = True  #96 (line in Coconut source)
            if _coconut_match_check_2:  #96 (line in Coconut source)
                front = _coconut_match_set_name_front  #96 (line in Coconut source)
                middle = _coconut_match_set_name_middle  #96 (line in Coconut source)
                back = _coconut_match_set_name_back  #96 (line in Coconut source)

                return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: front), lambda: flatten(map(((lambda _coconut_obj: _coconut_obj.items) if TYPE_CHECKING else _coconut.operator.attrgetter("items")), _items(middle))), _coconut_eager_thunk(lambda: back))))  #96 (line in Coconut source)



        if _coconut_match_check_2 is False:  #91 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _items:', _coconut_match_args, _coconut_match_kwargs)  #91 (line in Coconut source)




if TYPE_CHECKING:  #99 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    def _cons(x: T.Any, tree: _Tree) -> _Tree:  #99 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #99 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(x: T.Any, tree: _Tree) -> None:  #99 (line in Coconut source)
        if _coconut.isinstance(tree, _Empty) or _coconut.isinstance(tree, _Single) or _coconut.isinstance(tree, _Deep):  #99 (line in Coconut source)
            pass  #99 (line in Coconut source)
        else:  #99 (line in Coconut source)
            _coconut.match_must_be_total(tree)  #99 (line in Coconut source)

else:  #99 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    @_coconut_match_params('2 x, tree', {"x": 'T.Any', "tree": '_Tree', "return": '_Tree'})  #100 (line in Coconut source)
    def _cons(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #99 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #99 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #99 (line in Coconut source)

        if TYPE_CHECKING:  #99 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #99 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #99 (line in Coconut source)
        if not _coconut_match_check_3:  #101 (line in Coconut source)
            if TYPE_CHECKING:  #101 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #101 (line in Coconut source)
                x = _coconut_sentinel  #101 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #101 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #101 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #101 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, _Empty):  #101 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is _Empty and _coconut.len(_coconut_match_temp_16) == 0 else _coconut_match_data_fields(_coconut_match_temp_16, _Empty, '_Empty', 0)  #101 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #101 (line in Coconut source)
                            _coconut_match_check_3 = True  #101 (line in Coconut source)
            if _coconut_match_check_3:  #101 (line in Coconut source)
                x = _coconut_match_set_name_x  #101 (line in Coconut source)

                return _Single(x)  #101 (line in Coconut source)

        if not _coconut_match_check_3:  #102 (line in Coconut source)
            if TYPE_CHECKING:  #102 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #102 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #102 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #102 (line in Coconut source)
                x = _coconut_sentinel  #102 (line in Coconut source)
                y = _coconut_sentinel  #102 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #102 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #102 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #102 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, _Single):  #102 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is _Single and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, _Single, '_Single', 1)  #102 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #102 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_19[0]  #102 (line in Coconut source)
                        if not _coconut_match_kwargs:  #102 (line in Coconut source)
                            _coconut_match_check_3 = True  #102 (line in Coconut source)
            if _coconut_match_check_3:  #102 (line in Coconut source)
                x = _coconut_match_set_name_x  #102 (line in Coconut source)
                y = _coconut_match_set_name_y  #102 (line in Coconut source)

                return _coconut_tail_call_of(_deep)((x,), _empty, (y,))  #102 (line in Coconut source)

        if not _coconut_match_check_3:  #103 (line in Coconut source)
            if TYPE_CHECKING:  #103 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #103 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #103 (line in Coconut source)
                _coconut_match_set_name_total = _coconut_sentinel  #103 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #103 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #103 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #103 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #103 (line in Coconut source)
                _coconut_match_set_name_middle = _coconut_sentinel  #103 (line in Coconut source)
                _coconut_match_set_name_back = _coconut_sentinel  #103 (line in Coconut source)
                x = _coconut_sentinel  #103 (line in Coconut source)
                total = _coconut_sentinel  #103 (line in Coconut source)
                a = _coconut_sentinel  #103 (line in Coconut source)
                b = _coconut_sentinel  #103 (line in Coconut source)
                c = _coconut_sentinel  #103 (line in Coconut source)
                d = _coconut_sentinel  #103 (line in Coconut source)
                middle = _coconut_sentinel  #103 (line in Coconut source)
                back = _coconut_sentinel  #103 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #103 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #103 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #103 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, _Deep):  #103 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is _Deep and _coconut.len(_coconut_match_temp_20) == 4 else _coconut_match_data_fields(_coconut_match_temp_20, _Deep, '_Deep', 4)  #103 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #103 (line in Coconut source)
                        _coconut_match_set_name_total = _coconut_match_temp_21[0]  #103 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_21[1]  #103 (line in Coconut source)
                        _coconut_match_set_name_middle = _coconut_match_temp_21[2]  #103 (line in Coconut source)
                        _coconut_match_set_name_back = _coconut_match_temp_21[3]  #103 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_22) == 4):  #103 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_22[0]  #103 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_22[1]  #103 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_22[2]  #103 (line in Coconut source)
                            _coconut_match_set_name_d = _coconut_match_temp_22[3]  #103 (line in Coconut source)
                            if not _coconut_match_kwargs:  #103 (line in Coconut source)
                                _coconut_match_check_3 = True  #103 (line in Coconut source)
            if _coconut_match_check_3:  #103 (line in Coconut source)
                x = _coconut_match_set_name_x  #103 (line in Coconut source)
                total = _coconut_match_set_name_total  #103 (line in Coconut source)
                a = _coconut_match_set_name_a  #103 (line in Coconut source)
                b = _coconut_match_set_name_b  #103 (line in Coconut source)
                c = _coconut_match_set_name_c  #103 (line in Coconut source)
                d = _coconut_match_set_name_d  #103 (line in Coconut source)
                middle = _coconut_match_set_name_middle  #103 (line in Coconut source)
                back = _coconut_match_set_name_back  #103 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #103 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _cons:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #103 (line in Coconut source)

                return _Deep((mappend)(measure(x), total), (x, a), _cons(_node(b, c, d), middle), back)  #104 (line in Coconut source)

        if not _coconut_match_check_3:  #105 (line in Coconut source)
            if TYPE_CHECKING:  #105 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #105 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #105 (line in Coconut source)
                _coconut_match_set_name_total = _coconut_sentinel  #105 (line in Coconut source)
                _coconut_match_set_name_front = _coconut_sentinel  #105 (line in Coconut source)
                _coconut_match_set_name_middle = _coconut_sentinel  #105 (line in Coconut source)
                _coconut_match_set_name_back = _coconut_sentinel  #105 (line in Coconut source)
                x = _coconut_sentinel  #105 (line in Coconut source)
                total = _coconut_sentinel  #105 (line in Coconut source)
                front = _coconut_sentinel  #105 (line in Coconut source)
                middle = _coconut_sentinel  #105 (line in Coconut source)
                back = _coconut_sentinel  #105 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #105 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #105 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #105 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, _Deep):  #105 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is _Deep and _coconut.len(_coconut_match_temp_23) == 4 else _coconut_match_data_fields(_coconut_match_temp_23, _Deep, '_Deep', 4)  #105 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #105 (line in Coconut source)
                        _coconut_match_set_name_total = _coconut_match_temp_24[0]  #105 (line in Coconut source)
                        _coconut_match_set_name_front = _coconut_match_temp_24[1]  #105 (line in Coconut source)
                        _coconut_match_set_name_middle = _coconut_match_temp_24[2]  #105 (line in Coconut source)
                        _coconut_match_set_name_back = _coconut_match_temp_24[3]  #105 (line in Coconut source)
                        if not _coconut_match_kwargs:  #105 (line in Coconut source)
                            _coconut_match_check_3 = True  #105 (line in Coconut source)
            if _coconut_match_check_3:  #105 (line in Coconut source)
                x = _coconut_match_set_name_x  #105 (line in Coconut source)
                total = _coconut_match_set_name_total  #105 (line in Coconut source)
                front = _coconut_match_set_name_front  #105 (line in Coconut source)
                middle = _coconut_match_set_name_middle  #105 (line in Coconut source)
                back = _coconut_match_set_name_back  #105 (line in Coconut source)

                return _Deep((mappend)(measure(x), total), (x, *front), middle, back)  #105 (line in Coconut source)



        if _coconut_match_check_3 is False:  #99 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cons:', _coconut_match_args, _coconut_match_kwargs)  #99 (line in Coconut source)




if TYPE_CHECKING:  #108 (line in Coconut source)
    @_coconut_tco  #108 (line in Coconut source)
    def _snoc(tree: _Tree, x: T.Any) -> _Tree:  #108 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #108 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_3(tree: _Tree, x: T.Any) -> None:  #108 (line in Coconut source)
        if _coconut.isinstance(tree, _Empty) or _coconut.isinstance(tree, _Single) or _coconut.isinstance(tree, _Deep):  #108 (line in Coconut source)
            pass  #108 (line in Coconut source)
        else:  #108 (line in Coconut source)
            _coconut.match_must_be_total(tree)  #108 (line in Coconut source)

else:  #108 (line in Coconut source)
    @_coconut_tco  #108 (line in Coconut source)
    @_coconut_match_params('1 tree, x', {"tree": '_Tree', "x": 'T.Any', "return": '_Tree'})  #109 (line in Coconut source)
    def _snoc(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #108 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #108 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #108 (line in Coconut source)

        if TYPE_CHECKING:  #108 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #108 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #108 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #108 (line in Coconut source)
        if not _coconut_match_check_4:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
            if TYPE_CHECKING:  #110 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #110 (line in Coconut source)
                x = _coconut_sentinel  #110 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #110 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, _Empty):  #110 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is _Empty and _coconut.len(_coconut_match_temp_25) == 0 else _coconut_match_data_fields(_coconut_match_temp_25, _Empty, '_Empty', 0)  #110 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_26  #110 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_4 = True  #110 (line in Coconut source)
            if _coconut_match_check_4:  #110 (line in Coconut source)
                x = _coconut_match_set_name_x  #110 (line in Coconut source)

                return _Single(x)  #110 (line in Coconut source)

        if not _coconut_match_check_4:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #111 (line in Coconut source)
            if TYPE_CHECKING:  #111 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #111 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #111 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #111 (line in Coconut source)
                y = _coconut_sentinel  #111 (line in Coconut source)
                x = _coconut_sentinel  #111 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #111 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, _Single):  #111 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is _Single and _coconut.len(_coconut_match_temp_28) == 1 else _coconut_match_data_fields(_coconut_match_temp_28, _Single, '_Single', 1)  #111 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_29  #111 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #111 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_30[0]  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_4 = True  #111 (line in Coconut source)
            if _coconut_match_check_4:  #111 (line in Coconut source)
                y = _coconut_match_set_name_y  #111 (line in Coconut source)
                x = _coconut_match_set_name_x  #111 (line in Coconut source)

                return _coconut_tail_call_of(_deep)((y,), _empty, (x,))  #111 (line in Coconut source)

        if not _coconut_match_check_4:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
            if TYPE_CHECKING:  #112 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #112 (line in Coconut source)
                _coconut_match_set_name_total = _coconut_sentinel  #112 (line in Coconut source)
                _coconut_match_set_name_front = _coconut_sentinel  #112 (line in Coconut source)
                _coconut_match_set_name_middle = _coconut_sentinel  #112 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #112 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #112 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #112 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #112 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #112 (line in Coconut source)
                total = _coconut_sentinel  #112 (line in Coconut source)
                front = _coconut_sentinel  #112 (line in Coconut source)
                middle = _coconut_sentinel  #112 (line in Coconut source)
                a = _coconut_sentinel  #112 (line in Coconut source)
                b = _coconut_sentinel  #112 (line in Coconut source)
                c = _coconut_sentinel  #112 (line in Coconut source)
                d = _coconut_sentinel  #112 (line in Coconut source)
                x = _coconut_sentinel  #112 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #112 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, _Deep):  #112 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is _Deep and _coconut.len(_coconut_match_temp_31) == 4 else _coconut_match_data_fields(_coconut_match_temp_31, _Deep, '_Deep', 4)  #112 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_32  #112 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #112 (line in Coconut source)
                        _coconut_match_set_name_total = _coconut_match_temp_33[0]  #112 (line in Coconut source)
                        _coconut_match_set_name_front = _coconut_match_temp_33[1]  #112 (line in Coconut source)
                        _coconut_match_set_name_middle = _coconut_match_temp_33[2]  #112 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_temp_33[3]  #112 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_34) == 4):  #112 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_34[0]  #112 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_34[1]  #112 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_34[2]  #112 (line in Coconut source)
                            _coconut_match_set_name_d = _coconut_match_temp_34[3]  #112 (line in Coconut source)
                            if not _coconut_match_kwargs:  #112 (line in Coconut source)
                                _coconut_match_check_4 = True  #112 (line in Coconut source)
            if _coconut_match_check_4:  #112 (line in Coconut source)
                total = _coconut_match_set_name_total  #112 (line in Coconut source)
                front = _coconut_match_set_name_front  #112 (line in Coconut source)
                middle = _coconut_match_set_name_middle  #112 (line in Coconut source)
                a = _coconut_match_set_name_a  #112 (line in Coconut source)
                b = _coconut_match_set_name_b  #112 (line in Coconut source)
                c = _coconut_match_set_name_c  #112 (line in Coconut source)
                d = _coconut_match_set_name_d  #112 (line in Coconut source)
                x = _coconut_match_set_name_x  #112 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #112 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _snoc:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #112 (line in Coconut source)

                return _Deep((mappend)(total, measure(x)), front, _snoc(middle, _node(a, b, c)), (d, x))  #113 (line in Coconut source)

        if not _coconut_match_check_4:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #114 (line in Coconut source)
            if TYPE_CHECKING:  #114 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #114 (line in Coconut source)
                _coconut_match_set_name_total = _coconut_sentinel  #114 (line in Coconut source)
                _coconut_match_set_name_front = _coconut_sentinel  #114 (line in Coconut source)
                _coconut_match_set_name_middle = _coconut_sentinel  #114 (line in Coconut source)
                _coconut_match_set_name_back = _coconut_sentinel  #114 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #114 (line in Coconut source)
                total = _coconut_sentinel  #114 (line in Coconut source)
                front = _coconut_sentinel  #114 (line in Coconut source)
                middle = _coconut_sentinel  #114 (line in Coconut source)
                back = _coconut_sentinel  #114 (line in Coconut source)
                x = _coconut_sentinel  #114 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #114 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #114 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, _Deep):  #114 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is _Deep and _coconut.len(_coconut_match_temp_35) == 4 else _coconut_match_data_fields(_coconut_match_temp_35, _Deep, '_Deep', 4)  #114 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_36  #114 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #114 (line in Coconut source)
                        _coconut_match_set_name_total = _coconut_match_temp_37[0]  #114 (line in Coconut source)
                        _coconut_match_set_name_front = _coconut_match_temp_37[1]  #114 (line in Coconut source)
                        _coconut_match_set_name_middle = _coconut_match_temp_37[2]  #114 (line in Coconut source)
                        _coconut_match_set_name_back = _coconut_match_temp_37[3]  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_4 = True  #114 (line in Coconut source)
            if _coconut_match_check_4:  #114 (line in Coconut source)
                total = _coconut_match_set_name_total  #114 (line in Coconut source)
                front = _coconut_match_set_name_front  #114 (line in Coconut source)
                middle = _coconut_match_set_name_middle  #114 (line in Coconut source)
                back = _coconut_match_set_name_back  #114 (line in Coconut source)
                x = _coconut_match_set_name_x  #114 (line in Coconut source)

                return _Deep((mappend)(total, measure(x)), front, middle, (*back, x))  #114 (line in Coconut source)



        if _coconut_match_check_4 is False:  #108 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _snoc:', _coconut_match_args, _coconut_match_kwargs)  #108 (line in Coconut source)




if TYPE_CHECKING:  #117 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    def _deep_front(front: _Digit, middle: _Tree, back: _Digit) -> _Tree:  #117 (line in Coconut source)
        """_deep, for a front that might have nothing in it."""  #117 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #117 (line in Coconut source)
else:  #117 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    @_coconut_match_params('0 front, middle, back', {"front": '_Digit', "middle": '_Tree', "back": '_Digit', "return": '_Tree'})  #118 (line in Coconut source)
    def _deep_front(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #117 (line in Coconut source)
        """_deep, for a front that might have nothing in it."""  #117 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #117 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #117 (line in Coconut source)

        if TYPE_CHECKING:  #117 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #117 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #117 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #117 (line in Coconut source)
        if not _coconut_match_check_5:  #120 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #120 (line in Coconut source)
            if TYPE_CHECKING:  #120 (line in Coconut source)
                _coconut_match_set_name_back = _coconut_sentinel  #120 (line in Coconut source)
                back = _coconut_sentinel  #120 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("back" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #120 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1]  #120 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("back")  #120 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_38) == 0) and (_coconut.isinstance(_coconut_match_temp_39, _Empty)):  #120 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is _Empty and _coconut.len(_coconut_match_temp_39) == 0 else _coconut_match_data_fields(_coconut_match_temp_39, _Empty, '_Empty', 0)  #120 (line in Coconut source)
                    _coconut_match_set_name_back = _coconut_match_temp_40  #120 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_5 = True  #120 (line in Coconut source)
            if _coconut_match_check_5:  #120 (line in Coconut source)
                back = _coconut_match_set_name_back  #120 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #120 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _deep_front:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #120 (line in Coconut source)

                return _coconut_tail_call_of(_build)(back)  #120 (line in Coconut source)

        if not _coconut_match_check_5:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #121 (line in Coconut source)
            if TYPE_CHECKING:  #121 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #121 (line in Coconut source)
                _coconut_match_set_name_middle = _coconut_sentinel  #121 (line in Coconut source)
                _coconut_match_set_name_back = _coconut_sentinel  #121 (line in Coconut source)
                middle = _coconut_sentinel  #121 (line in Coconut source)
                back = _coconut_sentinel  #121 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("middle" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("back" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #121 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("middle")  #121 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("back")  #121 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list) or _coconut.isinstance(_coconut_match_temp_42, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_42) == 0):  #121 (line in Coconut source)
                    _coconut_match_set_name_middle = _coconut_match_temp_43  #121 (line in Coconut source)
                    _coconut_match_set_name_back = _coconut_match_temp_44  #121 (line in Coconut source)
                    if not _coconut_match_kwargs:  #121 (line in Coconut source)
                        _coconut_match_check_5 = True  #121 (line in Coconut source)
            if _coconut_match_check_5:  #121 (line in Coconut source)
                middle = _coconut_match_set_name_middle  #121 (line in Coconut source)
                back = _coconut_match_set_name_back  #121 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_42, _coconut.str_like_types)):  #121 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _deep_front:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #121 (line in Coconut source)

                _coconut_where_node_0, _coconut_where_rest_0 = _uncons(middle)  #122 (line in Coconut source)
                return _coconut_tail_call_of(_deep)(_coconut_where_node_0.items, _coconut_where_rest_0, back)  #121 (line in Coconut source)


        if not _coconut_match_check_5:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #123 (line in Coconut source)
            if TYPE_CHECKING:  #123 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #123 (line in Coconut source)
                _coconut_match_set_name_front = _coconut_sentinel  #123 (line in Coconut source)
                _coconut_match_set_name_middle = _coconut_sentinel  #123 (line in Coconut source)
                _coconut_match_set_name_back = _coconut_sentinel  #123 (line in Coconut source)
                front = _coconut_sentinel  #123 (line in Coconut source)
                middle = _coconut_sentinel  #123 (line in Coconut source)
                back = _coconut_sentinel  #123 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("front" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("middle" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("back" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("front")  #123 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("middle")  #123 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("back")  #123 (line in Coconut source)
                _coconut_match_set_name_front = _coconut_match_temp_45  #123 (line in Coconut source)
                _coconut_match_set_name_middle = _coconut_match_temp_46  #123 (line in Coconut source)
                _coconut_match_set_name_back = _coconut_match_temp_47  #123 (line in Coconut source)
                if not _coconut_match_kwargs:  #123 (line in Coconut source)
                    _coconut_match_check_5 = True  #123 (line in Coconut source)
            if _coconut_match_check_5:  #123 (line in Coconut source)
                front = _coconut_match_set_name_front  #123 (line in Coconut source)
                middle = _coconut_match_set_name_middle  #123 (line in Coconut source)
                back = _coconut_match_set_name_back  #123 (line in Coconut source)

                return _coconut_tail_call_of(_deep)(front, middle, back)  #123 (line in Coconut source)



        if _coconut_match_check_5 is False:  #117 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _deep_front:', _coconut_match_args, _coconut_match_kwargs)  #117 (line in Coconut source)




if TYPE_CHECKING:  #126 (line in Coconut source)
    @_coconut_tco  #126 (line in Coconut source)
    def _deep_back(front: _Digit, middle: _Tree, back: _Digit) -> _Tree:  #126 (line in Coconut source)
        """_deep, for a back that might have nothing in it."""  #126 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #126 (line in Coconut source)
else:  #126 (line in Coconut source)
    @_coconut_tco  #126 (line in Coconut source)
    @_coconut_match_params('0 front, middle, back', {"front": '_Digit', "middle": '_Tree', "back": '_Digit', "return": '_Tree'})  #127 (line in Coconut source)
    def _deep_back(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #126 (line in Coconut source)
        """_deep, for a back that might have nothing in it."""  #126 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #126 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #126 (line in Coconut source)

        if TYPE_CHECKING:  #126 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #126 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #126 (line in Coconut source)
        if not _coconut_match_check_6:  #129 (line in Coconut source)
            if TYPE_CHECKING:  #129 (line in Coconut source)
                _coconut_match_set_name_front = _coconut_sentinel  #129 (line in Coconut source)
                front = _coconut_sentinel  #129 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("front" not in _coconut_match_kwargs):  #129 (line in Coconut source)
                _coconut_match_set_name_front = _coconut_match_args[0]  #129 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1]  #129 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2]  #129 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_48, _Empty)) and ((_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list) or _coconut.isinstance(_coconut_match_temp_49, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_49) == 0):  #129 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is _Empty and _coconut.len(_coconut_match_temp_48) == 0 else _coconut_match_data_fields(_coconut_match_temp_48, _Empty, '_Empty', 0)  #129 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_6 = True  #129 (line in Coconut source)
            if _coconut_match_check_6:  #129 (line in Coconut source)
                front = _coconut_match_set_name_front  #129 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_49, _coconut.str_like_types)):  #129 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _deep_back:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #129 (line in Coconut source)

                return _coconut_tail_call_of(_build)(front)  #129 (line in Coconut source)

        if not _coconut_match_check_6:  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #130 (line in Coconut source)
                _coconut_match_set_name_front = _coconut_sentinel  #130 (line in Coconut source)
                _coconut_match_set_name_middle = _coconut_sentinel  #130 (line in Coconut source)
                front = _coconut_sentinel  #130 (line in Coconut source)
                middle = _coconut_sentinel  #130 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("front" not in _coconut_match_kwargs) and ("middle" not in _coconut_match_kwargs):  #130 (line in Coconut source)
                _coconut_match_set_name_front = _coconut_match_args[0]  #130 (line in Coconut source)
                _coconut_match_set_name_middle = _coconut_match_args[1]  #130 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2]  #130 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_51, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_51, _coconut.list) or _coconut.isinstance(_coconut_match_temp_51, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_51) == 0):  #130 (line in Coconut source)
                    if not _coconut_match_kwargs:  #130 (line in Coconut source)
                        _coconut_match_check_6 = True  #130 (line in Coconut source)
            if _coconut_match_check_6:  #130 (line in Coconut source)
                front = _coconut_match_set_name_front  #130 (line in Coconut source)
                middle = _coconut_match_set_name_middle  #130 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_51, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_51, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_51, _coconut.str_like_types)):  #130 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _deep_back:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #130 (line in Coconut source)

                _coconut_where_rest_1, _coconut_where_node_1 = _unsnoc(middle)  #131 (line in Coconut source)
                return _coconut_tail_call_of(_deep)(front, _coconut_where_rest_1, _coconut_where_node_1.items)  #130 (line in Coconut source)


        if not _coconut_match_check_6:  #132 (line in Coconut source)
            if TYPE_CHECKING:  #132 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #132 (line in Coconut source)
                _coconut_match_set_name_front = _coconut_sentinel  #132 (line in Coconut source)
                _coconut_match_set_name_middle = _coconut_sentinel  #132 (line in Coconut source)
                _coconut_match_set_name_back = _coconut_sentinel  #132 (line in Coconut source)
                front = _coconut_sentinel  #132 (line in Coconut source)
                middle = _coconut_sentinel  #132 (line in Coconut source)
                back = _coconut_sentinel  #132 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("front" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("middle" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("back" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("front")  #132 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("middle")  #132 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("back")  #132 (line in Coconut source)
                _coconut_match_set_name_front = _coconut_match_temp_52  #132 (line in Coconut source)
                _coconut_match_set_name_middle = _coconut_match_temp_53  #132 (line in Coconut source)
                _coconut_match_set_name_back = _coconut_match_temp_54  #132 (line in Coconut source)
                if not _coconut_match_kwargs:  #132 (line in Coconut source)
                    _coconut_match_check_6 = True  #132 (line in Coconut source)
            if _coconut_match_check_6:  #132 (line in Coconut source)
                front = _coconut_match_set_name_front  #132 (line in Coconut source)
                middle = _coconut_match_set_name_middle  #132 (line in Coconut source)
                back = _coconut_match_set_name_back  #132 (line in Coconut source)

                return _coconut_tail_call_of(_deep)(front, middle, back)  #132 (line in Coconut source)



        if _coconut_match_check_6 is False:  #126 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _deep_back:', _coconut_match_args, _coconut_match_kwargs)  #126 (line in Coconut source)




if TYPE_CHECKING:  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    def _uncons(tree: _Tree) -> (_coconut.typing.Tuple[T.Any, _Tree]):  #135 (line in Coconut source)
        """The first element of a tree that has one, and the rest."""  #135 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #135 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_4(tree: _Tree) -> None:  #135 (line in Coconut source)
        if _coconut.isinstance(tree, _Empty) or _coconut.isinstance(tree, _Single) or _coconut.isinstance(tree, _Deep):  #135 (line in Coconut source)
            pass  #135 (line in Coconut source)
        else:  #135 (line in Coconut source)
            _coconut.match_must_be_total(tree)  #135 (line in Coconut source)

else:  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    @_coconut_match_params('1 tree', {"tree": '_Tree', "return": '(_coconut.typing.Tuple[T.Any, _Tree])'})  #136 (line in Coconut source)
    def _uncons(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #135 (line in Coconut source)
        """The first element of a tree that has one, and the rest."""  #135 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #135 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #135 (line in Coconut source)

        if TYPE_CHECKING:  #135 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #135 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #135 (line in Coconut source)
        if not _coconut_match_check_7:  #138 (line in Coconut source)
            if _coconut_match_args_len == 1:  #138 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #138 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, _Empty):  #138 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_temp_55 if _coconut_type(_coconut_match_temp_55) is _Empty and _coconut.len(_coconut_match_temp_55) == 0 else _coconut_match_data_fields(_coconut_match_temp_55, _Empty, '_Empty', 0)  #138 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #138 (line in Coconut source)
                        if not _coconut_match_kwargs:  #138 (line in Coconut source)
                            _coconut_match_check_7 = True  #138 (line in Coconut source)
            if _coconut_match_check_7:  #138 (line in Coconut source)

                return _coconut_tail_call_of(error)("empty tree")  #138 (line in Coconut source)

        if not _coconut_match_check_7:  #139 (line in Coconut source)
            if TYPE_CHECKING:  #139 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #139 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #139 (line in Coconut source)
                x = _coconut_sentinel  #139 (line in Coconut source)
            if _coconut_match_args_len == 1:  #139 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0]  #139 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, _Single):  #139 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_temp_57 if _coconut_type(_coconut_match_temp_57) is _Single and _coconut.len(_coconut_match_temp_57) == 1 else _coconut_match_data_fields(_coconut_match_temp_57, _Single, '_Single', 1)  #139 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #139 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_58[0]  #139 (line in Coconut source)
                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                            _coconut_match_check_7 = True  #139 (line in Coconut source)
            if _coconut_match_check_7:  #139 (line in Coconut source)
                x = _coconut_match_set_name_x  #139 (line in Coconut source)

                return (x, _empty)  #139 (line in Coconut source)

        if not _coconut_match_check_7:  #140 (line in Coconut source)
            if TYPE_CHECKING:  #140 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #140 (line in Coconut source)
                _coconut_match_set_name_front = _coconut_sentinel  #140 (line in Coconut source)
                _coconut_match_set_name_middle = _coconut_sentinel  #140 (line in Coconut source)
                _coconut_match_set_name_back = _coconut_sentinel  #140 (line in Coconut source)
                front = _coconut_sentinel  #140 (line in Coconut source)
                middle = _coconut_sentinel  #140 (line in Coconut source)
                back = _coconut_sentinel  #140 (line in Coconut source)
            if _coconut_match_args_len == 1:  #140 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0]  #140 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, _Deep):  #140 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_temp_59 if _coconut_type(_coconut_match_temp_59) is _Deep and _coconut.len(_coconut_match_temp_59) == 4 else _coconut_match_data_fields(_coconut_match_temp_59, _Deep, '_Deep', 4)  #140 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #140 (line in Coconut source)
                        _coconut_match_set_name_front = _coconut_match_temp_60[1]  #140 (line in Coconut source)
                        _coconut_match_set_name_middle = _coconut_match_temp_60[2]  #140 (line in Coconut source)
                        _coconut_match_set_name_back = _coconut_match_temp_60[3]  #140 (line in Coconut source)
                        if not _coconut_match_kwargs:  #140 (line in Coconut source)
                            _coconut_match_check_7 = True  #140 (line in Coconut source)
            if _coconut_match_check_7:  #140 (line in Coconut source)
                front = _coconut_match_set_name_front  #140 (line in Coconut source)
                middle = _coconut_match_set_name_middle  #140 (line in Coconut source)
                back = _coconut_match_set_name_back  #140 (line in Coconut source)

                return (front[0], _deep_front(front[1:], middle, back))  #140 (line in Coconut source)



        if _coconut_match_check_7 is False:  #135 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _uncons:', _coconut_match_args, _coconut_match_kwargs)  #135 (line in Coconut source)




if TYPE_CHECKING:  #143 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    def _unsnoc(tree: _Tree) -> (_coconut.typing.Tuple[_Tree, T.Any]):  #143 (line in Coconut source)
        """The last element of a tree that has one, after the rest."""  #143 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #143 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_5(tree: _Tree) -> None:  #143 (line in Coconut source)
        if _coconut.isinstance(tree, _Empty) or _coconut.isinstance(tree, _Single) or _coconut.isinstance(tree, _Deep):  #143 (line in Coconut source)
            pass  #143 (line in Coconut source)
        else:  #143 (line in Coconut source)
            _coconut.match_must_be_total(tree)  #143 (line in Coconut source)

else:  #143 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    @_coconut_match_params('1 tree', {"tree": '_Tree', "return": '(_coconut.typing.Tuple[_Tree, T.Any])'})  #144 (line in Coconut source)
    def _unsnoc(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #143 (line in Coconut source)
        """The last element of a tree that has one, after the rest."""  #143 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #143 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #143 (line in Coconut source)

        if TYPE_CHECKING:  #143 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #143 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #143 (line in Coconut source)
        if not _coconut_match_check_8:  #146 (line in Coconut source)
            if _coconut_match_args_len == 1:  #146 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0]  #146 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_61, _Empty):  #146 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_temp_61 if _coconut_type(_coconut_match_temp_61) is _Empty and _coconut.len(_coconut_match_temp_61) == 0 else _coconut_match_data_fields(_coconut_match_temp_61, _Empty, '_Empty', 0)  #146 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #146 (line in Coconut source)
                        if not _coconut_match_kwargs:  #146 (line in Coconut source)
                            _coconut_match_check_8 = True  #146 (line in Coconut source)
            if _coconut_match_check_8:  #146 (line in Coconut source)

                return _coconut_tail_call_of(error)("empty tree")  #146 (line in Coconut source)

        if not _coconut_match_check_8:  #147 (line in Coconut source)
            if TYPE_CHECKING:  #147 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #147 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #147 (line in Coconut source)
                x = _coconut_sentinel  #147 (line in Coconut source)
            if _coconut_match_args_len == 1:  #147 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0]  #147 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_63, _Single):  #147 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_temp_63 if _coconut_type(_coconut_match_temp_63) is _Single and _coconut.len(_coconut_match_temp_63) == 1 else _coconut_match_data_fields(_coconut_match_temp_63, _Single, '_Single', 1)  #147 (line in Coconut source)
                    if _coconut_match_temp_64 is not None:  #147 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_64[0]  #147 (line in Coconut source)
                        if not _coconut_match_kwargs:  #147 (line in Coconut source)
                            _coconut_match_check_8 = True  #147 (line in Coconut source)
            if _coconut_match_check_8:  #147 (line in Coconut source)
                x = _coconut_match_set_name_x  #147 (line in Coconut source)

                return (_empty, x)  #147 (line in Coconut source)

        if not _coconut_match_check_8:  #148 (line in Coconut source)
            if TYPE_CHECKING:  #148 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #148 (line in Coconut source)
                _coconut_match_set_name_front = _coconut_sentinel  #148 (line in Coconut source)
                _coconut_match_set_name_middle = _coconut_sentinel  #148 (line in Coconut source)
                _coconut_match_set_name_back = _coconut_sentinel  #148 (line in Coconut source)
                front = _coconut_sentinel  #148 (line in Coconut source)
                middle = _coconut_sentinel  #148 (line in Coconut source)
                back = _coconut_sentinel  #148 (line in Coconut source)
            if _coconut_match_args_len == 1:  #148 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0]  #148 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_65, _Deep):  #148 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_temp_65 if _coconut_type(_coconut_match_temp_65) is _Deep and _coconut.len(_coconut_match_temp_65) == 4 else _coconut_match_data_fields(_coconut_match_temp_65, _Deep, '_Deep', 4)  #148 (line in Coconut source)
                    if _coconut_match_temp_66 is not None:  #148 (line in Coconut source)
                        _coconut_match_set_name_front = _coconut_match_temp_66[1]  #148 (line in Coconut source)
                        _coconut_match_set_name_middle = _coconut_match_temp_66[2]  #148 (line in Coconut source)
                        _coconut_match_set_name_back = _coconut_match_temp_66[3]  #148 (line in Coconut source)
                        if not _coconut_match_kwargs:  #148 (line in Coconut source)
                            _coconut_match_check_8 = True  #148 (line in Coconut source)
            if _coconut_match_check_8:  #148 (line in Coconut source)
                front = _coconut_match_set_name_front  #148 (line in Coconut source)
                middle = _coconut_match_set_name_middle  #148 (line in Coconut source)
                back = _coconut_match_set_name_back  #148 (line in Coconut source)

                return (_deep_back(front, middle, back[:-1]), back[-1])  #148 (line in Coconut source)



        if _coconut_match_check_8 is False:  #143 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unsnoc:', _coconut_match_args, _coconut_match_kwargs)  #143 (line in Coconut source)




if TYPE_CHECKING:  #151 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    def _join(left: _Tree, between: _Digit, right: _Tree) -> _Tree:  #151 (line in Coconut source)
        """Two trees, with some elements in between."""  #151 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #151 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_6(left: _Tree, between: _Digit, right: _Tree) -> None:  #151 (line in Coconut source)
        if _coconut.isinstance(left, _Empty) or _coconut.isinstance(left, _Single):  #151 (line in Coconut source)
            pass  #151 (line in Coconut source)
        elif _coconut.isinstance(left, _Deep):  #151 (line in Coconut source)
            _coconut.match_unhandled(left)  #151 (line in Coconut source)
            if _coconut.isinstance(right, _Empty) or _coconut.isinstance(right, _Single) or _coconut.isinstance(right, _Deep):  #151 (line in Coconut source)
                pass  #151 (line in Coconut source)
            else:  #151 (line in Coconut source)
                _coconut.match_must_be_total(right)  #151 (line in Coconut source)
        else:  #151 (line in Coconut source)
            _coconut.match_unhandled(left)  #151 (line in Coconut source)
            if _coconut.isinstance(right, _Empty) or _coconut.isinstance(right, _Single):  #151 (line in Coconut source)
                pass  #151 (line in Coconut source)
            else:  #151 (line in Coconut source)
                _coconut.match_must_be_total(right)  #151 (line in Coconut source)

else:  #151 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    @_coconut_match_params('0 left, between, right', {"left": '_Tree', "between": '_Digit', "right": '_Tree', "return": '_Tree'})  #152 (line in Coconut source)
    def _join(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #151 (line in Coconut source)
        """Two trees, with some elements in between."""  #151 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #151 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #151 (line in Coconut source)

        if TYPE_CHECKING:  #151 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #151 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #151 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #151 (line in Coconut source)
        if not _coconut_match_check_9:  #154 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                _coconut_match_set_name_between = _coconut_sentinel  #154 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #154 (line in Coconut source)
                between = _coconut_sentinel  #154 (line in Coconut source)
                right = _coconut_sentinel  #154 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("between" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("right" in _coconut_match_kwargs)):  #154 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0]  #154 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("between")  #154 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("right")  #154 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_67, _Empty):  #154 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_temp_67 if _coconut_type(_coconut_match_temp_67) is _Empty and _coconut.len(_coconut_match_temp_67) == 0 else _coconut_match_data_fields(_coconut_match_temp_67, _Empty, '_Empty', 0)  #154 (line in Coconut source)
                    _coconut_match_set_name_between = _coconut_match_temp_68  #154 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_69  #154 (line in Coconut source)
                    if _coconut_match_temp_70 is not None:  #154 (line in Coconut source)
                        if not _coconut_match_kwargs:  #154 (line in Coconut source)
                            _coconut_match_check_9 = True  #154 (line in Coconut source)
            if _coconut_match_check_9:  #154 (line in Coconut source)
                between = _coconut_match_set_name_between  #154 (line in Coconut source)
                right = _coconut_match_set_name_right  #154 (line in Coconut source)

                return reduce(flip(_cons), reversed(between), right)  #154 (line in Coconut source)

        if not _coconut_match_check_9:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #155 (line in Coconut source)
            if TYPE_CHECKING:  #155 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #155 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #155 (line in Coconut source)
                _coconut_match_set_name_between = _coconut_sentinel  #155 (line in Coconut source)
                left = _coconut_sentinel  #155 (line in Coconut source)
                between = _coconut_sentinel  #155 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("left" not in _coconut_match_kwargs) and ("between" not in _coconut_match_kwargs):  #155 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_args[0]  #155 (line in Coconut source)
                _coconut_match_set_name_between = _coconut_match_args[1]  #155 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[2]  #155 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_71, _Empty):  #155 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_temp_71 if _coconut_type(_coconut_match_temp_71) is _Empty and _coconut.len(_coconut_match_temp_71) == 0 else _coconut_match_data_fields(_coconut_match_temp_71, _Empty, '_Empty', 0)  #155 (line in Coconut source)
                    if _coconut_match_temp_72 is not None:  #155 (line in Coconut source)
                        if not _coconut_match_kwargs:  #155 (line in Coconut source)
                            _coconut_match_check_9 = True  #155 (line in Coconut source)
            if _coconut_match_check_9:  #155 (line in Coconut source)
                left = _coconut_match_set_name_left  #155 (line in Coconut source)
                between = _coconut_match_set_name_between  #155 (line in Coconut source)

                return reduce(_snoc, between, left)  #155 (line in Coconut source)

        if not _coconut_match_check_9:  #156 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #156 (line in Coconut source)
            if TYPE_CHECKING:  #156 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #156 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #156 (line in Coconut source)
                _coconut_match_set_name_between = _coconut_sentinel  #156 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #156 (line in Coconut source)
                x = _coconut_sentinel  #156 (line in Coconut source)
                between = _coconut_sentinel  #156 (line in Coconut source)
                right = _coconut_sentinel  #156 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("between" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("right" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0]  #156 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("between")  #156 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("right")  #156 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_73, _Single):  #156 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_temp_73 if _coconut_type(_coconut_match_temp_73) is _Single and _coconut.len(_coconut_match_temp_73) == 1 else _coconut_match_data_fields(_coconut_match_temp_73, _Single, '_Single', 1)  #156 (line in Coconut source)
                    _coconut_match_set_name_between = _coconut_match_temp_74  #156 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_75  #156 (line in Coconut source)
                    if _coconut_match_temp_76 is not None:  #156 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_76[0]  #156 (line in Coconut source)
                        if not _coconut_match_kwargs:  #156 (line in Coconut source)
                            _coconut_match_check_9 = True  #156 (line in Coconut source)
            if _coconut_match_check_9:  #156 (line in Coconut source)
                x = _coconut_match_set_name_x  #156 (line in Coconut source)
                between = _coconut_match_set_name_between  #156 (line in Coconut source)
                right = _coconut_match_set_name_right  #156 (line in Coconut source)

                return _coconut_tail_call_of(_cons)(x, _join(_empty, between, right))  #156 (line in Coconut source)

        if not _coconut_match_check_9:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #157 (line in Coconut source)
            if TYPE_CHECKING:  #157 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #157 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #157 (line in Coconut source)
                _coconut_match_set_name_between = _coconut_sentinel  #157 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #157 (line in Coconut source)
                left = _coconut_sentinel  #157 (line in Coconut source)
                between = _coconut_sentinel  #157 (line in Coconut source)
                x = _coconut_sentinel  #157 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("left" not in _coconut_match_kwargs) and ("between" not in _coconut_match_kwargs):  #157 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_args[0]  #157 (line in Coconut source)
                _coconut_match_set_name_between = _coconut_match_args[1]  #157 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[2]  #157 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_77, _Single):  #157 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_temp_77 if _coconut_type(_coconut_match_temp_77) is _Single and _coconut.len(_coconut_match_temp_77) == 1 else _coconut_match_data_fields(_coconut_match_temp_77, _Single, '_Single', 1)  #157 (line in Coconut source)
                    if _coconut_match_temp_78 is not None:  #157 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_78[0]  #157 (line in Coconut source)
                        if not _coconut_match_kwargs:  #157 (line in Coconut source)
                            _coconut_match_check_9 = True  #157 (line in Coconut source)
            if _coconut_match_check_9:  #157 (line in Coconut source)
                left = _coconut_match_set_name_left  #157 (line in Coconut source)
                between = _coconut_match_set_name_between  #157 (line in Coconut source)
                x = _coconut_match_set_name_x  #157 (line in Coconut source)

                return _coconut_tail_call_of(_snoc)(_join(left, between, _empty), x)  #157 (line in Coconut source)

        if not _coconut_match_check_9:  #158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #158 (line in Coconut source)
            if TYPE_CHECKING:  #158 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #158 (line in Coconut source)
                _coconut_match_set_name_total1 = _coconut_sentinel  #158 (line in Coconut source)
                _coconut_match_set_name_front = _coconut_sentinel  #158 (line in Coconut source)
                _coconut_match_set_name_middle1 = _coconut_sentinel  #158 (line in Coconut source)
                _coconut_match_set_name_back1 = _coconut_sentinel  #158 (line in Coconut source)
                _coconut_match_set_name_between = _coconut_sentinel  #158 (line in Coconut source)
                _coconut_match_set_name_total2 = _coconut_sentinel  #158 (line in Coconut source)
                _coconut_match_set_name_front2 = _coconut_sentinel  #158 (line in Coconut source)
                _coconut_match_set_name_middle2 = _coconut_sentinel  #158 (line in Coconut source)
                _coconut_match_set_name_back = _coconut_sentinel  #158 (line in Coconut source)
                total1 = _coconut_sentinel  #158 (line in Coconut source)
                front = _coconut_sentinel  #158 (line in Coconut source)
                middle1 = _coconut_sentinel  #158 (line in Coconut source)
                back1 = _coconut_sentinel  #158 (line in Coconut source)
                between = _coconut_sentinel  #158 (line in Coconut source)
                total2 = _coconut_sentinel  #158 (line in Coconut source)
                front2 = _coconut_sentinel  #158 (line in Coconut source)
                middle2 = _coconut_sentinel  #158 (line in Coconut source)
                back = _coconut_sentinel  #158 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("between" not in _coconut_match_kwargs):  #158 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0]  #158 (line in Coconut source)
                _coconut_match_set_name_between = _coconut_match_args[1]  #158 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[2]  #158 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_79, _Deep)) and (_coconut.isinstance(_coconut_match_temp_80, _Deep)):  #158 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_temp_79 if _coconut_type(_coconut_match_temp_79) is _Deep and _coconut.len(_coconut_match_temp_79) == 4 else _coconut_match_data_fields(_coconut_match_temp_79, _Deep, '_Deep', 4)  #158 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_temp_80 if _coconut_type(_coconut_match_temp_80) is _Deep and _coconut.len(_coconut_match_temp_80) == 4 else _coconut_match_data_fields(_coconut_match_temp_80, _Deep, '_Deep', 4)  #158 (line in Coconut source)
                    if (_coconut_match_temp_81 is not None) and (_coconut_match_temp_82 is not None):  #158 (line in Coconut source)
                        _coconut_match_set_name_total1 = _coconut_match_temp_81[0]  #158 (line in Coconut source)
                        _coconut_match_set_name_front = _coconut_match_temp_81[1]  #158 (line in Coconut source)
                        _coconut_match_set_name_middle1 = _coconut_match_temp_81[2]  #158 (line in Coconut source)
                        _coconut_match_set_name_back1 = _coconut_match_temp_81[3]  #158 (line in Coconut source)
                        _coconut_match_set_name_total2 = _coconut_match_temp_82[0]  #158 (line in Coconut source)
                        _coconut_match_set_name_front2 = _coconut_match_temp_82[1]  #158 (line in Coconut source)
                        _coconut_match_set_name_middle2 = _coconut_match_temp_82[2]  #158 (line in Coconut source)
                        _coconut_match_set_name_back = _coconut_match_temp_82[3]  #158 (line in Coconut source)
                        if not _coconut_match_kwargs:  #158 (line in Coconut source)
                            _coconut_match_check_9 = True  #158 (line in Coconut source)
            if _coconut_match_check_9:  #158 (line in Coconut source)
                total1 = _coconut_match_set_name_total1  #158 (line in Coconut source)
                front = _coconut_match_set_name_front  #158 (line in Coconut source)
                middle1 = _coconut_match_set_name_middle1  #158 (line in Coconut source)
                back1 = _coconut_match_set_name_back1  #158 (line in Coconut source)
                between = _coconut_match_set_name_between  #158 (line in Coconut source)
                total2 = _coconut_match_set_name_total2  #158 (line in Coconut source)
                front2 = _coconut_match_set_name_front2  #158 (line in Coconut source)
                middle2 = _coconut_match_set_name_middle2  #158 (line in Coconut source)
                back = _coconut_match_set_name_back  #158 (line in Coconut source)

                return _Deep(  #158 (line in Coconut source)
                    (mappend)((mappend)(total1, _total(between)), total2) if between else (mappend)(total1, total2),  #159 (line in Coconut source)
                    front,  #160 (line in Coconut source)
                    _join(middle1, _nodes(back1 + between + front2), middle2),  #161 (line in Coconut source)
                    back)  #162 (line in Coconut source)



        if _coconut_match_check_9 is False:  #151 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _join:', _coconut_match_args, _coconut_match_kwargs)  #151 (line in Coconut source)




if TYPE_CHECKING:  #166 (line in Coconut source)
    def _nodes(xs: _Digit) -> _Digit:  #166 (line in Coconut source)
        """Two or more elements, as nodes."""  #166 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #166 (line in Coconut source)
else:  #166 (line in Coconut source)
    @_coconut_match_params('0 xs', {"xs": '_Digit', "return": '_Digit'})  #166 (line in Coconut source)
    def _nodes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #166 (line in Coconut source)
        """Two or more elements, as nodes."""  #166 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #166 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #166 (line in Coconut source)

        if TYPE_CHECKING:  #166 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #166 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #166 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #166 (line in Coconut source)
        if not _coconut_match_check_10:  #169 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #169 (line in Coconut source)
            if TYPE_CHECKING:  #169 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #169 (line in Coconut source)
                xs = _coconut_sentinel  #169 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #169 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #169 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_83  #169 (line in Coconut source)
                if not _coconut_match_kwargs:  #169 (line in Coconut source)
                    _coconut_match_check_10 = True  #169 (line in Coconut source)
            if _coconut_match_check_10:  #169 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #169 (line in Coconut source)
                if len(xs) <= 3:  #169 (line in Coconut source)

                    return (_node(*xs),)  #169 (line in Coconut source)
                else:  #169 (line in Coconut source)
                    _coconut_match_check_10 = False  #169 (line in Coconut source)

        if not _coconut_match_check_10:  #170 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #170 (line in Coconut source)
            if TYPE_CHECKING:  #170 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #170 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #170 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #170 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #170 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #170 (line in Coconut source)
                a = _coconut_sentinel  #170 (line in Coconut source)
                b = _coconut_sentinel  #170 (line in Coconut source)
                c = _coconut_sentinel  #170 (line in Coconut source)
                d = _coconut_sentinel  #170 (line in Coconut source)
            if _coconut_match_args_len == 1:  #170 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[0]  #170 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_84, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_84, _coconut.list) or _coconut.isinstance(_coconut_match_temp_84, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_84) == 4):  #170 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_84[0]  #170 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_84[1]  #170 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_84[2]  #170 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_84[3]  #170 (line in Coconut source)
                    if not _coconut_match_kwargs:  #170 (line in Coconut source)
                        _coconut_match_check_10 = True  #170 (line in Coconut source)
            if _coconut_match_check_10:  #170 (line in Coconut source)
                a = _coconut_match_set_name_a  #170 (line in Coconut source)
                b = _coconut_match_set_name_b  #170 (line in Coconut source)
                c = _coconut_match_set_name_c  #170 (line in Coconut source)
                d = _coconut_match_set_name_d  #170 (line in Coconut source)
                if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_84, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_84, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_84, _coconut.str_like_types)):  #170 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _nodes:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #170 (line in Coconut source)

                return (_node(a, b), _node(c, d))  #170 (line in Coconut source)

        if not _coconut_match_check_10:  #171 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #171 (line in Coconut source)
            if TYPE_CHECKING:  #171 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #171 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #171 (line in Coconut source)
                xs = _coconut_sentinel  #171 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #171 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_85  #171 (line in Coconut source)
                if not _coconut_match_kwargs:  #171 (line in Coconut source)
                    _coconut_match_check_10 = True  #171 (line in Coconut source)
            if _coconut_match_check_10:  #171 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #171 (line in Coconut source)

                return (_node(*xs[:3]), *_nodes(xs[3:]))  #171 (line in Coconut source)



        if _coconut_match_check_10 is False:  #166 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _nodes:', _coconut_match_args, _coconut_match_kwargs)  #166 (line in Coconut source)




if TYPE_CHECKING:  #174 (line in Coconut source)
    def _map_tree(func: _coconut.typing.Callable[[T.Any], T.Any], tree: _Tree) -> _Tree:  #174 (line in Coconut source)
        """Changes the elements without measuring the new ones."""  #174 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #174 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_7(func: _coconut.typing.Callable[[T.Any], T.Any], tree: _Tree) -> None:  #174 (line in Coconut source)
        if _coconut.isinstance(tree, _Empty) or _coconut.isinstance(tree, _Single) or _coconut.isinstance(tree, _Deep):  #174 (line in Coconut source)
            pass  #174 (line in Coconut source)
        else:  #174 (line in Coconut source)
            _coconut.match_must_be_total(tree)  #174 (line in Coconut source)

else:  #174 (line in Coconut source)
    @_coconut_match_params('2 func, tree', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "tree": '_Tree', "return": '_Tree'})  #174 (line in Coconut source)
    def _map_tree(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #174 (line in Coconut source)
        """Changes the elements without measuring the new ones."""  #174 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #174 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #174 (line in Coconut source)

        if TYPE_CHECKING:  #174 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #174 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #174 (line in Coconut source)
        if not _coconut_match_check_11:  #177 (line in Coconut source)
            if _coconut_match_args_len == 2:  #177 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[1]  #177 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_86, _Empty):  #177 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_temp_86 if _coconut_type(_coconut_match_temp_86) is _Empty and _coconut.len(_coconut_match_temp_86) == 0 else _coconut_match_data_fields(_coconut_match_temp_86, _Empty, '_Empty', 0)  #177 (line in Coconut source)
                    if _coconut_match_temp_87 is not None:  #177 (line in Coconut source)
                        if not _coconut_match_kwargs:  #177 (line in Coconut source)
                            _coconut_match_check_11 = True  #177 (line in Coconut source)
            if _coconut_match_check_11:  #177 (line in Coconut source)

                return _empty  #177 (line in Coconut source)

        if not _coconut_match_check_11:  #178 (line in Coconut source)
            if TYPE_CHECKING:  #178 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #178 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #178 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #178 (line in Coconut source)
                func = _coconut_sentinel  #178 (line in Coconut source)
                x = _coconut_sentinel  #178 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #178 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #178 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[1]  #178 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_88, _Single):  #178 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_temp_88 if _coconut_type(_coconut_match_temp_88) is _Single and _coconut.len(_coconut_match_temp_88) == 1 else _coconut_match_data_fields(_coconut_match_temp_88, _Single, '_Single', 1)  #178 (line in Coconut source)
                    if _coconut_match_temp_89 is not None:  #178 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_89[0]  #178 (line in Coconut source)
                        if not _coconut_match_kwargs:  #178 (line in Coconut source)
                            _coconut_match_check_11 = True  #178 (line in Coconut source)
            if _coconut_match_check_11:  #178 (line in Coconut source)
                func = _coconut_match_set_name_func  #178 (line in Coconut source)
                x = _coconut_match_set_name_x  #178 (line in Coconut source)

                return _Single(func(x))  #178 (line in Coconut source)

        if not _coconut_match_check_11:  #179 (line in Coconut source)
            if TYPE_CHECKING:  #179 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #179 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #179 (line in Coconut source)
                _coconut_match_set_name_total = _coconut_sentinel  #179 (line in Coconut source)
                _coconut_match_set_name_front = _coconut_sentinel  #179 (line in Coconut source)
                _coconut_match_set_name_middle = _coconut_sentinel  #179 (line in Coconut source)
                _coconut_match_set_name_back = _coconut_sentinel  #179 (line in Coconut source)
                func = _coconut_sentinel  #179 (line in Coconut source)
                total = _coconut_sentinel  #179 (line in Coconut source)
                front = _coconut_sentinel  #179 (line in Coconut source)
                middle = _coconut_sentinel  #179 (line in Coconut source)
                back = _coconut_sentinel  #179 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #179 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #179 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[1]  #179 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_90, _Deep):  #179 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_temp_90 if _coconut_type(_coconut_match_temp_90) is _Deep and _coconut.len(_coconut_match_temp_90) == 4 else _coconut_match_data_fields(_coconut_match_temp_90, _Deep, '_Deep', 4)  #179 (line in Coconut source)
                    if _coconut_match_temp_91 is not None:  #179 (line in Coconut source)
                        _coconut_match_set_name_total = _coconut_match_temp_91[0]  #179 (line in Coconut source)
                        _coconut_match_set_name_front = _coconut_match_temp_91[1]  #179 (line in Coconut source)
                        _coconut_match_set_name_middle = _coconut_match_temp_91[2]  #179 (line in Coconut source)
                        _coconut_match_set_name_back = _coconut_match_temp_91[3]  #179 (line in Coconut source)
                        if not _coconut_match_kwargs:  #179 (line in Coconut source)
                            _coconut_match_check_11 = True  #179 (line in Coconut source)
            if _coconut_match_check_11:  #179 (line in Coconut source)
                func = _coconut_match_set_name_func  #179 (line in Coconut source)
                total = _coconut_match_set_name_total  #179 (line in Coconut source)
                front = _coconut_match_set_name_front  #179 (line in Coconut source)
                middle = _coconut_match_set_name_middle  #179 (line in Coconut source)
                back = _coconut_match_set_name_back  #179 (line in Coconut source)

                _coconut_where_new_front_0 = tuple(map(func, front))  #182 (line in Coconut source)
                _coconut_where_new_middle_0 = _map_tree(lambda node: _Node(node.total, tuple(map(func, node.items))), middle)  #183 (line in Coconut source)


# Searching. found(before, after) is whether what's being looked for is in what
#  comes before some point, given the measures of what's on each side of it, of
#  which after is a function, since most searches have no use for it.

                return _Deep(total, _coconut_where_new_front_0, _coconut_where_new_middle_0, tuple(map(func, back)))  #181 (line in Coconut source)


        if _coconut_match_check_11 is False:  #174 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _map_tree:', _coconut_match_args, _coconut_match_kwargs)  #174 (line in Coconut source)




if TYPE_CHECKING:  # (in order, for unsafeTraverse)  #180 (line in Coconut source)
    _Found = _coconut.TypeAliasType("_Found", '_coconut.typing.Callable[[T.Any, _coconut.typing.Callable[[], T.Any]], bool]')  # type: _coconut.typing.TypeAlias  # (in order, for unsafeTraverse)  #180 (line in Coconut source)
else:  # (in order, for unsafeTraverse)  #180 (line in Coconut source)
    _Found = _coconut_type_alias('_Found', '_coconut.typing.Callable[[T.Any, _coconut.typing.Callable[[], T.Any]], bool]', _coconut.globals())  # (in order, for unsafeTraverse)  #180 (line in Coconut source)



def _search_digit(found: _Found, before: T.Any, xs: _Digit, after: _coconut.typing.Callable[[], T.Any]) -> (_coconut.typing.Tuple[_Digit, T.Any, _Digit]):  #193 (line in Coconut source)
    _coconut_where_totals_0 = tuple(scan(mappend, map(measure, xs), before))[1:]  #195 (line in Coconut source)
    _coconut_where_rest_2 = lambda j: (mappend)(_total(xs[j + 1:]), after())  #196 (line in Coconut source)
    _coconut_where_i_0 = next((j for j in range(len(xs) - 1) if found(_coconut_where_totals_0[j], lambda: _coconut_where_rest_2(j))), len(xs) - 1)  #197 (line in Coconut source)


    return xs[:_coconut_where_i_0], xs[_coconut_where_i_0], xs[_coconut_where_i_0 + 1:]  #194 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_search_digit)  #193 (line in Coconut source)


if TYPE_CHECKING:  #200 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    def _search_tree(found: _Found, before: T.Any, tree: _Tree, after: _coconut.typing.Callable[[], T.Any]) -> (_coconut.typing.Tuple[_Tree, T.Any, _Tree]):  #200 (line in Coconut source)
        """What comes before what's being looked for, that element, and what comes after it."""  #200 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #200 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_8(found: _Found, before: T.Any, tree: _Tree, after: _coconut.typing.Callable[[], T.Any]) -> None:  #200 (line in Coconut source)
        if _coconut.isinstance(tree, _Empty) or _coconut.isinstance(tree, _Single) or _coconut.isinstance(tree, _Deep):  #200 (line in Coconut source)
            pass  #200 (line in Coconut source)
        else:  #200 (line in Coconut source)
            _coconut.match_must_be_total(tree)  #200 (line in Coconut source)

else:  #200 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    @_coconut_match_params('3 found, before, tree, after', {"found": '_Found', "before": 'T.Any', "tree": '_Tree', "after": '_coconut.typing.Callable[[], T.Any]', "return": '(_coconut.typing.Tuple[_Tree, T.Any, _Tree])'})  #201 (line in Coconut source)
    def _search_tree(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #200 (line in Coconut source)
        """What comes before what's being looked for, that element, and what comes after it."""  #200 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #200 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #200 (line in Coconut source)

        if TYPE_CHECKING:  #200 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #200 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #200 (line in Coconut source)
        if not _coconut_match_check_12:  #203 (line in Coconut source)
            if _coconut_match_args_len == 4:  #203 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[2]  #203 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_92, _Empty):  #203 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_temp_92 if _coconut_type(_coconut_match_temp_92) is _Empty and _coconut.len(_coconut_match_temp_92) == 0 else _coconut_match_data_fields(_coconut_match_temp_92, _Empty, '_Empty', 0)  #203 (line in Coconut source)
                    if _coconut_match_temp_93 is not None:  #203 (line in Coconut source)
                        if not _coconut_match_kwargs:  #203 (line in Coconut source)
                            _coconut_match_check_12 = True  #203 (line in Coconut source)
            if _coconut_match_check_12:  #203 (line in Coconut source)

                return _coconut_tail_call_of(error)("empty tree")  #203 (line in Coconut source)

        if not _coconut_match_check_12:  #204 (line in Coconut source)
            if TYPE_CHECKING:  #204 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #204 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #204 (line in Coconut source)
                x = _coconut_sentinel  #204 (line in Coconut source)
            if _coconut_match_args_len == 4:  #204 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[2]  #204 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_94, _Single):  #204 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_match_temp_94 if _coconut_type(_coconut_match_temp_94) is _Single and _coconut.len(_coconut_match_temp_94) == 1 else _coconut_match_data_fields(_coconut_match_temp_94, _Single, '_Single', 1)  #204 (line in Coconut source)
                    if _coconut_match_temp_95 is not None:  #204 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_95[0]  #204 (line in Coconut source)
                        if not _coconut_match_kwargs:  #204 (line in Coconut source)
                            _coconut_match_check_12 = True  #204 (line in Coconut source)
            if _coconut_match_check_12:  #204 (line in Coconut source)
                x = _coconut_match_set_name_x  #204 (line in Coconut source)

                return (_empty, x, _empty)  #204 (line in Coconut source)

        if not _coconut_match_check_12:  #205 (line in Coconut source)
            if TYPE_CHECKING:  #205 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #205 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_sentinel  #205 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_sentinel  #205 (line in Coconut source)
                _coconut_match_set_name_front = _coconut_sentinel  #205 (line in Coconut source)
                _coconut_match_set_name_middle = _coconut_sentinel  #205 (line in Coconut source)
                _coconut_match_set_name_back = _coconut_sentinel  #205 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_sentinel  #205 (line in Coconut source)
                found = _coconut_sentinel  #205 (line in Coconut source)
                before = _coconut_sentinel  #205 (line in Coconut source)
                front = _coconut_sentinel  #205 (line in Coconut source)
                middle = _coconut_sentinel  #205 (line in Coconut source)
                back = _coconut_sentinel  #205 (line in Coconut source)
                after = _coconut_sentinel  #205 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("found" not in _coconut_match_kwargs) and ("before" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("after" in _coconut_match_kwargs)):  #205 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_args[0]  #205 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_args[1]  #205 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[2]  #205 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("after")  #205 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_96, _Deep):  #205 (line in Coconut source)
                    _coconut_match_temp_98 = _coconut_match_temp_96 if _coconut_type(_coconut_match_temp_96) is _Deep and _coconut.len(_coconut_match_temp_96) == 4 else _coconut_match_data_fields(_coconut_match_temp_96, _Deep, '_Deep', 4)  #205 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_97  #205 (line in Coconut source)
                    if _coconut_match_temp_98 is not None:  #205 (line in Coconut source)
                        _coconut_match_set_name_front = _coconut_match_temp_98[1]  #205 (line in Coconut source)
                        _coconut_match_set_name_middle = _coconut_match_temp_98[2]  #205 (line in Coconut source)
                        _coconut_match_set_name_back = _coconut_match_temp_98[3]  #205 (line in Coconut source)
                        if not _coconut_match_kwargs:  #205 (line in Coconut source)
                            _coconut_match_check_12 = True  #205 (line in Coconut source)
            if _coconut_match_check_12:  #205 (line in Coconut source)
                found = _coconut_match_set_name_found  #205 (line in Coconut source)
                before = _coconut_match_set_name_before  #205 (line in Coconut source)
                front = _coconut_match_set_name_front  #205 (line in Coconut source)
                middle = _coconut_match_set_name_middle  #205 (line in Coconut source)
                back = _coconut_match_set_name_back  #205 (line in Coconut source)
                after = _coconut_match_set_name_after  #205 (line in Coconut source)

                after_middle = lambda: (mappend)(_total(back), after())  #206 (line in Coconut source)
                before_middle = (mappend)(before, _total(front))  #207 (line in Coconut source)
                if found(before_middle, lambda: (mappend)(_measure_tree(middle), after_middle())):  #208 (line in Coconut source)
                    l1, x1, r1 = _search_digit(found, before, front, lambda: (mappend)(_measure_tree(middle), after_middle()))  #209 (line in Coconut source)
                    return (_build(l1), x1, _deep_front(r1, middle, back))  #210 (line in Coconut source)
                before_back = (mappend)(before_middle, _measure_tree(middle))  #211 (line in Coconut source)
                if (isinstance)(middle, _Empty) or not found(before_back, after_middle):  #212 (line in Coconut source)
                    l2, x2, r2 = _search_digit(found, before_back, back, after)  #213 (line in Coconut source)
                    return (_deep_back(front, middle, l2), x2, _build(r2))  #214 (line in Coconut source)
                lefts, node, rights = _search_tree(found, before_middle, middle, after_middle)  #215 (line in Coconut source)
                l3, x3, r3 = _search_digit(  #216 (line in Coconut source)
                    found,  #217 (line in Coconut source)
                    (mappend)(before_middle, _measure_tree(lefts)),  #218 (line in Coconut source)
                    node.items,  #219 (line in Coconut source)
                    lambda: (mappend)(_measure_tree(rights), after_middle()))  #220 (line in Coconut source)
                return (_deep_back(front, lefts, l3), x3, _deep_front(r3, rights, back))  #222 (line in Coconut source)


# Trees:



        if _coconut_match_check_12 is False:  #200 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _search_tree:', _coconut_match_args, _coconut_match_kwargs)  #200 (line in Coconut source)




_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #229 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #229 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #265 (line in Coconut source)
if TYPE_CHECKING:  #229 (line in Coconut source)
    class _coconut_data_fields_FingerTree(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #229 (line in Coconut source)
        __match_args__ = ('tree',)  #229 (line in Coconut source)
        def __new__(cls, tree: 'T.Any') -> 'FingerTree[_coconut.typing.Any, _coconut.typing.Any]':  #229 (line in Coconut source)
            raise _coconut.NotImplementedError()  #229 (line in Coconut source)
        @_coconut.property  #229 (line in Coconut source)
        def tree(self) -> 'T.Any':  #229 (line in Coconut source)
            raise _coconut.NotImplementedError()  #229 (line in Coconut source)
else:  #229 (line in Coconut source)
    class _coconut_data_fields_FingerTree(_coconut.typing.NamedTuple("FingerTree", [("tree", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #229 (line in Coconut source)
        __slots__ = ()  #229 (line in Coconut source)
@derive_data_methods  #228 (line in Coconut source)
class FingerTree(_coconut_data_fields_FingerTree[_coconut_typevar_V_0, _coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #229 (line in Coconut source)
    """
    data FingerTree v a
    -- elements of type a, whose measures are of type v
    """  #233 (line in Coconut source)

    __slots__ = ()  #229 (line in Coconut source)
    _coconut_is_data = True  #229 (line in Coconut source)
    __match_args__ = ('tree',)  #229 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #229 (line in Coconut source)
    if not TYPE_CHECKING:  #229 (line in Coconut source)
        tree: T.Any  #229 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #229 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #229 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #229 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #229 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tree,) = _coconut.data_field_getters(1)  #229 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #229 (line in Coconut source)

    @_coconut_tco  #235 (line in Coconut source)
    def __measure__(self) -> _coconut_typevar_V_0:  #235 (line in Coconut source)
        return _coconut_tail_call_of(_measure_tree)(self.tree)  #235 (line in Coconut source)


    def __iter__(self) -> T.Iterator[_coconut_typevar_A_0]:  #237 (line in Coconut source)
        return iter(_items(self.tree))  #237 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #239 (line in Coconut source)
        return list(_items(self.tree))  #239 (line in Coconut source)


    def __len__(self) -> int:  #241 (line in Coconut source)
        return len(self.__toList__())  #241 (line in Coconut source)


    def __bool__(self) -> bool:  #243 (line in Coconut source)
        return not (isinstance)(self.tree, _Empty)  #243 (line in Coconut source)


    def __getitem__(self, i: T.Any) -> T.Any:  #245 (line in Coconut source)
        return self.__toList__()[i]  #245 (line in Coconut source)


    def __contains__(self, x: T.Any) -> bool:  #247 (line in Coconut source)
        return x in self.__toList__()  #247 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #249 (line in Coconut source)
        return (isinstance)(other, FingerTree) and self.__toList__() == other.__toList__()  #250 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #252 (line in Coconut source)
        return self.__toList__() < other.__toList__()  #252 (line in Coconut source)


    def __hash__(self) -> int:  #254 (line in Coconut source)
        return hash(tuple(self))  #254 (line in Coconut source)


    def __repr__(self) -> str:  #256 (line in Coconut source)
        return f"fromList({self.__toList__()!r})"  #256 (line in Coconut source)


    @_coconut_tco  #258 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #258 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(  #258 (line in Coconut source)
            d > 10, _coconut_base_compose(showsPrec(11, self.__toList__()), (showString("fromList "), 0, False)))  #259 (line in Coconut source)


    @staticmethod  #262 (line in Coconut source)
    def __mempty__() -> FingerTree[T.Any, T.Any]:  #263 (line in Coconut source)
        return empty  #263 (line in Coconut source)


    @_coconut_tco  #265 (line in Coconut source)
    def __mappend__(self, other: FingerTree[_coconut_typevar_V_0, _coconut_typevar_B_0]) -> FingerTree[_coconut_typevar_V_0, _coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_0]]:  #265 (line in Coconut source)
        return _coconut_tail_call_of(append)(self, other)  #265 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tree',))  #265 (line in Coconut source)

_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #268 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #268 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_ViewL: 'ViewL[_coconut.typing.Any, _coconut.typing.Any]'  #268 (line in Coconut source)
class _coconut_union_ViewL(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_A_1]):  #268 (line in Coconut source)
    """
    data ViewL s a = EmptyL | a :< s a
    -- the view of a sequence from its left end
    """  #272 (line in Coconut source)
    __slots__ = ()  #268 (line in Coconut source)
    if TYPE_CHECKING:  #268 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_ViewL[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #268 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ViewL[_coconut.typing.Any, _coconut.typing.Any]]]'  #268 (line in Coconut source)
    else:  #268 (line in Coconut source)
        _coconut_union_variants = ('EmptyL', 'ConsL')  #268 (line in Coconut source)

    if TYPE_CHECKING:  #276 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[EmptyL[_coconut_typevar_S_0, _coconut_typevar_A_1], ConsL[_coconut_typevar_S_0, _coconut_typevar_A_1]], func: _coconut.typing.Callable[[_coconut_typevar_A_1], T.Any]) -> ViewL[T.Any, T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #276 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #276 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_9(self: _coconut.typing.Union[EmptyL[_coconut_typevar_S_0, _coconut_typevar_A_1], ConsL[_coconut_typevar_S_0, _coconut_typevar_A_1]], func: _coconut.typing.Callable[[_coconut_typevar_A_1], T.Any]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #276 (line in Coconut source)
            if _coconut.isinstance(self, EmptyL) or _coconut.isinstance(self, ConsL):  #276 (line in Coconut source)
                pass  #276 (line in Coconut source)
            else:  #276 (line in Coconut source)
                _coconut.match_must_be_total(self)  #276 (line in Coconut source)

    else:  #276 (line in Coconut source)
        @_coconut_match_params('0 self, func', {"func": '_coconut.typing.Callable[[_coconut_typevar_A_1], T.Any]', "return": 'ViewL[T.Any, T.Any]'}, classdict=_coconut.locals())  #276 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #276 (line in Coconut source)

            _coconut_match_check_13 = False  # type: _coconut.bool  #276 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #276 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #276 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #276 (line in Coconut source)
            if TYPE_CHECKING:  #276 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #276 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #276 (line in Coconut source)
            if not _coconut_match_check_13:  #278 (line in Coconut source)
                if TYPE_CHECKING:  #278 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_sentinel  #278 (line in Coconut source)
                    self = _coconut_sentinel  #278 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #278 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #278 (line in Coconut source)
                    _coconut_match_temp_99 = _coconut_match_args[0]  #278 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_99, EmptyL):  #278 (line in Coconut source)
                        _coconut_match_temp_100 = _coconut_match_temp_99 if _coconut_type(_coconut_match_temp_99) is EmptyL and _coconut.len(_coconut_match_temp_99) == 0 else _coconut_match_data_fields(_coconut_match_temp_99, EmptyL, 'EmptyL', 0)  #278 (line in Coconut source)
                        if _coconut_match_temp_100 is not None:  #278 (line in Coconut source)
                            if not _coconut_match_kwargs:  #278 (line in Coconut source)
                                _coconut_match_check_13 = True  #278 (line in Coconut source)
                if _coconut_match_check_13:  #278 (line in Coconut source)
                    self = _coconut_match_set_name_self  #278 (line in Coconut source)

                    return self  #278 (line in Coconut source)

            if not _coconut_match_check_13:  #279 (line in Coconut source)
                if TYPE_CHECKING:  #279 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #279 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #279 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_sentinel  #279 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #279 (line in Coconut source)
                    x = _coconut_sentinel  #279 (line in Coconut source)
                    xs = _coconut_sentinel  #279 (line in Coconut source)
                    func = _coconut_sentinel  #279 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #279 (line in Coconut source)
                    _coconut_match_temp_101 = _coconut_match_args[0]  #279 (line in Coconut source)
                    _coconut_match_temp_102 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #279 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_101, ConsL):  #279 (line in Coconut source)
                        _coconut_match_temp_103 = _coconut_match_temp_101 if _coconut_type(_coconut_match_temp_101) is ConsL and _coconut.len(_coconut_match_temp_101) == 2 else _coconut_match_data_fields(_coconut_match_temp_101, ConsL, 'ConsL', 2)  #279 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_102  #279 (line in Coconut source)
                        if _coconut_match_temp_103 is not None:  #279 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_103[0]  #279 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_103[1]  #279 (line in Coconut source)
                            if not _coconut_match_kwargs:  #279 (line in Coconut source)
                                _coconut_match_check_13 = True  #279 (line in Coconut source)
                if _coconut_match_check_13:  #279 (line in Coconut source)
                    x = _coconut_match_set_name_x  #279 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #279 (line in Coconut source)
                    func = _coconut_match_set_name_func  #279 (line in Coconut source)

                    return ConsL(func(x), fmap(func, xs))  #279 (line in Coconut source)



            if _coconut_match_check_13 is False:  #276 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__:', _coconut_match_args, _coconut_match_kwargs)  #276 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #268 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ViewL'))(_coconut_union_ViewL)  #268 (line in Coconut source)
class EmptyL(_coconut_union_ViewL[_coconut_typevar_S_0, _coconut_typevar_A_1], _coconut.collections.namedtuple("EmptyL", ()), _coconut.union_variant):  #273 (line in Coconut source)
    __slots__ = ()  #273 (line in Coconut source)
    _coconut_is_data = True  #273 (line in Coconut source)
    __match_args__ = ()  #273 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #273 (line in Coconut source)
    def __eq__(self, other):  #273 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #273 (line in Coconut source)
    def __hash__(self):  #273 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #273 (line in Coconut source)
    if not TYPE_CHECKING:  #273 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #273 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #273 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #273 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #273 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #273 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #273 (line in Coconut source)

if TYPE_CHECKING:  #274 (line in Coconut source)
    class _coconut_data_fields_ConsL(_coconut.typing.Tuple['_coconut_typevar_A_1', '_coconut_typevar_S_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_A_1]):  #274 (line in Coconut source)
        __match_args__ = ('head', 'tail')  #274 (line in Coconut source)
        def __new__(cls, head: '_coconut_typevar_A_1', tail: '_coconut_typevar_S_0'):  #274 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #274 (line in Coconut source)
        @_coconut.property  #274 (line in Coconut source)
        def head(self) -> '_coconut_typevar_A_1':  #274 (line in Coconut source)
            raise _coconut.NotImplementedError()  #274 (line in Coconut source)
        @_coconut.property  #274 (line in Coconut source)
        def tail(self) -> '_coconut_typevar_S_0':  #274 (line in Coconut source)
            raise _coconut.NotImplementedError()  #274 (line in Coconut source)
else:  #274 (line in Coconut source)
    class _coconut_data_fields_ConsL(_coconut.typing.NamedTuple("ConsL", [("head", '_coconut_typevar_A_1'), ("tail", '_coconut_typevar_S_0')]), _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_A_1]):  #274 (line in Coconut source)
        __slots__ = ()  #274 (line in Coconut source)
class ConsL(_coconut_union_ViewL[_coconut_typevar_S_0, _coconut_typevar_A_1], _coconut_data_fields_ConsL[_coconut_typevar_S_0, _coconut_typevar_A_1], _coconut.union_variant):  #274 (line in Coconut source)
    __slots__ = ()  #274 (line in Coconut source)
    _coconut_is_data = True  #274 (line in Coconut source)
    __match_args__ = ('head', 'tail')  #274 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #274 (line in Coconut source)
    def __eq__(self, other):  #274 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #274 (line in Coconut source)
    def __hash__(self):  #274 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #274 (line in Coconut source)
    if not TYPE_CHECKING:  #274 (line in Coconut source)
        head: _coconut_typevar_A_1  #274 (line in Coconut source)
        tail: _coconut_typevar_S_0  #274 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #274 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #274 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #274 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #274 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #274 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (head, tail,) = _coconut.data_field_getters(2)  #274 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #274 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('head', 'tail'))  #274 (line in Coconut source)
if TYPE_CHECKING:  #268 (line in Coconut source)
    ViewL = _coconut.typing.Union[EmptyL[_coconut_typevar_S_0, _coconut_typevar_A_1], ConsL[_coconut_typevar_S_0, _coconut_typevar_A_1]]  #268 (line in Coconut source)
else:  #268 (line in Coconut source)
    _coconut_union_ViewL.__union_variants__ = (EmptyL, ConsL)  #268 (line in Coconut source)
    _coconut_union_ViewL.__union__ = _coconut_union_ViewL  #268 (line in Coconut source)
    ViewL = _coconut_union_ViewL  #268 (line in Coconut source)

_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #282 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #282 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_ViewR: 'ViewR[_coconut.typing.Any, _coconut.typing.Any]'  #282 (line in Coconut source)
class _coconut_union_ViewR(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_S_1, _coconut_typevar_A_2]):  #282 (line in Coconut source)
    """
    data ViewR s a = EmptyR | s a :> a
    -- the view of a sequence from its right end
    """  #286 (line in Coconut source)
    __slots__ = ()  #282 (line in Coconut source)
    if TYPE_CHECKING:  #282 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_ViewR[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #282 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ViewR[_coconut.typing.Any, _coconut.typing.Any]]]'  #282 (line in Coconut source)
    else:  #282 (line in Coconut source)
        _coconut_union_variants = ('EmptyR', 'SnocR')  #282 (line in Coconut source)

    if TYPE_CHECKING:  #290 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[EmptyR[_coconut_typevar_S_1, _coconut_typevar_A_2], SnocR[_coconut_typevar_S_1, _coconut_typevar_A_2]], func: _coconut.typing.Callable[[_coconut_typevar_A_2], T.Any]) -> ViewR[T.Any, T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #290 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #290 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_10(self: _coconut.typing.Union[EmptyR[_coconut_typevar_S_1, _coconut_typevar_A_2], SnocR[_coconut_typevar_S_1, _coconut_typevar_A_2]], func: _coconut.typing.Callable[[_coconut_typevar_A_2], T.Any]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #290 (line in Coconut source)
            if _coconut.isinstance(self, EmptyR) or _coconut.isinstance(self, SnocR):  #290 (line in Coconut source)
                pass  #290 (line in Coconut source)
            else:  #290 (line in Coconut source)
                _coconut.match_must_be_total(self)  #290 (line in Coconut source)

    else:  #290 (line in Coconut source)
        @_coconut_match_params('0 self, func', {"func": '_coconut.typing.Callable[[_coconut_typevar_A_2], T.Any]', "return": 'ViewR[T.Any, T.Any]'}, classdict=_coconut.locals())  #290 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #290 (line in Coconut source)

            _coconut_match_check_14 = False  # type: _coconut.bool  #290 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #290 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #290 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #290 (line in Coconut source)
            if TYPE_CHECKING:  #290 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #290 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #290 (line in Coconut source)
            if not _coconut_match_check_14:  #292 (line in Coconut source)
                if TYPE_CHECKING:  #292 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_sentinel  #292 (line in Coconut source)
                    self = _coconut_sentinel  #292 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #292 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #292 (line in Coconut source)
                    _coconut_match_temp_104 = _coconut_match_args[0]  #292 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_104, EmptyR):  #292 (line in Coconut source)
                        _coconut_match_temp_105 = _coconut_match_temp_104 if _coconut_type(_coconut_match_temp_104) is EmptyR and _coconut.len(_coconut_match_temp_104) == 0 else _coconut_match_data_fields(_coconut_match_temp_104, EmptyR, 'EmptyR', 0)  #292 (line in Coconut source)
                        if _coconut_match_temp_105 is not None:  #292 (line in Coconut source)
                            if not _coconut_match_kwargs:  #292 (line in Coconut source)
                                _coconut_match_check_14 = True  #292 (line in Coconut source)
                if _coconut_match_check_14:  #292 (line in Coconut source)
                    self = _coconut_match_set_name_self  #292 (line in Coconut source)

                    return self  #292 (line in Coconut source)

            if not _coconut_match_check_14:  #293 (line in Coconut source)
                if TYPE_CHECKING:  #293 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #293 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_sentinel  #293 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #293 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #293 (line in Coconut source)
                    xs = _coconut_sentinel  #293 (line in Coconut source)
                    x = _coconut_sentinel  #293 (line in Coconut source)
                    func = _coconut_sentinel  #293 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #293 (line in Coconut source)
                    _coconut_match_temp_106 = _coconut_match_args[0]  #293 (line in Coconut source)
                    _coconut_match_temp_107 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #293 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_106, SnocR):  #293 (line in Coconut source)
                        _coconut_match_temp_108 = _coconut_match_temp_106 if _coconut_type(_coconut_match_temp_106) is SnocR and _coconut.len(_coconut_match_temp_106) == 2 else _coconut_match_data_fields(_coconut_match_temp_106, SnocR, 'SnocR', 2)  #293 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_107  #293 (line in Coconut source)
                        if _coconut_match_temp_108 is not None:  #293 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_108[0]  #293 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_108[1]  #293 (line in Coconut source)
                            if not _coconut_match_kwargs:  #293 (line in Coconut source)
                                _coconut_match_check_14 = True  #293 (line in Coconut source)
                if _coconut_match_check_14:  #293 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #293 (line in Coconut source)
                    x = _coconut_match_set_name_x  #293 (line in Coconut source)
                    func = _coconut_match_set_name_func  #293 (line in Coconut source)

                    return SnocR(fmap(func, xs), func(x))  #293 (line in Coconut source)


#: empty :: Measured v a => FingerTree v a

            if _coconut_match_check_14 is False:  #290 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__:', _coconut_match_args, _coconut_match_kwargs)  #290 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #282 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ViewR'))(_coconut_union_ViewR)  #282 (line in Coconut source)
class EmptyR(_coconut_union_ViewR[_coconut_typevar_S_1, _coconut_typevar_A_2], _coconut.collections.namedtuple("EmptyR", ()), _coconut.union_variant):  #287 (line in Coconut source)
    __slots__ = ()  #287 (line in Coconut source)
    _coconut_is_data = True  #287 (line in Coconut source)
    __match_args__ = ()  #287 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #287 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #287 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #287 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #287 (line in Coconut source)
    def __eq__(self, other):  #287 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #287 (line in Coconut source)
    def __hash__(self):  #287 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #287 (line in Coconut source)
    if not TYPE_CHECKING:  #287 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #287 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #287 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #287 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #287 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #287 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #287 (line in Coconut source)

if TYPE_CHECKING:  #288 (line in Coconut source)
    class _coconut_data_fields_SnocR(_coconut.typing.Tuple['_coconut_typevar_S_1', '_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_1, _coconut_typevar_A_2]):  #288 (line in Coconut source)
        __match_args__ = ('init', 'last')  #288 (line in Coconut source)
        def __new__(cls, init: '_coconut_typevar_S_1', last: '_coconut_typevar_A_2'):  #288 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #288 (line in Coconut source)
        @_coconut.property  #288 (line in Coconut source)
        def init(self) -> '_coconut_typevar_S_1':  #288 (line in Coconut source)
            raise _coconut.NotImplementedError()  #288 (line in Coconut source)
        @_coconut.property  #288 (line in Coconut source)
        def last(self) -> '_coconut_typevar_A_2':  #288 (line in Coconut source)
            raise _coconut.NotImplementedError()  #288 (line in Coconut source)
else:  #288 (line in Coconut source)
    class _coconut_data_fields_SnocR(_coconut.typing.NamedTuple("SnocR", [("init", '_coconut_typevar_S_1'), ("last", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_S_1, _coconut_typevar_A_2]):  #288 (line in Coconut source)
        __slots__ = ()  #288 (line in Coconut source)
class SnocR(_coconut_union_ViewR[_coconut_typevar_S_1, _coconut_typevar_A_2], _coconut_data_fields_SnocR[_coconut_typevar_S_1, _coconut_typevar_A_2], _coconut.union_variant):  #288 (line in Coconut source)
    __slots__ = ()  #288 (line in Coconut source)
    _coconut_is_data = True  #288 (line in Coconut source)
    __match_args__ = ('init', 'last')  #288 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #288 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #288 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #288 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #288 (line in Coconut source)
    def __eq__(self, other):  #288 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #288 (line in Coconut source)
    def __hash__(self):  #288 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #288 (line in Coconut source)
    if not TYPE_CHECKING:  #288 (line in Coconut source)
        init: _coconut_typevar_S_1  #288 (line in Coconut source)
        last: _coconut_typevar_A_2  #288 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #288 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #288 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #288 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #288 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #288 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (init, last,) = _coconut.data_field_getters(2)  #288 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #288 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('init', 'last'))  #288 (line in Coconut source)
if TYPE_CHECKING:  #282 (line in Coconut source)
    ViewR = _coconut.typing.Union[EmptyR[_coconut_typevar_S_1, _coconut_typevar_A_2], SnocR[_coconut_typevar_S_1, _coconut_typevar_A_2]]  #282 (line in Coconut source)
else:  #282 (line in Coconut source)
    _coconut_union_ViewR.__union_variants__ = (EmptyR, SnocR)  #282 (line in Coconut source)
    _coconut_union_ViewR.__union__ = _coconut_union_ViewR  #282 (line in Coconut source)
    ViewR = _coconut_union_ViewR  #282 (line in Coconut source)

empty: FingerTree[T.Any, T.Any] = FingerTree(_empty)  #297 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #297 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #300 (line in Coconut source)

@_coconut_tco  #300 (line in Coconut source)
def singleton(x: _coconut_typevar_A_3) -> FingerTree[T.Any, _coconut_typevar_A_3]:  #300 (line in Coconut source)
    """
    singleton :: Measured v a => a -> FingerTree v a
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of(FingerTree)(_Single(x))  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #300 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #307 (line in Coconut source)

@_coconut_tco  #307 (line in Coconut source)
def fromList(xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> FingerTree[T.Any, _coconut_typevar_A_4]:  #307 (line in Coconut source)
    """
    fromList :: Measured v a => [a] -> FingerTree v a
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(FingerTree)(_build(tuple(xs)))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #307 (line in Coconut source)


_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #314 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #314 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #314 (line in Coconut source)

@_coconut_tco  #314 (line in Coconut source)
def cons(x: _coconut_typevar_B_1, t: FingerTree[_coconut_typevar_V_1, _coconut_typevar_A_5]) -> FingerTree[_coconut_typevar_V_1, _coconut.typing.Union[_coconut_typevar_A_5, _coconut_typevar_B_1]]:  #314 (line in Coconut source)
    """
    (<|) :: Measured v a => a -> FingerTree v a -> FingerTree v a
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of(FingerTree)(_cons(x, t.tree))  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #314 (line in Coconut source)


_coconut_typevar_V_2 = _coconut.typing.TypeVar("_coconut_typevar_V_2", infer_variance=True)  #321 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #321 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #321 (line in Coconut source)

@_coconut_tco  #321 (line in Coconut source)
def snoc(t: FingerTree[_coconut_typevar_V_2, _coconut_typevar_A_6], x: _coconut_typevar_B_2) -> FingerTree[_coconut_typevar_V_2, _coconut.typing.Union[_coconut_typevar_A_6, _coconut_typevar_B_2]]:  #321 (line in Coconut source)
    """
    (|>) :: Measured v a => FingerTree v a -> a -> FingerTree v a
    """  #324 (line in Coconut source)
    return _coconut_tail_call_of(FingerTree)(_snoc(t.tree, x))  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snoc)  #321 (line in Coconut source)


_coconut_typevar_V_3 = _coconut.typing.TypeVar("_coconut_typevar_V_3", infer_variance=True)  #328 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #328 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #328 (line in Coconut source)

@_coconut_tco  #328 (line in Coconut source)
def append(s: FingerTree[_coconut_typevar_V_3, _coconut_typevar_A_7], t: FingerTree[_coconut_typevar_V_3, _coconut_typevar_B_3]) -> FingerTree[_coconut_typevar_V_3, _coconut.typing.Union[_coconut_typevar_A_7, _coconut_typevar_B_3]]:  #328 (line in Coconut source)
    """
    (><) :: Measured v a => FingerTree v a -> FingerTree v a -> FingerTree v a
    """  #331 (line in Coconut source)
    return _coconut_tail_call_of(FingerTree)(_join(s.tree, (), t.tree))  #332 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(append)  #328 (line in Coconut source)


_coconut_op_U3e_U3c = append  #337 (line in Coconut source)


def null(t: FingerTree[T.Any, T.Any]) -> bool:  #340 (line in Coconut source)
    """
    null :: FingerTree v a -> Bool
    """  #343 (line in Coconut source)
    return (isinstance)(t.tree, _Empty)  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #340 (line in Coconut source)


if TYPE_CHECKING:  #347 (line in Coconut source)
    _coconut_typevar_V_4 = _coconut.typing.TypeVar("_coconut_typevar_V_4", infer_variance=True)  #347 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #347 (line in Coconut source)
    def viewl(t: FingerTree[_coconut_typevar_V_4, _coconut_typevar_A_8]) -> ViewL[FingerTree[_coconut_typevar_V_4, _coconut_typevar_A_8], _coconut_typevar_A_8]:  #347 (line in Coconut source)
        """
    viewl :: Measured v a => FingerTree v a -> ViewL (FingerTree v) a
    """  #347 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #347 (line in Coconut source)
else:  #347 (line in Coconut source)
    @_coconut_match_params('0 t')  #347 (line in Coconut source)
    def viewl(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #347 (line in Coconut source)
        """
    viewl :: Measured v a => FingerTree v a -> ViewL (FingerTree v) a
    """  #347 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #347 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #347 (line in Coconut source)

        if TYPE_CHECKING:  #347 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #347 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #347 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #347 (line in Coconut source)
        if not _coconut_match_check_15:  #352 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #352 (line in Coconut source)
            if TYPE_CHECKING:  #352 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #352 (line in Coconut source)
                t = _coconut_sentinel  #352 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #352 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #352 (line in Coconut source)
                if (null)(_coconut_match_temp_109):  #352 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_109  #352 (line in Coconut source)
                    if not _coconut_match_kwargs:  #352 (line in Coconut source)
                        _coconut_match_check_15 = True  #352 (line in Coconut source)
            if _coconut_match_check_15:  #352 (line in Coconut source)
                t = _coconut_match_set_name_t  #352 (line in Coconut source)

                return EmptyL()  #352 (line in Coconut source)

        if not _coconut_match_check_15:  #353 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #353 (line in Coconut source)
            if TYPE_CHECKING:  #353 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #353 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #353 (line in Coconut source)
                t = _coconut_sentinel  #353 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #353 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #353 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_110  #353 (line in Coconut source)
                if not _coconut_match_kwargs:  #353 (line in Coconut source)
                    _coconut_match_check_15 = True  #353 (line in Coconut source)
            if _coconut_match_check_15:  #353 (line in Coconut source)
                t = _coconut_match_set_name_t  #353 (line in Coconut source)

                _coconut_where_x_0, _coconut_where_rest_3 = _uncons(t.tree)  #354 (line in Coconut source)


                return ConsL(_coconut_where_x_0, FingerTree(_coconut_where_rest_3))  #353 (line in Coconut source)


        if _coconut_match_check_15 is False:  #347 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def viewl[V, A]:', _coconut_match_args, _coconut_match_kwargs)  #347 (line in Coconut source)




if TYPE_CHECKING:  #357 (line in Coconut source)
    _coconut_typevar_V_5 = _coconut.typing.TypeVar("_coconut_typevar_V_5", infer_variance=True)  #357 (line in Coconut source)
    _coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #357 (line in Coconut source)
    def viewr(t: FingerTree[_coconut_typevar_V_5, _coconut_typevar_A_9]) -> ViewR[FingerTree[_coconut_typevar_V_5, _coconut_typevar_A_9], _coconut_typevar_A_9]:  #357 (line in Coconut source)
        """
    viewr :: Measured v a => FingerTree v a -> ViewR (FingerTree v) a
    """  #357 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #357 (line in Coconut source)
else:  #357 (line in Coconut source)
    @_coconut_match_params('0 t')  #357 (line in Coconut source)
    def viewr(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #357 (line in Coconut source)
        """
    viewr :: Measured v a => FingerTree v a -> ViewR (FingerTree v) a
    """  #357 (line in Coconut source)

        _coconut_match_check_16 = False  # type: _coconut.bool  #357 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #357 (line in Coconut source)

        if TYPE_CHECKING:  #357 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #357 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #357 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #357 (line in Coconut source)
        if not _coconut_match_check_16:  #362 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #362 (line in Coconut source)
            if TYPE_CHECKING:  #362 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #362 (line in Coconut source)
                t = _coconut_sentinel  #362 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #362 (line in Coconut source)
                _coconut_match_temp_111 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #362 (line in Coconut source)
                if (null)(_coconut_match_temp_111):  #362 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_111  #362 (line in Coconut source)
                    if not _coconut_match_kwargs:  #362 (line in Coconut source)
                        _coconut_match_check_16 = True  #362 (line in Coconut source)
            if _coconut_match_check_16:  #362 (line in Coconut source)
                t = _coconut_match_set_name_t  #362 (line in Coconut source)

                return EmptyR()  #362 (line in Coconut source)

        if not _coconut_match_check_16:  #363 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #363 (line in Coconut source)
            if TYPE_CHECKING:  #363 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #363 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #363 (line in Coconut source)
                t = _coconut_sentinel  #363 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #363 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #363 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_112  #363 (line in Coconut source)
                if not _coconut_match_kwargs:  #363 (line in Coconut source)
                    _coconut_match_check_16 = True  #363 (line in Coconut source)
            if _coconut_match_check_16:  #363 (line in Coconut source)
                t = _coconut_match_set_name_t  #363 (line in Coconut source)

                _coconut_where_rest_4, _coconut_where_x_1 = _unsnoc(t.tree)  #364 (line in Coconut source)


# Searching and splitting:


                return SnocR(FingerTree(_coconut_where_rest_4), _coconut_where_x_1)  #363 (line in Coconut source)


        if _coconut_match_check_16 is False:  #357 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def viewr[V, A]:', _coconut_match_args, _coconut_match_kwargs)  #357 (line in Coconut source)




_coconut_typevar_V_6 = _coconut.typing.TypeVar("_coconut_typevar_V_6", infer_variance=True)  #370 (line in Coconut source)
_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #370 (line in Coconut source)
class _coconut_union_SearchResult(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_V_6, _coconut_typevar_A_10]):  #370 (line in Coconut source)
    """
    data SearchResult v a = Position (FingerTree v a) a (FingerTree v a) | OnLeft | OnRight | Nowhere
    -- the element where a predicate becomes true, with what's on each side of
    --  it; or that the predicate is already true at the start, is false even
    --  at the end, or that neither makes any sense (it goes from true to
    --  false)
    """  #377 (line in Coconut source)
    __slots__ = ()  #370 (line in Coconut source)
    if TYPE_CHECKING:  #370 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_SearchResult[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #370 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SearchResult[_coconut.typing.Any, _coconut.typing.Any]]]'  #370 (line in Coconut source)
    else:  #370 (line in Coconut source)
        _coconut_union_variants = ('Position', 'OnLeft', 'OnRight', 'Nowhere')  #370 (line in Coconut source)
_coconut.class_named(_coconut_py_str('SearchResult'))(_coconut_union_SearchResult)  #370 (line in Coconut source)
if TYPE_CHECKING:  #378 (line in Coconut source)
    class _coconut_data_fields_Position(_coconut.typing.Tuple['FingerTree[_coconut_typevar_V_6, _coconut_typevar_A_10]', '_coconut_typevar_A_10', 'FingerTree[_coconut_typevar_V_6, _coconut_typevar_A_10]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_6, _coconut_typevar_A_10]):  #378 (line in Coconut source)
        __match_args__ = ('left', 'x', 'right')  #378 (line in Coconut source)
        def __new__(cls, left: 'FingerTree[_coconut_typevar_V_6, _coconut_typevar_A_10]', x: '_coconut_typevar_A_10', right: 'FingerTree[_coconut_typevar_V_6, _coconut_typevar_A_10]'):  #378 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #378 (line in Coconut source)
        @_coconut.property  #378 (line in Coconut source)
        def left(self) -> 'FingerTree[_coconut_typevar_V_6, _coconut_typevar_A_10]':  #378 (line in Coconut source)
            raise _coconut.NotImplementedError()  #378 (line in Coconut source)
        @_coconut.property  #378 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_10':  #378 (line in Coconut source)
            raise _coconut.NotImplementedError()  #378 (line in Coconut source)
        @_coconut.property  #378 (line in Coconut source)
        def right(self) -> 'FingerTree[_coconut_typevar_V_6, _coconut_typevar_A_10]':  #378 (line in Coconut source)
            raise _coconut.NotImplementedError()  #378 (line in Coconut source)
else:  #378 (line in Coconut source)
    class _coconut_data_fields_Position(_coconut.typing.NamedTuple("Position", [("left", 'FingerTree[_coconut_typevar_V_6, _coconut_typevar_A_10]'), ("x", '_coconut_typevar_A_10'), ("right", 'FingerTree[_coconut_typevar_V_6, _coconut_typevar_A_10]')]), _coconut.typing.Generic[_coconut_typevar_V_6, _coconut_typevar_A_10]):  #378 (line in Coconut source)
        __slots__ = ()  #378 (line in Coconut source)
class Position(_coconut_union_SearchResult[_coconut_typevar_V_6, _coconut_typevar_A_10], _coconut_data_fields_Position[_coconut_typevar_V_6, _coconut_typevar_A_10], _coconut.union_variant):  #378 (line in Coconut source)
    __slots__ = ()  #378 (line in Coconut source)
    _coconut_is_data = True  #378 (line in Coconut source)
    __match_args__ = ('left', 'x', 'right')  #378 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #378 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #378 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #378 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #378 (line in Coconut source)
    def __eq__(self, other):  #378 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #378 (line in Coconut source)
    def __hash__(self):  #378 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #378 (line in Coconut source)
    if not TYPE_CHECKING:  #378 (line in Coconut source)
        left: FingerTree[_coconut_typevar_V_6, _coconut_typevar_A_10]  #378 (line in Coconut source)
        x: _coconut_typevar_A_10  #378 (line in Coconut source)
        right: FingerTree[_coconut_typevar_V_6, _coconut_typevar_A_10]  #378 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #378 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #378 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #378 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #378 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #378 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, x, right,) = _coconut.data_field_getters(3)  #378 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #378 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'x', 'right'))  #378 (line in Coconut source)
class OnLeft(_coconut_union_SearchResult[_coconut_typevar_V_6, _coconut_typevar_A_10], _coconut.collections.namedtuple("OnLeft", ()), _coconut.union_variant):  #379 (line in Coconut source)
    __slots__ = ()  #379 (line in Coconut source)
    _coconut_is_data = True  #379 (line in Coconut source)
    __match_args__ = ()  #379 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #379 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #379 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #379 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #379 (line in Coconut source)
    def __eq__(self, other):  #379 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #379 (line in Coconut source)
    def __hash__(self):  #379 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #379 (line in Coconut source)
    if not TYPE_CHECKING:  #379 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #379 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #379 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #379 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #379 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #379 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #379 (line in Coconut source)

class OnRight(_coconut_union_SearchResult[_coconut_typevar_V_6, _coconut_typevar_A_10], _coconut.collections.namedtuple("OnRight", ()), _coconut.union_variant):  #380 (line in Coconut source)
    __slots__ = ()  #380 (line in Coconut source)
    _coconut_is_data = True  #380 (line in Coconut source)
    __match_args__ = ()  #380 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #380 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #380 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #380 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #380 (line in Coconut source)
    def __eq__(self, other):  #380 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #380 (line in Coconut source)
    def __hash__(self):  #380 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #380 (line in Coconut source)
    if not TYPE_CHECKING:  #380 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #380 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #380 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #380 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #380 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #380 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #380 (line in Coconut source)

class Nowhere(_coconut_union_SearchResult[_coconut_typevar_V_6, _coconut_typevar_A_10], _coconut.collections.namedtuple("Nowhere", ()), _coconut.union_variant):  #381 (line in Coconut source)
    __slots__ = ()  #381 (line in Coconut source)
    _coconut_is_data = True  #381 (line in Coconut source)
    __match_args__ = ()  #381 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #381 (line in Coconut source)
    def __eq__(self, other):  #381 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #381 (line in Coconut source)
    def __hash__(self):  #381 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #381 (line in Coconut source)
    if not TYPE_CHECKING:  #381 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #381 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #381 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #381 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #381 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #381 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #381 (line in Coconut source)



if TYPE_CHECKING:  #370 (line in Coconut source)
    SearchResult = _coconut.typing.Union[Position[_coconut_typevar_V_6, _coconut_typevar_A_10], OnLeft[_coconut_typevar_V_6, _coconut_typevar_A_10], OnRight[_coconut_typevar_V_6, _coconut_typevar_A_10], Nowhere[_coconut_typevar_V_6, _coconut_typevar_A_10]]  #370 (line in Coconut source)
else:  #370 (line in Coconut source)
    _coconut_union_SearchResult.__union_variants__ = (Position, OnLeft, OnRight, Nowhere)  #370 (line in Coconut source)
    _coconut_union_SearchResult.__union__ = _coconut_union_SearchResult  #370 (line in Coconut source)
    SearchResult = _coconut_union_SearchResult  #370 (line in Coconut source)

@_coconut_tco  #384 (line in Coconut source)
def _nothing_measured(t: FingerTree[T.Any, T.Any]) -> T.Any:  #384 (line in Coconut source)
    """mempty, of the type of t's measure."""  #385 (line in Coconut source)
    if t:  #386 (line in Coconut source)
        return _coconut_tail_call_of((asTypeOf))(mempty, measure(t))  #386 (line in Coconut source)
    return mempty  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nothing_measured)  #384 (line in Coconut source)


_coconut_typevar_V_7 = _coconut.typing.TypeVar("_coconut_typevar_V_7", infer_variance=True)  #389 (line in Coconut source)
_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #389 (line in Coconut source)

def search(p: _coconut.typing.Callable[[_coconut_typevar_V_7, _coconut_typevar_V_7], bool], t: FingerTree[_coconut_typevar_V_7, _coconut_typevar_A_11]) -> SearchResult[_coconut_typevar_V_7, _coconut_typevar_A_11]:  #389 (line in Coconut source)
    """
    search :: Measured v a => (v -> v -> Bool) -> FingerTree v a -> SearchResult v a
    -- p(before, after) gets the measures of the elements on each side of a
    --  point, and should go from false to true somewhere
    """  #394 (line in Coconut source)
    none, total = _nothing_measured(t), measure(t)  #395 (line in Coconut source)
    _coconut_case_match_to_0 = (p(none, total), p(total, none))  #396 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #397 (line in Coconut source)
    if TYPE_CHECKING:  #397 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #397 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] is True) and (_coconut_case_match_to_0[1] is True):  #397 (line in Coconut source)
        _coconut_case_match_check_0 = True  #397 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #397 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (True, True):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #397 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #397 (line in Coconut source)
        return OnLeft()  #398 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #399 (line in Coconut source)
        if not TYPE_CHECKING:  #399 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence)) else -1  #399 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #399 (line in Coconut source)
            if TYPE_CHECKING:  #399 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #399 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] is False) and (_coconut_case_match_to_0[1] is False):  #399 (line in Coconut source)
                _coconut_case_match_check_0 = True  #399 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #399 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (False, False):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #399 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #399 (line in Coconut source)
            return OnRight()  #400 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #401 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #401 (line in Coconut source)
            if TYPE_CHECKING:  #401 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #401 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] is True) and (_coconut_case_match_to_0[1] is False):  #401 (line in Coconut source)
                _coconut_case_match_check_0 = True  #401 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #401 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (True, False):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #401 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #401 (line in Coconut source)
            return Nowhere()  #402 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #403 (line in Coconut source)
        left, x, right = _search_tree(lambda before, after: p(before, after()), none, t.tree, lambda: none)  #404 (line in Coconut source)
        return Position(FingerTree(left), x, FingerTree(right))  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(search)  #389 (line in Coconut source)


_coconut_typevar_V_8 = _coconut.typing.TypeVar("_coconut_typevar_V_8", infer_variance=True)  #408 (line in Coconut source)
_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #408 (line in Coconut source)

def split(p: _coconut.typing.Callable[[_coconut_typevar_V_8], bool], t: FingerTree[_coconut_typevar_V_8, _coconut_typevar_A_12]) -> (_coconut.typing.Tuple[FingerTree[_coconut_typevar_V_8, _coconut_typevar_A_12], FingerTree[_coconut_typevar_V_8, _coconut_typevar_A_12]]):  #408 (line in Coconut source)
    """
    split :: Measured v a => (v -> Bool) -> FingerTree v a -> (FingerTree v a, FingerTree v a)
    -- p gets the measure of everything up to some element, and should go
    --  from false to true, at the first element of the second part
    """  #413 (line in Coconut source)
    if null(t) or not p(measure(t)):  #414 (line in Coconut source)
        return (t, empty)  #415 (line in Coconut source)
    left, x, right = _search_tree(lambda before, _: p(before), mempty, t.tree, lambda: mempty)  #416 (line in Coconut source)
    return (FingerTree(left), FingerTree(_cons(x, right)))  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #408 (line in Coconut source)


_coconut_typevar_V_9 = _coconut.typing.TypeVar("_coconut_typevar_V_9", infer_variance=True)  #420 (line in Coconut source)
_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #420 (line in Coconut source)

def takeUntil(p: _coconut.typing.Callable[[_coconut_typevar_V_9], bool], t: FingerTree[_coconut_typevar_V_9, _coconut_typevar_A_13]) -> FingerTree[_coconut_typevar_V_9, _coconut_typevar_A_13]:  #420 (line in Coconut source)
    """
    takeUntil :: Measured v a => (v -> Bool) -> FingerTree v a -> FingerTree v a
    -- the longest prefix whose measure doesn't satisfy p
    """  #424 (line in Coconut source)
    return split(p, t)[0]  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeUntil)  #420 (line in Coconut source)


_coconut_typevar_V_10 = _coconut.typing.TypeVar("_coconut_typevar_V_10", infer_variance=True)  #428 (line in Coconut source)
_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #428 (line in Coconut source)

def dropUntil(p: _coconut.typing.Callable[[_coconut_typevar_V_10], bool], t: FingerTree[_coconut_typevar_V_10, _coconut_typevar_A_14]) -> FingerTree[_coconut_typevar_V_10, _coconut_typevar_A_14]:  #428 (line in Coconut source)
    """
    dropUntil :: Measured v a => (v -> Bool) -> FingerTree v a -> FingerTree v a
    -- what's left after the longest prefix whose measure doesn't satisfy p
    """  #432 (line in Coconut source)
    return split(p, t)[1]  #433 (line in Coconut source)


# Transforming:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropUntil)  #428 (line in Coconut source)


_coconut_typevar_V_11 = _coconut.typing.TypeVar("_coconut_typevar_V_11", infer_variance=True)  #439 (line in Coconut source)
_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #439 (line in Coconut source)

@_coconut_tco  #439 (line in Coconut source)
def reverse(t: FingerTree[_coconut_typevar_V_11, _coconut_typevar_A_15]) -> FingerTree[_coconut_typevar_V_11, _coconut_typevar_A_15]:  #439 (line in Coconut source)
    """
    reverse :: Measured v a => FingerTree v a -> FingerTree v a
    """  #442 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(reversed([*t,]))  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse)  #439 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #446 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #446 (line in Coconut source)

@_coconut_tco  #446 (line in Coconut source)
def fmap_(func: _coconut.typing.Callable[[_coconut_typevar_A_16], _coconut_typevar_B_4], t: FingerTree[T.Any, _coconut_typevar_A_16]) -> FingerTree[T.Any, _coconut_typevar_B_4]:  #446 (line in Coconut source)
    """
    fmap' :: (Measured v1 a1, Measured v2 a2) => (a1 -> a2) -> FingerTree v1 a1 -> FingerTree v2 a2
    -- like fmap, but the new elements need to have measures too (so a
    --  FingerTree isn't a Functor)
    """  #451 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(map(func, t))  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmap_)  #446 (line in Coconut source)


_coconut_typevar_V_12 = _coconut.typing.TypeVar("_coconut_typevar_V_12", infer_variance=True)  #455 (line in Coconut source)
_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #455 (line in Coconut source)

def _with_pos(t: FingerTree[_coconut_typevar_V_12, _coconut_typevar_A_17]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_V_12, _coconut_typevar_A_17])]:  #455 (line in Coconut source)
    """Each element, after the measure of what comes before it."""  #456 (line in Coconut source)
    return zip(scan(mappend, map(measure, t), _nothing_measured(t)), t)  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_pos)  #455 (line in Coconut source)


_coconut_typevar_V_13 = _coconut.typing.TypeVar("_coconut_typevar_V_13", infer_variance=True)  #460 (line in Coconut source)
_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #460 (line in Coconut source)

def _with_context(t: FingerTree[_coconut_typevar_V_13, _coconut_typevar_A_18]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_V_13, _coconut_typevar_A_18, _coconut_typevar_V_13])]:  #460 (line in Coconut source)
    """Each element, between the measures of what comes before it and after it."""  #461 (line in Coconut source)
    _coconut_where_measures_0 = [*map(measure, t),]  #463 (line in Coconut source)
    _coconut_where_afters_0 = [*scan(flip(mappend), reversed(_coconut_where_measures_0), _nothing_measured(t)),][::-1]  #464 (line in Coconut source)


    return ((before, x, after) for (before, x), after in zip(_with_pos(t), _coconut_where_afters_0[1:]))  #462 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_context)  #460 (line in Coconut source)


_coconut_typevar_V_14 = _coconut.typing.TypeVar("_coconut_typevar_V_14", infer_variance=True)  #467 (line in Coconut source)
_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #467 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #467 (line in Coconut source)

@_coconut_tco  #467 (line in Coconut source)
def fmapWithPos(func: _coconut.typing.Callable[[_coconut_typevar_V_14, _coconut_typevar_A_19], _coconut_typevar_B_5], t: FingerTree[_coconut_typevar_V_14, _coconut_typevar_A_19]) -> FingerTree[T.Any, _coconut_typevar_B_5]:  #467 (line in Coconut source)
    """
    fmapWithPos :: (Measured v1 a1, Measured v2 a2) => (v1 -> a1 -> a2) -> FingerTree v1 a1 -> FingerTree v2 a2
    -- func also gets the measure of everything before the element
    """  #471 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(starmap(func, _with_pos(t)))  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapWithPos)  #467 (line in Coconut source)


_coconut_typevar_V_15 = _coconut.typing.TypeVar("_coconut_typevar_V_15", infer_variance=True)  #475 (line in Coconut source)
_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #475 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #475 (line in Coconut source)

@_coconut_tco  #475 (line in Coconut source)
def fmapWithContext(func: _coconut.typing.Callable[[_coconut_typevar_V_15, _coconut_typevar_A_20, _coconut_typevar_V_15], _coconut_typevar_B_6], t: FingerTree[_coconut_typevar_V_15, _coconut_typevar_A_20]) -> FingerTree[T.Any, _coconut_typevar_B_6]:  #475 (line in Coconut source)
    """
    fmapWithContext :: (Measured v1 a1, Measured v2 a2) => (v1 -> a1 -> v1 -> a2) -> FingerTree v1 a1 -> FingerTree v2 a2
    -- func also gets the measures of everything before and after the element
    """  #479 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(starmap(func, _with_context(t)))  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapWithContext)  #475 (line in Coconut source)


_coconut_typevar_V_16 = _coconut.typing.TypeVar("_coconut_typevar_V_16", infer_variance=True)  #483 (line in Coconut source)
_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #483 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #483 (line in Coconut source)

@_coconut_tco  #483 (line in Coconut source)
def unsafeFmap(func: _coconut.typing.Callable[[_coconut_typevar_A_21], _coconut_typevar_B_7], t: FingerTree[_coconut_typevar_V_16, _coconut_typevar_A_21]) -> FingerTree[_coconut_typevar_V_16, _coconut_typevar_B_7]:  #483 (line in Coconut source)
    """
    unsafeFmap :: (a -> b) -> FingerTree v a -> FingerTree v b
    -- like fmap_, for a function that doesn't change the measures
    """  #487 (line in Coconut source)
    return _coconut_tail_call_of(FingerTree)(_map_tree(func, t.tree))  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeFmap)  #483 (line in Coconut source)


_coconut_typevar_V_17 = _coconut.typing.TypeVar("_coconut_typevar_V_17", infer_variance=True)  #491 (line in Coconut source)
_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #491 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #491 (line in Coconut source)

def foldlWithPos(func: _coconut.typing.Callable[[_coconut_typevar_B_8, _coconut_typevar_V_17, _coconut_typevar_A_22], _coconut_typevar_B_8], z: _coconut_typevar_B_8, t: FingerTree[_coconut_typevar_V_17, _coconut_typevar_A_22]) -> _coconut_typevar_B_8:  #491 (line in Coconut source)
    """
    foldlWithPos :: Measured v a => (b -> v -> a -> b) -> b -> FingerTree v a -> b
    """  #494 (line in Coconut source)
    return reduce(lambda acc, item: func(acc, *item), _with_pos(t), z)  #495 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlWithPos)  #491 (line in Coconut source)


_coconut_typevar_V_18 = _coconut.typing.TypeVar("_coconut_typevar_V_18", infer_variance=True)  #498 (line in Coconut source)
_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #498 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #498 (line in Coconut source)

@_coconut_tco  #498 (line in Coconut source)
def foldrWithPos(func: _coconut.typing.Callable[[_coconut_typevar_V_18, _coconut_typevar_A_23, _coconut_typevar_B_9], _coconut_typevar_B_9], z: _coconut_typevar_B_9, t: FingerTree[_coconut_typevar_V_18, _coconut_typevar_A_23]) -> _coconut_typevar_B_9:  #498 (line in Coconut source)
    """
    foldrWithPos :: Measured v a => (v -> a -> b -> b) -> b -> FingerTree v a -> b
    """  #501 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(lambda item, acc: func(*item, acc), z, [*_with_pos(t),])  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrWithPos)  #498 (line in Coconut source)


_coconut_typevar_V_19 = _coconut.typing.TypeVar("_coconut_typevar_V_19", infer_variance=True)  #505 (line in Coconut source)
_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #505 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #505 (line in Coconut source)

def foldlWithContext(func: _coconut.typing.Callable[[_coconut_typevar_B_10, _coconut_typevar_V_19, _coconut_typevar_A_24, _coconut_typevar_V_19], _coconut_typevar_B_10], z: _coconut_typevar_B_10, t: FingerTree[_coconut_typevar_V_19, _coconut_typevar_A_24]) -> _coconut_typevar_B_10:  #505 (line in Coconut source)
    """
    foldlWithContext :: Measured v a => (b -> v -> a -> v -> b) -> b -> FingerTree v a -> b
    """  #508 (line in Coconut source)
    return reduce(lambda acc, item: func(acc, *item), _with_context(t), z)  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlWithContext)  #505 (line in Coconut source)


_coconut_typevar_V_20 = _coconut.typing.TypeVar("_coconut_typevar_V_20", infer_variance=True)  #512 (line in Coconut source)
_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #512 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #512 (line in Coconut source)

@_coconut_tco  #512 (line in Coconut source)
def foldrWithContext(func: _coconut.typing.Callable[[_coconut_typevar_V_20, _coconut_typevar_A_25, _coconut_typevar_V_20, _coconut_typevar_B_11], _coconut_typevar_B_11], z: _coconut_typevar_B_11, t: FingerTree[_coconut_typevar_V_20, _coconut_typevar_A_25]) -> _coconut_typevar_B_11:  #512 (line in Coconut source)
    """
    foldrWithContext :: Measured v a => (v -> a -> v -> b -> b) -> b -> FingerTree v a -> b
    """  #515 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(lambda item, acc: func(*item, acc), z, [*_with_context(t),])  #516 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrWithContext)  #512 (line in Coconut source)


@_coconut_tco  #519 (line in Coconut source)
def traverse_(func: _coconut.typing.Callable[[T.Any], T.Any], t: FingerTree[T.Any, T.Any]) -> T.Any:  #519 (line in Coconut source)
    """
    traverse' :: (Measured v1 a1, Measured v2 a2, Applicative f) => (a1 -> f a2) -> FingerTree v1 a1 -> f (FingerTree v2 a2)
    """  #522 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(fromList, traverse(func, toList(t)))  #523 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverse_)  #519 (line in Coconut source)


@_coconut_tco  #526 (line in Coconut source)
def traverseWithPos(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], t: FingerTree[T.Any, T.Any]) -> T.Any:  #526 (line in Coconut source)
    """
    traverseWithPos :: (Measured v1 a1, Measured v2 a2, Applicative f) => (v1 -> a1 -> f a2) -> FingerTree v1 a1 -> f (FingerTree v2 a2)
    """  #529 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(fromList, traverse(lambda item: func(*item), [*_with_pos(t),]))  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseWithPos)  #526 (line in Coconut source)


@_coconut_tco  #533 (line in Coconut source)
def traverseWithContext(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], t: FingerTree[T.Any, T.Any]) -> T.Any:  #533 (line in Coconut source)
    """
    traverseWithContext :: (Measured v1 a1, Measured v2 a2, Applicative f) => (v1 -> a1 -> v1 -> f a2) -> FingerTree v1 a1 -> f (FingerTree v2 a2)
    """  #536 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(fromList, traverse(lambda item: func(*item), [*_with_context(t),]))  #537 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseWithContext)  #533 (line in Coconut source)


@_coconut_tco  #540 (line in Coconut source)
def unsafeTraverse(func: _coconut.typing.Callable[[T.Any], T.Any], t: FingerTree[T.Any, T.Any]) -> T.Any:  #540 (line in Coconut source)
    """
    unsafeTraverse :: Applicative f => (a -> f b) -> FingerTree v a -> f (FingerTree v b)
    -- like traverse_, for a function that doesn't change the measures
    """  #544 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda ys: ((lambda new: unsafeFmap(lambda _: next(new), t)))(iter(ys)), traverse(func, toList(t)))  #545 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeTraverse)  #540 (line in Coconut source)


__all__ = [  #548 (line in Coconut source)
    "viewl",  #549 (line in Coconut source)
    "split",  #550 (line in Coconut source)
    "measure",  #551 (line in Coconut source)
    "FingerTree",  #552 (line in Coconut source)
    "ViewL",  #553 (line in Coconut source)
    "EmptyL",  #554 (line in Coconut source)
    "ConsL",  #555 (line in Coconut source)
    "ViewR",  #556 (line in Coconut source)
    "EmptyR",  #557 (line in Coconut source)
    "SnocR",  #558 (line in Coconut source)
    "empty",  #559 (line in Coconut source)
    "singleton",  #560 (line in Coconut source)
    "fromList",  #561 (line in Coconut source)
    "cons",  #562 (line in Coconut source)
    "snoc",  #563 (line in Coconut source)
    "append", "_coconut_op_U3e_U3c",  #564 (line in Coconut source)
    "null",  #566 (line in Coconut source)
    "viewr",  #567 (line in Coconut source)
    "SearchResult",  #568 (line in Coconut source)
    "Position",  #569 (line in Coconut source)
    "OnLeft",  #570 (line in Coconut source)
    "OnRight",  #571 (line in Coconut source)
    "Nowhere",  #572 (line in Coconut source)
    "search",  #573 (line in Coconut source)
    "takeUntil",  #574 (line in Coconut source)
    "dropUntil",  #575 (line in Coconut source)
    "reverse",  #576 (line in Coconut source)
    "fmap_",  #577 (line in Coconut source)
    "fmapWithPos",  #578 (line in Coconut source)
    "fmapWithContext",  #579 (line in Coconut source)
    "unsafeFmap",  #580 (line in Coconut source)
    "foldlWithPos",  #581 (line in Coconut source)
    "foldrWithPos",  #582 (line in Coconut source)
    "foldlWithContext",  #583 (line in Coconut source)
    "foldrWithContext",  #584 (line in Coconut source)
    "traverse_",  #585 (line in Coconut source)
    "traverseWithPos",  #586 (line in Coconut source)
    "traverseWithContext",  #587 (line in Coconut source)
    "unsafeTraverse"]  #588 (line in Coconut source)
