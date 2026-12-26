#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x77bef1b3

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Control/Lens/Traversal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Lens.Traversal: optics with any number of foci.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #6 (line in Coconut source)

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import pure_as  #8 (line in Coconut source)
from prelude.base.classes import ap  #8 (line in Coconut source)
from prelude.base.classes import asTypeOf  #8 (line in Coconut source)
from prelude.base.classes import Polymorphic  #8 (line in Coconut source)
from prelude.base.foldable import traverse as _traverse  #9 (line in Coconut source)
from prelude.base.foldable import mapAccumL  #9 (line in Coconut source)
from prelude.base.foldable import mapAccumR  #9 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.base.types import EmptyStructure  #10 (line in Coconut source)
from prelude.Control.Applicative import ZipList  #11 (line in Coconut source)
from prelude.Control.Comonad.Store import Store  #12 (line in Coconut source)
from prelude.Control.Lens.Internal import Indexed  #13 (line in Coconut source)
from prelude.Control.Lens.Internal import applied  #13 (line in Coconut source)
from prelude.Control.Lens.Internal import plain  #13 (line in Coconut source)
from prelude.Control.Lens.Internal import withIndices  #13 (line in Coconut source)
from prelude.Control.Lens.Internal import together  #13 (line in Coconut source)
from prelude.Control.Lens.Internal import foci_from  #13 (line in Coconut source)
from prelude.Control.Lens.Internal import refill  #13 (line in Coconut source)
from prelude.Control.Lens.Internal import onFoci  #13 (line in Coconut source)
from prelude.Control.Lens.Internal import _contravariant  #13 (line in Coconut source)
from prelude.Control.Lens.Fold import has  #24 (line in Coconut source)
from prelude.Control.Lens.Fold import toListOf  #24 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #25 (line in Coconut source)
from prelude.Control.Lens.Setter import over  #26 (line in Coconut source)
from prelude.Control.Lens.Setter import iover  #26 (line in Coconut source)
from prelude.Control.Lens.Type import Traversal  #27 (line in Coconut source)
from prelude.Control.Lens.Type import IndexedTraversal  #27 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #27 (line in Coconut source)
from prelude.Data.Bitraversable import bitraverse  #28 (line in Coconut source)


def traversal(func: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], T.Any], T.Any]) -> Traversal:  #31 (line in Coconut source)
    """
    traversal :: ((a -> f b) -> s -> f t) -> Traversal s t a b
    -- a traversal from a function like traverse
    """  #35 (line in Coconut source)
    return _coconut_partial(plain, func)  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traversal)  #31 (line in Coconut source)


_elements: Traversal = _coconut_partial(plain, _traverse)  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)


@_coconut_tco  #42 (line in Coconut source)
def traversed(k: T.Any) -> T.Any:  #42 (line in Coconut source)
    """
    traversed :: Traversable t => IndexedTraversal Int (t a) (t b) a b
    -- every element of any Traversable (lists, tuples, Maybe, mappings'
    --  values, ...), by position
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of((indexing(_elements) if (isinstance)(k, Indexed) else _elements))(k)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traversed)  #42 (line in Coconut source)


traversed64 = traversed  #51 (line in Coconut source)


def indexing(l: Traversal) -> IndexedTraversal:  #54 (line in Coconut source)
    """
    indexing :: Traversal s t a b -> IndexedTraversal Int s t a b
    -- numbers the foci of l from 0
    """  #58 (line in Coconut source)
    return _coconut_lambda_partial(onFoci, l, lambda k, xs: (k(n, x) for n, (_, x) in enumerate(xs)))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indexing)  #54 (line in Coconut source)


indexing64 = indexing  #62 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def _both(k: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> T.Any:  #65 (line in Coconut source)
    return _coconut_tail_call_of(bitraverse)(k, k, p)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #65 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def both(k: T.Any) -> T.Any:  #68 (line in Coconut source)
    """
    both :: Bitraversable r => Traversal (r a a) (r b b) a b
    -- both elements of a pair (or what's in an Either)
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(plain)(_both, k)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(both)  #68 (line in Coconut source)


both1 = both  #76 (line in Coconut source)

#: traverse1 :: Traversable1 t => IndexedTraversal1 Int (t a) (t b) a b
#: -- every element of something that has to have one
traverse1 = traversed  #80 (line in Coconut source)


def beside(l: Traversal, r: Traversal) -> Traversal:  #83 (line in Coconut source)
    """
    beside :: Bitraversable r => Traversal s t a b -> Traversal s' t' a b -> Traversal (r s s') (r t t') a b
    -- l's foci in the first element of a pair, and r's in the second
    """  #87 (line in Coconut source)
    return lambda k: together(lambda funcs, p: bitraverse(funcs[0], funcs[1], p), l(k), r(k))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(beside)  #83 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def ignored(k: T.Any) -> T.Any:  #91 (line in Coconut source)
    """
    ignored :: Applicative f => pafb -> s -> f s
    -- no foci at all
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(plain)(lambda _, s: pure(s), k)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ignored)  #91 (line in Coconut source)


def failing(l: Traversal, r: Traversal) -> Traversal:  #99 (line in Coconut source)
    """
    failing :: Traversal s t a b -> Traversal s t a b -> Traversal s t a b
    -- l, or r if l has no foci
    """  #103 (line in Coconut source)
    return lambda k: together(lambda funcs, s: funcs[0](s) if has(l, s) else funcs[1](s), l(k), r(k))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failing)  #99 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def deepOf(structure: Traversal, l: Traversal) -> Traversal:  #107 (line in Coconut source)
    """
    deepOf :: Traversal s t s t -> Traversal s t a b -> Traversal s t a b
    -- the foci of l in the outermost parts of a structure that have any
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(failing)(l, lambda k: lambda s: applied(structure, deepOf(structure, l)(k), s))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deepOf)  #107 (line in Coconut source)


def taking(n: int, l: Traversal) -> Traversal:  #115 (line in Coconut source)
    """
    taking :: Int -> Traversal s t a a -> Traversal s t a a
    -- only the first n foci of l
    """  #119 (line in Coconut source)
    return _coconut_lambda_partial(onFoci, l, lambda k, xs: starmap(k, _coconut_iter_getitem(xs, _coconut.slice(None, max(0, n)))))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(taking)  #115 (line in Coconut source)


def dropping(n: int, l: Traversal) -> Traversal:  #123 (line in Coconut source)
    """
    dropping :: Int -> Traversal s t a a -> Traversal s t a a
    -- all but the first n foci of l
    """  #127 (line in Coconut source)
    return _coconut_lambda_partial(onFoci, l, lambda k, xs: (pure(x) if j < n else k(i, x) for j, (i, x) in enumerate(xs)))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropping)  #123 (line in Coconut source)


def elementsOf(l: Traversal, pred: _coconut.typing.Callable[[int], bool]) -> IndexedTraversal:  #131 (line in Coconut source)
    """
    elementsOf :: Traversal s t a a -> (Int -> Bool) -> IndexedTraversal Int s t a a
    -- the foci of l at the positions that satisfy pred
    """  #135 (line in Coconut source)
    return _coconut_lambda_partial(onFoci,  #136 (line in Coconut source)
        l, lambda k, xs: (k(j, x) if pred(j) else pure(x) for j, (_, x) in enumerate(xs)))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elementsOf)  #131 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def elements(pred: _coconut.typing.Callable[[int], bool]) -> IndexedTraversal:  #141 (line in Coconut source)
    """
    elements :: Traversable t => (Int -> Bool) -> IndexedTraversal' Int (t a) a
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(elementsOf)(traversed, pred)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elements)  #141 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def elementOf(l: Traversal, n: int) -> IndexedTraversal:  #148 (line in Coconut source)
    """
    elementOf :: Traversal s t a a -> Int -> IndexedTraversal Int s t a a
    -- the nth focus of l, from 0
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(elementsOf)(l, (_coconut_complex_partial(_coconut.operator.eq, {1: n}, 2, ())))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elementOf)  #148 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def element(n: int) -> IndexedTraversal:  #156 (line in Coconut source)
    """
    element :: Traversable t => Int -> IndexedTraversal' Int (t a) a
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(elementOf)(traversed, n)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(element)  #156 (line in Coconut source)


class _Unfocused(_coconut.NamedTuple("_Unfocused", [("name", 'str'), ("val", 'T.Any')]), Polymorphic):  #163 (line in Coconut source)
    """
    What a lens onto something that turned out not to be there gives: like
    pure(val), since there's nothing to set, but an error to look at.
    """  #167 (line in Coconut source)

    __slots__ = ()  #163 (line in Coconut source)
    _coconut_is_data = True  #163 (line in Coconut source)
    __match_args__ = ('name', 'val')  #163 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #163 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #163 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #163 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #163 (line in Coconut source)
    def __eq__(self, other):  #163 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #163 (line in Coconut source)
    def __hash__(self):  #163 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #163 (line in Coconut source)
    if not TYPE_CHECKING:  #163 (line in Coconut source)
        name: str  #163 (line in Coconut source)
        val: T.Any  #163 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #163 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #163 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #163 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #163 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #163 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, val,) = _coconut.data_field_getters(2)  #163 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #163 (line in Coconut source)

    @_coconut_tco  #169 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #169 (line in Coconut source)
        if _contravariant(example):  #170 (line in Coconut source)
            raise EmptyStructure(f"{self.name}: empty traversal")  #171 (line in Coconut source)
        return _coconut_tail_call_of(pure_as)(self.val, example)  #172 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #174 (line in Coconut source)
        return _Unfocused(self.name, func(self.val))  #174 (line in Coconut source)


    @_coconut_tco  #176 (line in Coconut source)
    def __ap__(self, other: T.Any) -> T.Any:  #176 (line in Coconut source)
        if not (isinstance)(other, Polymorphic):  #179 (line in Coconut source)
            return _coconut_tail_call_of(ap)((asTypeOf)(self, other), other)  #178 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(self.val, other)  #180 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'val'))  #177 (line in Coconut source)

def _one_focus(name: str, n: int, l: Traversal) -> Lens:  #184 (line in Coconut source)
    """The nth focus of l (only the first or the last, 0 or -1), as a lens."""  #185 (line in Coconut source)
    return _coconut_partial(onFoci, l, _coconut_partial(_run_one, name, n))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one_focus)  #184 (line in Coconut source)


def _run_one(  #189 (line in Coconut source)
    name: str,  #190 (line in Coconut source)
    n: int,  #191 (line in Coconut source)
    k: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #192 (line in Coconut source)
    xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> _coconut.typing.Iterable[T.Any]:  #193 (line in Coconut source)
    found = list(_coconut_iter_getitem(xs, _coconut.slice(None, 1)) if n == 0 else xs)  #195 (line in Coconut source)
    return [pure(x) for _, x in found[:-1]] + [  #196 (line in Coconut source)
        k(*found[-1]) if found else _Unfocused(name, None),]  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_one)  #189 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def singular(l: Traversal) -> Lens:  #201 (line in Coconut source)
    """
    singular :: Traversal s t a a -> Lens s t a a
    -- a traversal as a lens onto its first focus, which has to exist to
    --  look at it (setting it does nothing if it doesn't)
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(_one_focus)("singular", 0, l)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singular)  #201 (line in Coconut source)


unsafeSingular = singular  #210 (line in Coconut source)

#: head1 :: Traversable1 t => Lens' (t a) a
#: -- the first element of something that has to have one, such as a NonEmpty
head1: Lens = _one_focus("head1", 0, traversed)  #214 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #214 (line in Coconut source)

#: last1 :: Traversable1 t => Lens' (t a) a
last1: Lens = _one_focus("last1", -1, traversed)  #217 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #217 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def partsOf(l: Traversal) -> Lens:  #220 (line in Coconut source)
    """
    partsOf :: Traversal s t a a -> Lens s t [a] [a]
    -- all the foci of l as one list, so that they can be sorted, reversed, ...:
    --  ((3, 1), 2) |> partsOf(beside(both, ident)) %~ sorted == ((1, 2), 3); if it's set to a shorter
    --  list, the rest of the foci are left alone, and any extras are ignored
    """  #226 (line in Coconut source)
    return _coconut_tail_call_of(lens)(_coconut_partial(toListOf, l), _coconut_partial(refill, l))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partsOf)  #220 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def _refill_all(l: Traversal, s: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #230 (line in Coconut source)
    new = list(xs)  #231 (line in Coconut source)
    if len(new) < len(toListOf(l, s)):  #232 (line in Coconut source)
        raise ValueError("unsafePartsOf: not enough elements were supplied")  #233 (line in Coconut source)
    return _coconut_tail_call_of(refill)(l, s, new)  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refill_all)  #230 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def unsafePartsOf(l: Traversal) -> Lens:  #237 (line in Coconut source)
    """
    unsafePartsOf :: Traversal s t a b -> Lens s t [a] [b]
    -- partsOf, but it has to be set to a list of at least the same length
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(lens)(_coconut_partial(toListOf, l), _coconut_partial(_refill_all, l))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafePartsOf)  #237 (line in Coconut source)


partsOf_ = partsOf  #245 (line in Coconut source)
unsafePartsOf_ = unsafePartsOf  #246 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def _iparts(l: IndexedTraversal, k: _coconut.typing.Callable[[T.Any, T.Any], T.Any], s: T.Any) -> T.Any:  #249 (line in Coconut source)
    _coconut_where_pairs_0 = list(foci_from(l, (), s))  #251 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(_coconut_partial(refill, l, s), k([i for i, _ in _coconut_where_pairs_0], [x for _, x in _coconut_where_pairs_0]))  #250 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_iparts)  #249 (line in Coconut source)


def ipartsOf(l: IndexedTraversal) -> IndexedTraversal:  #254 (line in Coconut source)
    """
    ipartsOf :: IndexedTraversal i s t a a -> IndexedLens [i] s t [a] [a]
    """  #257 (line in Coconut source)
    return _coconut_partial(withIndices, _coconut_partial(_iparts, l))  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ipartsOf)  #254 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def _with_hole(l: Traversal, s: T.Any, xs: T.List[T.Any], i: int, new: T.Any) -> T.Any:  #261 (line in Coconut source)
    return _coconut_tail_call_of(refill)(l, s, [*xs[:i], new, *xs[i + 1:]])  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_hole)  #261 (line in Coconut source)


def holesOf(l: Traversal, s: T.Any) -> T.List[Store[T.Any, T.Any]]:  #265 (line in Coconut source)
    """
    holesOf :: Traversal s t a a -> s -> [Store a t]
    -- for each focus of l, a Store of it that rebuilds s with just that one
    --  changed: [peek(0, hole) for hole in holesOf(traversed, [1, 2])]
    --  == [[0, 2], [1, 0]]
    """  #271 (line in Coconut source)
    xs = toListOf(l, s)  #272 (line in Coconut source)
    return [Store(_coconut_partial(_with_hole, l, s, xs, i), x) for i, x in enumerate(xs)]  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(holesOf)  #265 (line in Coconut source)


holes1Of = holesOf  #276 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def _at_end(  #279 (line in Coconut source)
    choose: _coconut.typing.Callable[..., T.Any],  #280 (line in Coconut source)
    k: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #281 (line in Coconut source)
    s: _Mapping[T.Any, T.Any]  #282 (line in Coconut source)
    ) -> T.Any:  #283 (line in Coconut source)
    if not s:  #284 (line in Coconut source)
        return _coconut_tail_call_of(pure)(s)  #285 (line in Coconut source)
    key: T.Any = choose(s)  #286 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda x: type(s)({**s, key: x}), k(key, s[key]))  # type: ignore  #287 (line in Coconut source)


#: traverseMin :: TraverseMin k m => IndexedTraversal' k (m v) v
#: -- the value of a mapping's smallest key
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at_end)  #279 (line in Coconut source)


traverseMin: IndexedTraversal = _coconut_partial(withIndices, _coconut_partial(_at_end, min))  #292 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #292 (line in Coconut source)

#: traverseMax :: TraverseMax k m => IndexedTraversal' k (m v) v
#: -- the value of a mapping's largest key
traverseMax: IndexedTraversal = _coconut_partial(withIndices, _coconut_partial(_at_end, max))  #296 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #296 (line in Coconut source)


# Using traversals:


@_coconut_tco  #302 (line in Coconut source)
def traverseOf(l: Traversal, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #302 (line in Coconut source)
    """
    traverseOf :: Applicative f => Traversal s t a b -> (a -> f b) -> s -> f t
    (%%~) = traverseOf
    -- runs an effectful function on every focus
    """  #307 (line in Coconut source)
    return _coconut_tail_call_of(applied)(l, func, s)  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseOf)  #302 (line in Coconut source)


mapMOf = traverseOf  #311 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def forOf(l: Traversal, s: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #314 (line in Coconut source)
    """
    forOf :: Applicative f => Traversal s t a b -> s -> (a -> f b) -> f t
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of(applied)(l, func, s)  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forOf)  #314 (line in Coconut source)


forMOf = forOf  #321 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def sequenceAOf(l: Traversal, s: T.Any) -> T.Any:  #324 (line in Coconut source)
    """
    sequenceAOf :: Applicative f => Traversal s t (f b) b -> s -> f t
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of(applied)(l, ident, s)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceAOf)  #324 (line in Coconut source)


sequenceOf = sequenceAOf  #331 (line in Coconut source)


@_coconut_tco  #334 (line in Coconut source)
def itraverseOf(l: IndexedTraversal, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], s: T.Any) -> T.Any:  #334 (line in Coconut source)
    """
    itraverseOf :: Applicative f => IndexedTraversal i s t a b -> (i -> a -> f b) -> s -> f t
    (%%@~) = itraverseOf
    """  #338 (line in Coconut source)
    return _coconut_tail_call_of(applied)(l, Indexed(func), s)  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(itraverseOf)  #334 (line in Coconut source)


imapMOf = itraverseOf  #342 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def iforOf(l: IndexedTraversal, s: T.Any, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #345 (line in Coconut source)
    """
    iforOf :: Applicative f => IndexedTraversal i s t a b -> s -> (i -> a -> f b) -> f t
    """  #348 (line in Coconut source)
    return _coconut_tail_call_of(itraverseOf)(l, func, s)  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iforOf)  #345 (line in Coconut source)


iforMOf = iforOf  #352 (line in Coconut source)


def transposeOf(l: Traversal, s: T.Any) -> T.List[T.Any]:  #355 (line in Coconut source)
    """
    transposeOf :: Traversal s t [a] a -> s -> [t]
    -- transposeOf(traversed, [[1, 2], [3, 4]]) == [[1, 3], [2, 4]]
    """  #359 (line in Coconut source)
    return list(applied(l, ZipList, s).getZipList)  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transposeOf)  #355 (line in Coconut source)


def mapAccumLOf(  #363 (line in Coconut source)
    l: Traversal,  #364 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])],  #365 (line in Coconut source)
    init: T.Any,  #366 (line in Coconut source)
    s: T.Any) -> (  #367 (line in Coconut source)
    _coconut.typing.Tuple[T.Any, T.Any]):  #368 (line in Coconut source)
    """
    mapAccumLOf :: Traversal s t a b -> (acc -> a -> (acc, b)) -> acc -> s -> (acc, t)
    -- updates the foci from left to right, passing along an accumulator
    """  #372 (line in Coconut source)
    _coconut_where_acc_0, _coconut_where_new_0 = mapAccumL(func, init, toListOf(l, s))  #374 (line in Coconut source)


    return (_coconut_where_acc_0, refill(l, s, _coconut_where_new_0))  #373 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumLOf)  #363 (line in Coconut source)


def mapAccumROf(  #377 (line in Coconut source)
    l: Traversal,  #378 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])],  #379 (line in Coconut source)
    init: T.Any,  #380 (line in Coconut source)
    s: T.Any) -> (  #381 (line in Coconut source)
    _coconut.typing.Tuple[T.Any, T.Any]):  #382 (line in Coconut source)
    """
    mapAccumROf :: Traversal s t a b -> (acc -> a -> (acc, b)) -> acc -> s -> (acc, t)
    """  #385 (line in Coconut source)
    _coconut_where_acc_1, _coconut_where_new_1 = mapAccumR(func, init, toListOf(l, s))  #387 (line in Coconut source)


    return (_coconut_where_acc_1, refill(l, s, _coconut_where_new_1))  #386 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumROf)  #377 (line in Coconut source)


def imapAccumLOf(  #390 (line in Coconut source)
    l: IndexedTraversal,  #391 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])],  #392 (line in Coconut source)
    init: T.Any,  #393 (line in Coconut source)
    s: T.Any) -> (  #394 (line in Coconut source)
    _coconut.typing.Tuple[T.Any, T.Any]):  #395 (line in Coconut source)
    """
    imapAccumLOf :: IndexedTraversal i s t a b -> (i -> acc -> a -> (acc, b)) -> acc -> s -> (acc, t)
    """  #398 (line in Coconut source)
    if TYPE_CHECKING:  #400 (line in Coconut source)
        _coconut_lambda_0 = (lambda z, _coconut_lambda_arg_1: ([(func(i, z, x)) for [i, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #401 (line in Coconut source)
    else:  #400 (line in Coconut source)
        @_coconut_tco  #400 (line in Coconut source)
        @_coconut_match_params('2 z, _coconut_match_arg_1')  #400 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #400 (line in Coconut source)
            if TYPE_CHECKING:  #400 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_sentinel  #400 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #400 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #400 (line in Coconut source)
                z = _coconut_sentinel  #400 (line in Coconut source)
                i = _coconut_sentinel  #400 (line in Coconut source)
                x = _coconut_sentinel  #400 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #400 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #400 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("z" not in _coconut_match_kwargs)):  #400 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (z, (i, x))', _coconut_match_args, _coconut_match_kwargs)  #400 (line in Coconut source)
            _coconut_match_set_name_z = _coconut_match_args[0]  #400 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[1]  #400 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #400 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (z, (i, x))', _coconut_match_args, _coconut_match_kwargs)  #400 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_0[0]  #400 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[1]  #400 (line in Coconut source)
            if _coconut_match_kwargs:  #400 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (z, (i, x))', _coconut_match_args, _coconut_match_kwargs)  #400 (line in Coconut source)
            z = _coconut_match_set_name_z  #400 (line in Coconut source)
            i = _coconut_match_set_name_i  #400 (line in Coconut source)
            x = _coconut_match_set_name_x  #400 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #400 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (z, (i, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #400 (line in Coconut source)
            return _coconut_tail_call_of(func)(i, z, x)  #401 (line in Coconut source)

    _coconut_where_acc_2, _coconut_where_new_2 = mapAccumL(  #400 (line in Coconut source)
        (((lambda z, _coconut_lambda_arg_1: ([(func(i, z, x)) for [i, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), init, list(foci_from(l, (), s)))  #401 (line in Coconut source)


    return (_coconut_where_acc_2, refill(l, s, _coconut_where_new_2))  #399 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapAccumLOf)  #390 (line in Coconut source)


def imapAccumROf(  #405 (line in Coconut source)
    l: IndexedTraversal,  #406 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])],  #407 (line in Coconut source)
    init: T.Any,  #408 (line in Coconut source)
    s: T.Any) -> (  #409 (line in Coconut source)
    _coconut.typing.Tuple[T.Any, T.Any]):  #410 (line in Coconut source)
    """
    imapAccumROf :: IndexedTraversal i s t a b -> (i -> acc -> a -> (acc, b)) -> acc -> s -> (acc, t)
    """  #413 (line in Coconut source)
    if TYPE_CHECKING:  #415 (line in Coconut source)
        _coconut_lambda_1 = (lambda z, _coconut_lambda_arg_1: ([(func(i, z, x)) for [i, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #416 (line in Coconut source)
    else:  #415 (line in Coconut source)
        @_coconut_tco  #415 (line in Coconut source)
        @_coconut_match_params('2 z, _coconut_match_arg_1')  #415 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #415 (line in Coconut source)
            if TYPE_CHECKING:  #415 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_sentinel  #415 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #415 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #415 (line in Coconut source)
                z = _coconut_sentinel  #415 (line in Coconut source)
                i = _coconut_sentinel  #415 (line in Coconut source)
                x = _coconut_sentinel  #415 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #415 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #415 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("z" not in _coconut_match_kwargs)):  #415 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (z, (i, x))', _coconut_match_args, _coconut_match_kwargs)  #415 (line in Coconut source)
            _coconut_match_set_name_z = _coconut_match_args[0]  #415 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[1]  #415 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #415 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (z, (i, x))', _coconut_match_args, _coconut_match_kwargs)  #415 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_1[0]  #415 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_1[1]  #415 (line in Coconut source)
            if _coconut_match_kwargs:  #415 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (z, (i, x))', _coconut_match_args, _coconut_match_kwargs)  #415 (line in Coconut source)
            z = _coconut_match_set_name_z  #415 (line in Coconut source)
            i = _coconut_match_set_name_i  #415 (line in Coconut source)
            x = _coconut_match_set_name_x  #415 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #415 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (z, (i, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #415 (line in Coconut source)
            return _coconut_tail_call_of(func)(i, z, x)  #416 (line in Coconut source)

    _coconut_where_acc_3, _coconut_where_new_3 = mapAccumR(  #415 (line in Coconut source)
        (((lambda z, _coconut_lambda_arg_1: ([(func(i, z, x)) for [i, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), init, list(foci_from(l, (), s)))  #416 (line in Coconut source)


    return (_coconut_where_acc_3, refill(l, s, _coconut_where_new_3))  #414 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapAccumROf)  #405 (line in Coconut source)


@_coconut_tco  #420 (line in Coconut source)
def scanl1Of(l: Traversal, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], s: T.Any) -> T.Any:  #420 (line in Coconut source)
    """
    scanl1Of :: Traversal s t a a -> (a -> a -> a) -> s -> t
    """  #423 (line in Coconut source)
    return _coconut_tail_call_of(refill)(l, s, scan(func, toListOf(l, s)))  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl1Of)  #420 (line in Coconut source)


@_coconut_tco  #427 (line in Coconut source)
def scanr1Of(l: Traversal, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], s: T.Any) -> T.Any:  #427 (line in Coconut source)
    """
    scanr1Of :: Traversal s t a a -> (a -> a -> a) -> s -> t
    """  #430 (line in Coconut source)
    return _coconut_tail_call_of(refill)(l, s, list(scan(lambda acc, x: func(x, acc), toListOf(l, s)[::-1]))[::-1])  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1Of)  #427 (line in Coconut source)


@_coconut_tco  #434 (line in Coconut source)
def failover(l: Traversal, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> Maybe[T.Any]:  #434 (line in Coconut source)
    """
    failover :: Alternative m => Traversal s t a b -> (a -> b) -> s -> m t
    -- over, but Nothing if there are no foci
    """  #438 (line in Coconut source)
    if has(l, s):  #439 (line in Coconut source)
        return _coconut_tail_call_of(Just)(over(l, func, s))  #439 (line in Coconut source)
    return nothing  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failover)  #434 (line in Coconut source)


@_coconut_tco  #442 (line in Coconut source)
def ifailover(  #442 (line in Coconut source)
    l: IndexedTraversal,  #443 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #444 (line in Coconut source)
    s: T.Any  #445 (line in Coconut source)
    ) -> Maybe[T.Any]:  #446 (line in Coconut source)
    """
    ifailover :: Alternative m => IndexedTraversal i s t a b -> (i -> a -> b) -> s -> m t
    """  #449 (line in Coconut source)
    if has(l, s):  #450 (line in Coconut source)
        return _coconut_tail_call_of(Just)(iover(l, func, s))  #450 (line in Coconut source)
    return nothing  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifailover)  #442 (line in Coconut source)


cloneTraversal = ident  #453 (line in Coconut source)
cloneIndexedTraversal = ident  #454 (line in Coconut source)
cloneIndexPreservingTraversal = ident  #455 (line in Coconut source)
confusing = ident  #456 (line in Coconut source)


__all__ = [  #459 (line in Coconut source)
    "traversal",  #460 (line in Coconut source)
    "traversed",  #461 (line in Coconut source)
    "traversed64",  #462 (line in Coconut source)
    "indexing",  #463 (line in Coconut source)
    "indexing64",  #464 (line in Coconut source)
    "both",  #465 (line in Coconut source)
    "both1",  #466 (line in Coconut source)
    "traverse1",  #467 (line in Coconut source)
    "head1",  #468 (line in Coconut source)
    "last1",  #469 (line in Coconut source)
    "beside",  #470 (line in Coconut source)
    "ignored",  #471 (line in Coconut source)
    "failing",  #472 (line in Coconut source)
    "deepOf",  #473 (line in Coconut source)
    "taking",  #474 (line in Coconut source)
    "dropping",  #475 (line in Coconut source)
    "elementsOf",  #476 (line in Coconut source)
    "elements",  #477 (line in Coconut source)
    "elementOf",  #478 (line in Coconut source)
    "element",  #479 (line in Coconut source)
    "singular",  #480 (line in Coconut source)
    "unsafeSingular",  #481 (line in Coconut source)
    "partsOf",  #482 (line in Coconut source)
    "unsafePartsOf",  #483 (line in Coconut source)
    "partsOf_",  #484 (line in Coconut source)
    "unsafePartsOf_",  #485 (line in Coconut source)
    "ipartsOf",  #486 (line in Coconut source)
    "holesOf",  #487 (line in Coconut source)
    "holes1Of",  #488 (line in Coconut source)
    "traverseMin",  #489 (line in Coconut source)
    "traverseMax",  #490 (line in Coconut source)
    "traverseOf",  #491 (line in Coconut source)
    "mapMOf",  #492 (line in Coconut source)
    "forOf",  #493 (line in Coconut source)
    "forMOf",  #494 (line in Coconut source)
    "sequenceAOf",  #495 (line in Coconut source)
    "sequenceOf",  #496 (line in Coconut source)
    "itraverseOf",  #497 (line in Coconut source)
    "imapMOf",  #498 (line in Coconut source)
    "iforOf",  #499 (line in Coconut source)
    "iforMOf",  #500 (line in Coconut source)
    "transposeOf",  #501 (line in Coconut source)
    "mapAccumLOf",  #502 (line in Coconut source)
    "mapAccumROf",  #503 (line in Coconut source)
    "imapAccumLOf",  #504 (line in Coconut source)
    "imapAccumROf",  #505 (line in Coconut source)
    "scanl1Of",  #506 (line in Coconut source)
    "scanr1Of",  #507 (line in Coconut source)
    "failover",  #508 (line in Coconut source)
    "ifailover",  #509 (line in Coconut source)
    "cloneTraversal",  #510 (line in Coconut source)
    "cloneIndexedTraversal",  #511 (line in Coconut source)
    "cloneIndexPreservingTraversal",  #512 (line in Coconut source)
    "confusing"]  #513 (line in Coconut source)
