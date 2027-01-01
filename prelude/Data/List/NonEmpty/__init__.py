#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc892b8fc

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Data/List/NonEmpty/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.List.NonEmpty: non-empty lists.

NonEmpty(head, tail) is Haskell's head :| tail (Coconut operators can't
contain ':'), and is shown and read as "x :| [y,z]". Its tail is a list,
so the infinite NonEmptys of Haskell's iterate, repeat, and cycle aren't
available (Data.List's lazy versions are).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, isinstance, issubclass, max, min, reversed, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)
import builtins as _builtins  #11 (line in Coconut source)

import prelude.Data.List as _L  #13 (line in Coconut source)

from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.base.types import error  #15 (line in Coconut source)
from prelude.base.classes import fmap  #16 (line in Coconut source)
from prelude.base.classes import Monadic  #16 (line in Coconut source)
from prelude.base.classes import mappend  #16 (line in Coconut source)
from prelude.base.foldable import toList as _toList  #17 (line in Coconut source)
from prelude.base.show import showsPrec  #18 (line in Coconut source)
from prelude.util import readable_infix_constructors  #19 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #23 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #35 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #50 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #53 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    class _coconut_data_fields_NonEmpty(_coconut.data_own.lt, _coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut.typing.Sequence[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
        __match_args__ = ('head', 'tail')  #23 (line in Coconut source)
        def __new__(cls, head: '_coconut_typevar_A_0', tail: '_coconut.typing.Sequence[_coconut_typevar_A_0]'):  #23 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def head(self) -> '_coconut_typevar_A_0':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def tail(self) -> '_coconut.typing.Sequence[_coconut_typevar_A_0]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    class _coconut_data_fields_NonEmpty(_coconut.NamedTuple("NonEmpty", [("head", '_coconut_typevar_A_0'), ("tail", '_coconut.typing.Sequence[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
        __slots__ = ()  #23 (line in Coconut source)
@derive_data_methods  #22 (line in Coconut source)
class NonEmpty(_coconut_data_fields_NonEmpty[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
    """
    data NonEmpty a = a :| [a]
    -- NonEmpty(x, xs) is a two-field data type (so list(ne) is (head,
    --  tail)); use toList(ne) or the Foldable functions to get the elements
    """  #28 (line in Coconut source)

    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('head', 'tail')  #23 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #23 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #23 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        head: _coconut_typevar_A_0  #23 (line in Coconut source)
        tail: _coconut.typing.Sequence[_coconut_typevar_A_0]  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (head, tail,) = _coconut.data_field_getters(2)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #23 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #23 (line in Coconut source)
        __iter_getitem__ = None  #23 (line in Coconut source)

    def __new__(cls, head: _coconut_typevar_A_0, tail: _coconut.typing.Iterable[_coconut_typevar_A_0]=()) -> NonEmpty[_coconut_typevar_A_0]:  #30 (line in Coconut source)
        return makedata(cls, head, list(tail))  # type: ignore  #31 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #33 (line in Coconut source)
        return [self.head, *self.tail]  #33 (line in Coconut source)


    @_coconut_tco  #35 (line in Coconut source)
    def __fmap__(  #35 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> NonEmpty[_coconut_typevar_B_0]:  #36 (line in Coconut source)
        return _coconut_tail_call_of(NonEmpty)(  #35 (line in Coconut source)
            func(self.head), [func(x) for x in self.tail])  #36 (line in Coconut source)


    def __extract__(self) -> _coconut_typevar_A_0:  #39 (line in Coconut source)
        return self.head  #39 (line in Coconut source)


    @_coconut_tco  #41 (line in Coconut source)
    def __duplicate__(self) -> NonEmpty[NonEmpty[_coconut_typevar_A_0]]:  #41 (line in Coconut source)
        """The nonempty suffixes (the Comonad instance)."""  #42 (line in Coconut source)
        return _coconut_tail_call_of(NonEmpty)(  #43 (line in Coconut source)
            self, [NonEmpty(x, self.tail[i + 1:]) for i, x in enumerate(self.tail)])  #44 (line in Coconut source)


    @staticmethod  #47 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    def __pure__(x: T.Any) -> NonEmpty[T.Any]:  #48 (line in Coconut source)
        return _coconut_tail_call_of(NonEmpty)(x)  #48 (line in Coconut source)


    @_coconut_tco  #50 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], NonEmpty[_coconut_typevar_B_1]]) -> NonEmpty[_coconut_typevar_B_1]:  #50 (line in Coconut source)
        return _coconut_tail_call_of(fromList)([y for x in toList(self) for y in toList(func(x))])  #51 (line in Coconut source)


    @_coconut_tco  #53 (line in Coconut source)
    def __mappend__(  #53 (line in Coconut source)
        self, other:  #54 (line in Coconut source)
        NonEmpty[_coconut_typevar_B_2]) -> NonEmpty[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_2]]:  #53 (line in Coconut source)
        return _coconut_tail_call_of(NonEmpty)(  #53 (line in Coconut source)
            self.head, [*self.tail, *toList(other)])  #54 (line in Coconut source)


    @_coconut_tco  #57 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #57 (line in Coconut source)
        from prelude.base.foldable import traverse  #58 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(fromList, traverse(func, toList(self)))  #59 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #61 (line in Coconut source)
        _coconut_where_inner_0 = showsPrec(6, self.head)(" :| " + showsPrec(6, self.tail)(""))  #63 (line in Coconut source)

        return lambda s: ("(" + _coconut_where_inner_0 + ")" if d > 5 else _coconut_where_inner_0) + s  #62 (line in Coconut source)


    def __lt__(self, other: NonEmpty[T.Any]) -> bool:  # type: ignore  #65 (line in Coconut source)
        return toList(self) < toList(other)  # type: ignore  #65 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('head', 'tail'))  # type: ignore  #65 (line in Coconut source)

readable_infix_constructors[":|"] = (5, NonEmpty)  # NOQA (registering the constructor with read)  #68 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #71 (line in Coconut source)

@_coconut_tco  #74 (line in Coconut source)
def nonEmpty(xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> Maybe[NonEmpty[_coconut_typevar_A_1]]:  #71 (line in Coconut source)
    """
    nonEmpty :: [a] -> Maybe (NonEmpty a)
    """  #74 (line in Coconut source)
    _coconut_where_items_0 = _elements(xs)  #76 (line in Coconut source)


    if _coconut_where_items_0:  #75 (line in Coconut source)
        return _coconut_tail_call_of(Just)(NonEmpty(_coconut_where_items_0[0], _coconut_where_items_0[1:]))  #75 (line in Coconut source)
    return nothing  #75 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonEmpty)  #71 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #79 (line in Coconut source)

@_coconut_tco  #83 (line in Coconut source)
def fromList(xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> NonEmpty[_coconut_typevar_A_2]:  #79 (line in Coconut source)
    """
    fromList :: [a] -> NonEmpty a
    -- raises ErrorCall on an empty list
    """  #83 (line in Coconut source)
    _coconut_where_items_1 = _elements(xs)  #89 (line in Coconut source)


    if _coconut_where_items_1:  #85 (line in Coconut source)
        return _coconut_tail_call_of(NonEmpty)(_coconut_where_items_1[0], _coconut_where_items_1[1:])  #85 (line in Coconut source)
    return _coconut_tail_call_of(error)("NonEmpty.fromList: empty list")  #87 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #79 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #92 (line in Coconut source)

def toList(ne: NonEmpty[_coconut_typevar_A_3]) -> T.List[_coconut_typevar_A_3]:  #92 (line in Coconut source)
    """
    toList :: NonEmpty a -> [a]
    """  #95 (line in Coconut source)
    return [ne.head, *ne.tail]  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #92 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #99 (line in Coconut source)

def _elements(xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> T.List[_coconut_typevar_A_4]:  #99 (line in Coconut source)
    """The elements of any Foldable."""  #100 (line in Coconut source)
    return list(_toList(xs))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_elements)  #99 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #104 (line in Coconut source)

def head(ne: NonEmpty[_coconut_typevar_A_5]) -> _coconut_typevar_A_5:  #104 (line in Coconut source)
    """
    head :: NonEmpty a -> a
    """  #107 (line in Coconut source)
    return ne.head  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #104 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #111 (line in Coconut source)

def tail(ne: NonEmpty[_coconut_typevar_A_6]) -> _coconut.typing.Sequence[_coconut_typevar_A_6]:  #111 (line in Coconut source)
    """
    tail :: NonEmpty a -> [a]
    """  #114 (line in Coconut source)
    return ne.tail  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tail)  #111 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #118 (line in Coconut source)

def last(ne: NonEmpty[_coconut_typevar_A_7]) -> _coconut_typevar_A_7:  #118 (line in Coconut source)
    """
    last :: NonEmpty a -> a
    """  #121 (line in Coconut source)
    return ne.tail[-1] if ne.tail else ne.head  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #118 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #125 (line in Coconut source)

def init(ne: NonEmpty[_coconut_typevar_A_8]) -> T.List[_coconut_typevar_A_8]:  #125 (line in Coconut source)
    """
    init :: NonEmpty a -> [a]
    """  #128 (line in Coconut source)
    return toList(ne)[:-1]  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(init)  #125 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #132 (line in Coconut source)

@_coconut_tco  #135 (line in Coconut source)
def cons(x: _coconut_typevar_A_9, ne: NonEmpty[_coconut_typevar_A_9]) -> NonEmpty[_coconut_typevar_A_9]:  #132 (line in Coconut source)
    """
    (<|) :: a -> NonEmpty a -> NonEmpty a
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(NonEmpty)(x, toList(ne))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #132 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #139 (line in Coconut source)

def uncons(ne: NonEmpty[_coconut_typevar_A_10]) -> (_coconut.typing.Tuple[_coconut_typevar_A_10, Maybe[NonEmpty[_coconut_typevar_A_10]]]):  #139 (line in Coconut source)
    """
    uncons :: NonEmpty a -> (a, Maybe (NonEmpty a))
    """  #142 (line in Coconut source)
    return (ne.head, nonEmpty(ne.tail))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #139 (line in Coconut source)


def length(ne: NonEmpty[T.Any]) -> int:  #146 (line in Coconut source)
    """
    length :: NonEmpty a -> Int
    """  #149 (line in Coconut source)
    return 1 + len(ne.tail)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #146 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #153 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #153 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def map(func: _coconut.typing.Callable[[_coconut_typevar_A_11], _coconut_typevar_B_3], ne: NonEmpty[_coconut_typevar_A_11]) -> NonEmpty[_coconut_typevar_B_3]:  #153 (line in Coconut source)
    """
    map :: (a -> b) -> NonEmpty a -> NonEmpty b
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(ne.__fmap__)(func)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #153 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #160 (line in Coconut source)

@_coconut_tco  #163 (line in Coconut source)
def reverse(ne: NonEmpty[_coconut_typevar_A_12]) -> NonEmpty[_coconut_typevar_A_12]:  #160 (line in Coconut source)
    """
    reverse :: NonEmpty a -> NonEmpty a
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(toList(ne)[::-1])  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse)  #160 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #167 (line in Coconut source)

@_coconut_tco  #170 (line in Coconut source)
def sort(ne: NonEmpty[_coconut_typevar_A_13]) -> NonEmpty[_coconut_typevar_A_13]:  #167 (line in Coconut source)
    """
    sort :: Ord a => NonEmpty a -> NonEmpty a
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(sorted(toList(ne)))  # type: ignore  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort)  #167 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #174 (line in Coconut source)

@_coconut_tco  #177 (line in Coconut source)
def sortBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_14, _coconut_typevar_A_14], T.Any], ne: NonEmpty[_coconut_typevar_A_14]) -> NonEmpty[_coconut_typevar_A_14]:  #174 (line in Coconut source)
    """
    sortBy :: (a -> a -> Ordering) -> NonEmpty a -> NonEmpty a
    """  #177 (line in Coconut source)
    from prelude.Data.List import sortBy as list_sortBy  #178 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(list_sortBy(cmp, toList(ne)))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortBy)  #174 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #182 (line in Coconut source)

@_coconut_tco  #185 (line in Coconut source)
def sortWith(key: _coconut.typing.Callable[[_coconut_typevar_A_15], T.Any], ne: NonEmpty[_coconut_typevar_A_15]) -> NonEmpty[_coconut_typevar_A_15]:  #182 (line in Coconut source)
    """
    sortWith :: Ord o => (a -> o) -> NonEmpty a -> NonEmpty a
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(sorted(toList(ne), key=key))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortWith)  #182 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #189 (line in Coconut source)

def groupBy(eq: _coconut.typing.Callable[[_coconut_typevar_A_16, _coconut_typevar_A_16], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_16]) -> T.List[NonEmpty[_coconut_typevar_A_16]]:  #189 (line in Coconut source)
    """
    groupBy :: Foldable f => (a -> a -> Bool) -> f a -> [NonEmpty a]
    """  #192 (line in Coconut source)
    from prelude.Data.List import groupBy as list_groupBy  #193 (line in Coconut source)
    return [fromList(g) for g in list_groupBy(eq, _elements(xs))]  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #189 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #197 (line in Coconut source)

@_coconut_tco  #200 (line in Coconut source)
def group(xs: _coconut.typing.Iterable[_coconut_typevar_A_17]) -> T.List[NonEmpty[_coconut_typevar_A_17]]:  #197 (line in Coconut source)
    """
    group :: (Foldable f, Eq a) => f a -> [NonEmpty a]
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(groupBy)((_coconut.operator.eq), xs)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group)  #197 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #204 (line in Coconut source)

@_coconut_tco  #207 (line in Coconut source)
def groupWith(key: _coconut.typing.Callable[[_coconut_typevar_A_18], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_18]) -> T.List[NonEmpty[_coconut_typevar_A_18]]:  #204 (line in Coconut source)
    """
    groupWith :: (Foldable f, Eq b) => (a -> b) -> f a -> [NonEmpty a]
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(groupBy)(lambda x, y: key(x) == key(y), xs)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupWith)  #204 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #211 (line in Coconut source)

def groupAllWith(key: _coconut.typing.Callable[[_coconut_typevar_A_19], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_19]) -> T.List[NonEmpty[_coconut_typevar_A_19]]:  #211 (line in Coconut source)
    """
    groupAllWith :: Ord b => (a -> b) -> [a] -> [NonEmpty a]
    -- Coconut's collectby, in key order
    """  #215 (line in Coconut source)
    return [  #216 (line in Coconut source)
        fromList(members)  #217 (line in Coconut source)
        for _, members in sorted(collectby(key, _elements(xs)).items(), key=_coconut.operator.itemgetter((0)))]  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupAllWith)  #211 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #222 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #222 (line in Coconut source)

@_coconut_tco  #225 (line in Coconut source)
def zip(ne1: NonEmpty[_coconut_typevar_A_20], ne2: NonEmpty[_coconut_typevar_B_4]) -> NonEmpty[(_coconut.typing.Tuple[_coconut_typevar_A_20, _coconut_typevar_B_4])]:  #222 (line in Coconut source)
    """
    zip :: NonEmpty a -> NonEmpty b -> NonEmpty (a, b)
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(list(_builtins.zip(toList(ne1), toList(ne2))))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #222 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #229 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #229 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #229 (line in Coconut source)

@_coconut_tco  #236 (line in Coconut source)
def zipWith(  #229 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_21, _coconut_typevar_B_5], _coconut_typevar_C_0],  #230 (line in Coconut source)
    ne1: NonEmpty[_coconut_typevar_A_21],  #231 (line in Coconut source)
    ne2: NonEmpty[_coconut_typevar_B_5]  #232 (line in Coconut source)
    ) -> NonEmpty[_coconut_typevar_C_0]:  #233 (line in Coconut source)
    """
    zipWith :: (a -> b -> c) -> NonEmpty a -> NonEmpty b -> NonEmpty c
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of(fromList)([func(x, y) for x, y in _builtins.zip(toList(ne1), toList(ne2))])  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #229 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #240 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #240 (line in Coconut source)

def unzip(ne: NonEmpty[(_coconut.typing.Tuple[_coconut_typevar_A_22, _coconut_typevar_B_6])]) -> (_coconut.typing.Tuple[NonEmpty[_coconut_typevar_A_22], NonEmpty[_coconut_typevar_B_6]]):  #240 (line in Coconut source)
    """
    unzip :: Functor f => f (a, b) -> (f a, f b)
    """  #243 (line in Coconut source)
    return (  #244 (line in Coconut source)
        NonEmpty(ne.head[0], [x for x, _ in ne.tail]),  #245 (line in Coconut source)
        NonEmpty(ne.head[1], [y for _, y in ne.tail]))  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #240 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #250 (line in Coconut source)

@_coconut_tco  #253 (line in Coconut source)
def singleton(x: _coconut_typevar_A_23) -> NonEmpty[_coconut_typevar_A_23]:  #250 (line in Coconut source)
    """
    singleton :: a -> NonEmpty a
    """  #253 (line in Coconut source)
    return _coconut_tail_call_of(NonEmpty)(x)  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #250 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #257 (line in Coconut source)

@_coconut_tco  #260 (line in Coconut source)
def at(ne: NonEmpty[_coconut_typevar_A_24], n: int) -> _coconut_typevar_A_24:  #257 (line in Coconut source)
    """
    (!!) :: HasCallStack => NonEmpty a -> Int -> a
    """  #260 (line in Coconut source)
    return _coconut_tail_call_of(_L.at)(toList(ne), n)  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(at)  #257 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #264 (line in Coconut source)

@_coconut_tco  #267 (line in Coconut source)
def append(ne1: NonEmpty[_coconut_typevar_A_25], ne2: NonEmpty[_coconut_typevar_A_25]) -> NonEmpty[_coconut_typevar_A_25]:  #264 (line in Coconut source)
    """
    append :: NonEmpty a -> NonEmpty a -> NonEmpty a
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(NonEmpty)(ne1.head, [*ne1.tail, *toList(ne2)])  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(append)  #264 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #271 (line in Coconut source)

@_coconut_tco  #274 (line in Coconut source)
def appendList(ne: NonEmpty[_coconut_typevar_A_26], xs: _coconut.typing.Iterable[_coconut_typevar_A_26]) -> NonEmpty[_coconut_typevar_A_26]:  #271 (line in Coconut source)
    """
    appendList :: NonEmpty a -> [a] -> NonEmpty a
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(NonEmpty)(ne.head, [*ne.tail, *_elements(xs)])  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendList)  #271 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #278 (line in Coconut source)

@_coconut_tco  #281 (line in Coconut source)
def prependList(xs: _coconut.typing.Iterable[_coconut_typevar_A_27], ne: NonEmpty[_coconut_typevar_A_27]) -> NonEmpty[_coconut_typevar_A_27]:  #278 (line in Coconut source)
    """
    prependList :: [a] -> NonEmpty a -> NonEmpty a
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(_elements(xs) + toList(ne))  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prependList)  #278 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #285 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #285 (line in Coconut source)

@_coconut_tco  #289 (line in Coconut source)
def unfoldr(func: _coconut.typing.Callable[[_coconut_typevar_B_7], (_coconut.typing.Tuple[_coconut_typevar_A_28, Maybe[_coconut_typevar_B_7]])], seed: _coconut_typevar_B_7) -> NonEmpty[_coconut_typevar_A_28]:  #285 (line in Coconut source)
    """
    unfoldr :: (a -> (b, Maybe a)) -> a -> NonEmpty b
    -- func gives an element and maybe the next seed
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.unfoldr(_coconut_partial(fmap, func), Just(seed)))  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #285 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #293 (line in Coconut source)

@_coconut_tco  #296 (line in Coconut source)
def intersperse(sep: _coconut_typevar_A_29, ne: NonEmpty[_coconut_typevar_A_29]) -> NonEmpty[_coconut_typevar_A_29]:  #293 (line in Coconut source)
    """
    intersperse :: a -> NonEmpty a -> NonEmpty a
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.intersperse(sep, toList(ne)))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperse)  #293 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #300 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #300 (line in Coconut source)

@_coconut_tco  #303 (line in Coconut source)
def scanl(func: _coconut.typing.Callable[[_coconut_typevar_B_8, _coconut_typevar_A_30], _coconut_typevar_B_8], init: _coconut_typevar_B_8, xs: _coconut.typing.Iterable[_coconut_typevar_A_30]) -> NonEmpty[_coconut_typevar_B_8]:  #300 (line in Coconut source)
    """
    scanl :: Foldable f => (b -> a -> b) -> b -> f a -> NonEmpty b
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.scanl(func, init, _elements(xs)))  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #300 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #307 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #307 (line in Coconut source)

@_coconut_tco  #310 (line in Coconut source)
def scanr(func: _coconut.typing.Callable[[_coconut_typevar_A_31, _coconut_typevar_B_9], _coconut_typevar_B_9], init: _coconut_typevar_B_9, xs: _coconut.typing.Iterable[_coconut_typevar_A_31]) -> NonEmpty[_coconut_typevar_B_9]:  #307 (line in Coconut source)
    """
    scanr :: Foldable f => (a -> b -> b) -> b -> f a -> NonEmpty b
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.scanr(func, init, _elements(xs)))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr)  #307 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #314 (line in Coconut source)

@_coconut_tco  #317 (line in Coconut source)
def scanl1(func: _coconut.typing.Callable[[_coconut_typevar_A_32, _coconut_typevar_A_32], _coconut_typevar_A_32], ne: NonEmpty[_coconut_typevar_A_32]) -> NonEmpty[_coconut_typevar_A_32]:  #314 (line in Coconut source)
    """
    scanl1 :: (a -> a -> a) -> NonEmpty a -> NonEmpty a
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.scanl1(func, toList(ne)))  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl1)  #314 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #321 (line in Coconut source)

@_coconut_tco  #324 (line in Coconut source)
def scanr1(func: _coconut.typing.Callable[[_coconut_typevar_A_33, _coconut_typevar_A_33], _coconut_typevar_A_33], ne: NonEmpty[_coconut_typevar_A_33]) -> NonEmpty[_coconut_typevar_A_33]:  #321 (line in Coconut source)
    """
    scanr1 :: (a -> a -> a) -> NonEmpty a -> NonEmpty a
    """  #324 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.scanr1(func, toList(ne)))  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1)  #321 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #328 (line in Coconut source)

@_coconut_tco  #331 (line in Coconut source)
def transpose(nes: NonEmpty[NonEmpty[_coconut_typevar_A_34]]) -> NonEmpty[NonEmpty[_coconut_typevar_A_34]]:  #328 (line in Coconut source)
    """
    transpose :: NonEmpty (NonEmpty a) -> NonEmpty (NonEmpty a)
    """  #331 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(  #332 (line in Coconut source)
        [fromList(row) for row in _L.transpose([toList(ne) for ne in toList(nes)])])  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transpose)  #328 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #338 (line in Coconut source)

@_coconut_tco  #342 (line in Coconut source)
def inits(xs: _coconut.typing.Iterable[_coconut_typevar_A_35]) -> NonEmpty[_coconut.typing.Sequence[_coconut_typevar_A_35]]:  #338 (line in Coconut source)
    """
    inits :: Foldable f => f a -> NonEmpty [a]
    -- starts with []
    """  #342 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.inits(_elements(xs)))  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits)  #338 (line in Coconut source)


_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #346 (line in Coconut source)

@_coconut_tco  #350 (line in Coconut source)
def tails(xs: _coconut.typing.Iterable[_coconut_typevar_A_36]) -> NonEmpty[_coconut.typing.Sequence[_coconut_typevar_A_36]]:  #346 (line in Coconut source)
    """
    tails :: Foldable f => f a -> NonEmpty [a]
    -- ends with []
    """  #350 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.tails(_elements(xs)))  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails)  #346 (line in Coconut source)


_coconut_typevar_A_37 = _coconut.typing.TypeVar("_coconut_typevar_A_37", infer_variance=True)  #354 (line in Coconut source)

@_coconut_tco  #357 (line in Coconut source)
def inits1(ne: NonEmpty[_coconut_typevar_A_37]) -> NonEmpty[NonEmpty[_coconut_typevar_A_37]]:  #354 (line in Coconut source)
    """
    inits1 :: NonEmpty a -> NonEmpty (NonEmpty a)
    """  #357 (line in Coconut source)
    return _coconut_tail_call_of((fromList))([fromList(xs) for xs in _L.inits(toList(ne))[1:]])  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits1)  #354 (line in Coconut source)


_coconut_typevar_A_38 = _coconut.typing.TypeVar("_coconut_typevar_A_38", infer_variance=True)  #361 (line in Coconut source)

@_coconut_tco  #364 (line in Coconut source)
def tails1(ne: NonEmpty[_coconut_typevar_A_38]) -> NonEmpty[NonEmpty[_coconut_typevar_A_38]]:  #361 (line in Coconut source)
    """
    tails1 :: NonEmpty a -> NonEmpty (NonEmpty a)
    """  #364 (line in Coconut source)
    return _coconut_tail_call_of((fromList))([fromList(xs) for xs in _L.tails(toList(ne))[:-1]])  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails1)  #361 (line in Coconut source)


_coconut_typevar_A_39 = _coconut.typing.TypeVar("_coconut_typevar_A_39", infer_variance=True)  #368 (line in Coconut source)

@_coconut_tco  #372 (line in Coconut source)
def insert(x: _coconut_typevar_A_39, xs: _coconut.typing.Iterable[_coconut_typevar_A_39]) -> NonEmpty[_coconut_typevar_A_39]:  #368 (line in Coconut source)
    """
    insert :: (Foldable f, Ord a) => a -> f a -> NonEmpty a
    -- inserts x before the first element that's greater than it
    """  #372 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.insert(x, _elements(xs)))  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #368 (line in Coconut source)


_coconut_typevar_A_40 = _coconut.typing.TypeVar("_coconut_typevar_A_40", infer_variance=True)  #376 (line in Coconut source)

def take(n: int, ne: NonEmpty[_coconut_typevar_A_40]) -> T.List[_coconut_typevar_A_40]:  #376 (line in Coconut source)
    """
    take :: Int -> NonEmpty a -> [a]
    """  #379 (line in Coconut source)
    return toList(ne)[:max(n, 0)]  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #376 (line in Coconut source)


_coconut_typevar_A_41 = _coconut.typing.TypeVar("_coconut_typevar_A_41", infer_variance=True)  #383 (line in Coconut source)

def drop(n: int, ne: NonEmpty[_coconut_typevar_A_41]) -> T.List[_coconut_typevar_A_41]:  #383 (line in Coconut source)
    """
    drop :: Int -> NonEmpty a -> [a]
    """  #386 (line in Coconut source)
    return toList(ne)[max(n, 0):]  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #383 (line in Coconut source)


_coconut_typevar_A_42 = _coconut.typing.TypeVar("_coconut_typevar_A_42", infer_variance=True)  #390 (line in Coconut source)

def splitAt(n: int, ne: NonEmpty[_coconut_typevar_A_42]) -> (_coconut.typing.Tuple[T.List[_coconut_typevar_A_42], T.List[_coconut_typevar_A_42]]):  #390 (line in Coconut source)
    """
    splitAt :: Int -> NonEmpty a -> ([a], [a])
    """  #393 (line in Coconut source)
    return (take(n, ne), drop(n, ne))  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #390 (line in Coconut source)


_coconut_typevar_A_43 = _coconut.typing.TypeVar("_coconut_typevar_A_43", infer_variance=True)  #397 (line in Coconut source)

def takeWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_43], bool], ne: NonEmpty[_coconut_typevar_A_43]) -> T.List[_coconut_typevar_A_43]:  #397 (line in Coconut source)
    """
    takeWhile :: (a -> Bool) -> NonEmpty a -> [a]
    """  #400 (line in Coconut source)
    return (list)(_L.takeWhile(pred, toList(ne)))  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #397 (line in Coconut source)


_coconut_typevar_A_44 = _coconut.typing.TypeVar("_coconut_typevar_A_44", infer_variance=True)  #404 (line in Coconut source)

def dropWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_44], bool], ne: NonEmpty[_coconut_typevar_A_44]) -> T.List[_coconut_typevar_A_44]:  #404 (line in Coconut source)
    """
    dropWhile :: (a -> Bool) -> NonEmpty a -> [a]
    """  #407 (line in Coconut source)
    return (list)(_L.dropWhile(pred, toList(ne)))  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #404 (line in Coconut source)


_coconut_typevar_A_45 = _coconut.typing.TypeVar("_coconut_typevar_A_45", infer_variance=True)  #411 (line in Coconut source)

@_coconut_tco  #414 (line in Coconut source)
def span(pred: _coconut.typing.Callable[[_coconut_typevar_A_45], bool], ne: NonEmpty[_coconut_typevar_A_45]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_45], _coconut.typing.Sequence[_coconut_typevar_A_45]]):  #411 (line in Coconut source)
    """
    span :: (a -> Bool) -> NonEmpty a -> ([a], [a])
    """  #414 (line in Coconut source)
    return _coconut_tail_call_of(_L.span)(pred, toList(ne))  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #411 (line in Coconut source)


_coconut_typevar_A_46 = _coconut.typing.TypeVar("_coconut_typevar_A_46", infer_variance=True)  #418 (line in Coconut source)

@_coconut_tco  #421 (line in Coconut source)
def break_(pred: _coconut.typing.Callable[[_coconut_typevar_A_46], bool], ne: NonEmpty[_coconut_typevar_A_46]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_46], _coconut.typing.Sequence[_coconut_typevar_A_46]]):  #418 (line in Coconut source)
    """
    break :: (a -> Bool) -> NonEmpty a -> ([a], [a])
    """  #421 (line in Coconut source)
    return _coconut_tail_call_of(span)(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), ne)  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(break_)  #418 (line in Coconut source)


_coconut_typevar_A_47 = _coconut.typing.TypeVar("_coconut_typevar_A_47", infer_variance=True)  #425 (line in Coconut source)

def filter(pred: _coconut.typing.Callable[[_coconut_typevar_A_47], bool], ne: NonEmpty[_coconut_typevar_A_47]) -> T.List[_coconut_typevar_A_47]:  #425 (line in Coconut source)
    """
    filter :: (a -> Bool) -> NonEmpty a -> [a]
    """  #428 (line in Coconut source)
    return [x for x in toList(ne) if pred(x)]  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #425 (line in Coconut source)


_coconut_typevar_A_48 = _coconut.typing.TypeVar("_coconut_typevar_A_48", infer_variance=True)  #432 (line in Coconut source)

@_coconut_tco  #435 (line in Coconut source)
def partition(pred: _coconut.typing.Callable[[_coconut_typevar_A_48], bool], ne: NonEmpty[_coconut_typevar_A_48]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_48], _coconut.typing.Sequence[_coconut_typevar_A_48]]):  #432 (line in Coconut source)
    """
    partition :: (a -> Bool) -> NonEmpty a -> ([a], [a])
    """  #435 (line in Coconut source)
    return _coconut_tail_call_of(_L.partition)(pred, toList(ne))  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #432 (line in Coconut source)


_coconut_typevar_A_49 = _coconut.typing.TypeVar("_coconut_typevar_A_49", infer_variance=True)  #439 (line in Coconut source)

@_coconut_tco  #442 (line in Coconut source)
def isPrefixOf(xs: _coconut.typing.Iterable[_coconut_typevar_A_49], ne: NonEmpty[_coconut_typevar_A_49]) -> bool:  #439 (line in Coconut source)
    """
    isPrefixOf :: Eq a => [a] -> NonEmpty a -> Bool
    """  #442 (line in Coconut source)
    return _coconut_tail_call_of(_L.isPrefixOf)(_elements(xs), toList(ne))  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPrefixOf)  #439 (line in Coconut source)


_coconut_typevar_A_50 = _coconut.typing.TypeVar("_coconut_typevar_A_50", infer_variance=True)  #446 (line in Coconut source)

@_coconut_tco  #449 (line in Coconut source)
def nubBy(eq: _coconut.typing.Callable[[_coconut_typevar_A_50, _coconut_typevar_A_50], bool], ne: NonEmpty[_coconut_typevar_A_50]) -> NonEmpty[_coconut_typevar_A_50]:  #446 (line in Coconut source)
    """
    nubBy :: (a -> a -> Bool) -> NonEmpty a -> NonEmpty a
    """  #449 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.nubBy(eq, toList(ne)))  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubBy)  #446 (line in Coconut source)


_coconut_typevar_A_51 = _coconut.typing.TypeVar("_coconut_typevar_A_51", infer_variance=True)  #453 (line in Coconut source)

@_coconut_tco  #456 (line in Coconut source)
def nub(ne: NonEmpty[_coconut_typevar_A_51]) -> NonEmpty[_coconut_typevar_A_51]:  #453 (line in Coconut source)
    """
    nub :: Eq a => NonEmpty a -> NonEmpty a
    """  #456 (line in Coconut source)
    return _coconut_tail_call_of(nubBy)((_coconut.operator.eq), ne)  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nub)  #453 (line in Coconut source)


_coconut_typevar_A_52 = _coconut.typing.TypeVar("_coconut_typevar_A_52", infer_variance=True)  #460 (line in Coconut source)

@_coconut_tco  #464 (line in Coconut source)
def sortOn(key: _coconut.typing.Callable[[_coconut_typevar_A_52], T.Any], ne: NonEmpty[_coconut_typevar_A_52]) -> NonEmpty[_coconut_typevar_A_52]:  #460 (line in Coconut source)
    """
    sortOn :: Ord b => (a -> b) -> NonEmpty a -> NonEmpty a
    -- (key is called once per element)
    """  #464 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.sortOn(key, toList(ne)))  #465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortOn)  #460 (line in Coconut source)


_coconut_typevar_A_53 = _coconut.typing.TypeVar("_coconut_typevar_A_53", infer_variance=True)  #468 (line in Coconut source)

@_coconut_tco  #471 (line in Coconut source)
def groupBy1(eq: _coconut.typing.Callable[[_coconut_typevar_A_53, _coconut_typevar_A_53], bool], ne: NonEmpty[_coconut_typevar_A_53]) -> NonEmpty[NonEmpty[_coconut_typevar_A_53]]:  #468 (line in Coconut source)
    """
    groupBy1 :: (a -> a -> Bool) -> NonEmpty a -> NonEmpty (NonEmpty a)
    """  #471 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(groupBy(eq, toList(ne)))  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy1)  #468 (line in Coconut source)


_coconut_typevar_A_54 = _coconut.typing.TypeVar("_coconut_typevar_A_54", infer_variance=True)  #475 (line in Coconut source)

@_coconut_tco  #478 (line in Coconut source)
def group1(ne: NonEmpty[_coconut_typevar_A_54]) -> NonEmpty[NonEmpty[_coconut_typevar_A_54]]:  #475 (line in Coconut source)
    """
    group1 :: Eq a => NonEmpty a -> NonEmpty (NonEmpty a)
    """  #478 (line in Coconut source)
    return _coconut_tail_call_of(groupBy1)((_coconut.operator.eq), ne)  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group1)  #475 (line in Coconut source)


_coconut_typevar_A_55 = _coconut.typing.TypeVar("_coconut_typevar_A_55", infer_variance=True)  #482 (line in Coconut source)

@_coconut_tco  #485 (line in Coconut source)
def groupWith1(key: _coconut.typing.Callable[[_coconut_typevar_A_55], T.Any], ne: NonEmpty[_coconut_typevar_A_55]) -> NonEmpty[NonEmpty[_coconut_typevar_A_55]]:  #482 (line in Coconut source)
    """
    groupWith1 :: Eq b => (a -> b) -> NonEmpty a -> NonEmpty (NonEmpty a)
    """  #485 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(groupWith(key, toList(ne)))  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupWith1)  #482 (line in Coconut source)


_coconut_typevar_A_56 = _coconut.typing.TypeVar("_coconut_typevar_A_56", infer_variance=True)  #489 (line in Coconut source)

@_coconut_tco  #492 (line in Coconut source)
def groupAllWith1(key: _coconut.typing.Callable[[_coconut_typevar_A_56], T.Any], ne: NonEmpty[_coconut_typevar_A_56]) -> NonEmpty[NonEmpty[_coconut_typevar_A_56]]:  #489 (line in Coconut source)
    """
    groupAllWith1 :: Ord b => (a -> b) -> NonEmpty a -> NonEmpty (NonEmpty a)
    """  #492 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(groupAllWith(key, toList(ne)))  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupAllWith1)  #489 (line in Coconut source)


_coconut_typevar_A_57 = _coconut.typing.TypeVar("_coconut_typevar_A_57", infer_variance=True)  #496 (line in Coconut source)

@_coconut_tco  #500 (line in Coconut source)
def permutations(xs: _coconut.typing.Iterable[_coconut_typevar_A_57]) -> NonEmpty[_coconut.typing.Sequence[_coconut_typevar_A_57]]:  #496 (line in Coconut source)
    """
    permutations :: [a] -> NonEmpty [a]
    -- in Data.List's order, starting with xs itself
    """  #500 (line in Coconut source)
    return _coconut_tail_call_of((fromList))(_L.permutations(_elements(xs)))  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(permutations)  #496 (line in Coconut source)


_coconut_typevar_A_58 = _coconut.typing.TypeVar("_coconut_typevar_A_58", infer_variance=True)  #504 (line in Coconut source)

@_coconut_tco  #507 (line in Coconut source)
def permutations1(ne: NonEmpty[_coconut_typevar_A_58]) -> NonEmpty[NonEmpty[_coconut_typevar_A_58]]:  #504 (line in Coconut source)
    """
    permutations1 :: NonEmpty a -> NonEmpty (NonEmpty a)
    """  #507 (line in Coconut source)
    return _coconut_tail_call_of((fromList))([fromList(xs) for xs in _L.permutations(toList(ne))])  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(permutations1)  #504 (line in Coconut source)


def xor(ne: NonEmpty[bool]) -> bool:  #511 (line in Coconut source)
    """
    xor :: NonEmpty Bool -> Bool
    -- whether an odd number of the elements are True
    """  #515 (line in Coconut source)
    return (reduce)((_coconut.operator.ne), toList(ne))  #516 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xor)  #511 (line in Coconut source)


@_coconut_tco  #519 (line in Coconut source)
def some1(v: T.Any) -> T.Any:  #519 (line in Coconut source)
    """
    some1 :: Alternative f => f a -> f (NonEmpty a)
    """  #522 (line in Coconut source)
    from prelude.Control.Applicative import some  #523 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(fromList, some(v))  #524 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(some1)  #519 (line in Coconut source)


def sconcat(ne: NonEmpty[T.Any]) -> T.Any:  #527 (line in Coconut source)
    """
    sconcat :: Semigroup a => NonEmpty a -> a
    """  #530 (line in Coconut source)
    return (reduce)(mappend, ne.tail, ne.head)  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sconcat)  #527 (line in Coconut source)


@_coconut_tco  #534 (line in Coconut source)
def compareLength(ne: NonEmpty[T.Any], n: int) -> T.Any:  #534 (line in Coconut source)
    """
    compareLength :: NonEmpty a -> Int -> Ordering
    -- only looks at as much of ne as it has to
    """  #538 (line in Coconut source)
    return _coconut_tail_call_of(_L.compareLength)(ne.tail, n - 1)  #539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compareLength)  #534 (line in Coconut source)


__all__ = [  #542 (line in Coconut source)
    "NonEmpty",  #543 (line in Coconut source)
    "nonEmpty",  #544 (line in Coconut source)
    "fromList",  #545 (line in Coconut source)
    "toList",  #546 (line in Coconut source)
    "head",  #547 (line in Coconut source)
    "tail",  #548 (line in Coconut source)
    "last",  #549 (line in Coconut source)
    "init",  #550 (line in Coconut source)
    "cons",  #551 (line in Coconut source)
    "uncons",  #552 (line in Coconut source)
    "length",  #553 (line in Coconut source)
    "map",  #554 (line in Coconut source)
    "reverse",  #555 (line in Coconut source)
    "sort",  #556 (line in Coconut source)
    "sortBy",  #557 (line in Coconut source)
    "sortWith",  #558 (line in Coconut source)
    "groupBy",  #559 (line in Coconut source)
    "group",  #560 (line in Coconut source)
    "groupWith",  #561 (line in Coconut source)
    "groupAllWith",  #562 (line in Coconut source)
    "zip",  #563 (line in Coconut source)
    "zipWith",  #564 (line in Coconut source)
    "unzip",  #565 (line in Coconut source)
    "sconcat",  #566 (line in Coconut source)
    "singleton",  #567 (line in Coconut source)
    "at",  #568 (line in Coconut source)
    "append",  #569 (line in Coconut source)
    "appendList",  #570 (line in Coconut source)
    "prependList",  #571 (line in Coconut source)
    "unfoldr",  #572 (line in Coconut source)
    "intersperse",  #573 (line in Coconut source)
    "scanl",  #574 (line in Coconut source)
    "scanr",  #575 (line in Coconut source)
    "scanl1",  #576 (line in Coconut source)
    "scanr1",  #577 (line in Coconut source)
    "transpose",  #578 (line in Coconut source)
    "inits",  #579 (line in Coconut source)
    "tails",  #580 (line in Coconut source)
    "inits1",  #581 (line in Coconut source)
    "tails1",  #582 (line in Coconut source)
    "insert",  #583 (line in Coconut source)
    "take",  #584 (line in Coconut source)
    "drop",  #585 (line in Coconut source)
    "splitAt",  #586 (line in Coconut source)
    "takeWhile",  #587 (line in Coconut source)
    "dropWhile",  #588 (line in Coconut source)
    "span",  #589 (line in Coconut source)
    "break_",  #590 (line in Coconut source)
    "filter",  #591 (line in Coconut source)
    "partition",  #592 (line in Coconut source)
    "isPrefixOf",  #593 (line in Coconut source)
    "nubBy",  #594 (line in Coconut source)
    "nub",  #595 (line in Coconut source)
    "sortOn",  #596 (line in Coconut source)
    "groupBy1",  #597 (line in Coconut source)
    "group1",  #598 (line in Coconut source)
    "groupWith1",  #599 (line in Coconut source)
    "groupAllWith1",  #600 (line in Coconut source)
    "permutations",  #601 (line in Coconut source)
    "permutations1",  #602 (line in Coconut source)
    "xor",  #603 (line in Coconut source)
    "some1",  #604 (line in Coconut source)
    "compareLength"]  #605 (line in Coconut source)
