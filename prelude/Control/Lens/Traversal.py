#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe7759e6b

# Compiled with Coconut version 3.4.0-post_dev17
# This file was compiled from ../../../prelude-source/Control/Lens/Traversal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Lens.Traversal: optics with any number of foci.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev17', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #6 (line in Coconut source)

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.foldable import traverse as _traverse  #9 (line in Coconut source)
from prelude.base.foldable import mapAccumL  #9 (line in Coconut source)
from prelude.base.foldable import mapAccumR  #9 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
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
from prelude.Control.Lens.Fold import has  #23 (line in Coconut source)
from prelude.Control.Lens.Fold import toListOf  #23 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #24 (line in Coconut source)
from prelude.Control.Lens.Setter import over  #25 (line in Coconut source)
from prelude.Control.Lens.Setter import iover  #25 (line in Coconut source)
from prelude.Control.Lens.Type import Traversal  #26 (line in Coconut source)
from prelude.Control.Lens.Type import IndexedTraversal  #26 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #26 (line in Coconut source)
from prelude.Data.Bitraversable import bitraverse  #27 (line in Coconut source)


def traversal(func: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], T.Any], T.Any]) -> Traversal:  #30 (line in Coconut source)
    """
    traversal :: ((a -> f b) -> s -> f t) -> Traversal s t a b
    -- a traversal from a function like traverse
    """  #34 (line in Coconut source)
    return _coconut_partial(plain, func)  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traversal)  #30 (line in Coconut source)


_elements: Traversal = _coconut_partial(plain, _traverse)  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)


@_coconut_tco  #41 (line in Coconut source)
def traversed(k: T.Any) -> T.Any:  #41 (line in Coconut source)
    """
    traversed :: Traversable t => IndexedTraversal Int (t a) (t b) a b
    -- every element of any Traversable (lists, tuples, Maybe, mappings'
    --  values, ...), by position
    """  #46 (line in Coconut source)
    return _coconut_tail_call_of((indexing(_elements) if (isinstance)(k, Indexed) else _elements))(k)  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traversed)  #41 (line in Coconut source)


traversed64 = traversed  #50 (line in Coconut source)


def indexing(l: Traversal) -> IndexedTraversal:  #53 (line in Coconut source)
    """
    indexing :: Traversal s t a b -> IndexedTraversal Int s t a b
    -- numbers the foci of l from 0
    """  #57 (line in Coconut source)
    return _coconut_lambda_partial(onFoci, l, lambda k, xs: (k(n, x) for n, (_, x) in enumerate(xs)))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indexing)  #53 (line in Coconut source)


indexing64 = indexing  #61 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def _both(k: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> T.Any:  #64 (line in Coconut source)
    return _coconut_tail_call_of(bitraverse)(k, k, p)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #64 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def both(k: T.Any) -> T.Any:  #67 (line in Coconut source)
    """
    both :: Bitraversable r => Traversal (r a a) (r b b) a b
    -- both elements of a pair (or what's in an Either)
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(plain)(_both, k)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(both)  #67 (line in Coconut source)


both1 = both  #75 (line in Coconut source)


def beside(l: Traversal, r: Traversal) -> Traversal:  #78 (line in Coconut source)
    """
    beside :: Bitraversable r => Traversal s t a b -> Traversal s' t' a b -> Traversal (r s s') (r t t') a b
    -- l's foci in the first element of a pair, and r's in the second
    """  #82 (line in Coconut source)
    return lambda k: together(lambda funcs, p: bitraverse(funcs[0], funcs[1], p), l(k), r(k))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(beside)  #78 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def ignored(k: T.Any) -> T.Any:  #86 (line in Coconut source)
    """
    ignored :: Applicative f => pafb -> s -> f s
    -- no foci at all
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(plain)(lambda _, s: pure(s), k)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ignored)  #86 (line in Coconut source)


def failing(l: Traversal, r: Traversal) -> Traversal:  #94 (line in Coconut source)
    """
    failing :: Traversal s t a b -> Traversal s t a b -> Traversal s t a b
    -- l, or r if l has no foci
    """  #98 (line in Coconut source)
    return lambda k: together(lambda funcs, s: funcs[0](s) if has(l, s) else funcs[1](s), l(k), r(k))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failing)  #94 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def deepOf(structure: Traversal, l: Traversal) -> Traversal:  #102 (line in Coconut source)
    """
    deepOf :: Traversal s t s t -> Traversal s t a b -> Traversal s t a b
    -- the foci of l in the outermost parts of a structure that have any
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(failing)(l, lambda k: lambda s: applied(structure, deepOf(structure, l)(k), s))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deepOf)  #102 (line in Coconut source)


def taking(n: int, l: Traversal) -> Traversal:  #110 (line in Coconut source)
    """
    taking :: Int -> Traversal s t a a -> Traversal s t a a
    -- only the first n foci of l
    """  #114 (line in Coconut source)
    return _coconut_lambda_partial(onFoci, l, lambda k, xs: starmap(k, _coconut_iter_getitem(xs, _coconut.slice(None, max(0, n)))))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(taking)  #110 (line in Coconut source)


def dropping(n: int, l: Traversal) -> Traversal:  #118 (line in Coconut source)
    """
    dropping :: Int -> Traversal s t a a -> Traversal s t a a
    -- all but the first n foci of l
    """  #122 (line in Coconut source)
    return _coconut_lambda_partial(onFoci, l, lambda k, xs: (pure(x) if j < n else k(i, x) for j, (i, x) in enumerate(xs)))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropping)  #118 (line in Coconut source)


def elementsOf(l: Traversal, pred: _coconut.typing.Callable[[int], bool]) -> IndexedTraversal:  #126 (line in Coconut source)
    """
    elementsOf :: Traversal s t a a -> (Int -> Bool) -> IndexedTraversal Int s t a a
    -- the foci of l at the positions that satisfy pred
    """  #130 (line in Coconut source)
    return _coconut_lambda_partial(onFoci, l, lambda k, xs: (k(j, x) if pred(j) else pure(x) for j, (_, x) in enumerate(xs)))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elementsOf)  #126 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def elements(pred: _coconut.typing.Callable[[int], bool]) -> IndexedTraversal:  #134 (line in Coconut source)
    """
    elements :: Traversable t => (Int -> Bool) -> IndexedTraversal' Int (t a) a
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(elementsOf)(traversed, pred)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elements)  #134 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def elementOf(l: Traversal, n: int) -> IndexedTraversal:  #141 (line in Coconut source)
    """
    elementOf :: Traversal s t a a -> Int -> IndexedTraversal Int s t a a
    -- the nth focus of l, from 0
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(elementsOf)(l, (_coconut_complex_partial(_coconut.operator.eq, {1: n}, 2, ())))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elementOf)  #141 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def element(n: int) -> IndexedTraversal:  #149 (line in Coconut source)
    """
    element :: Traversable t => Int -> IndexedTraversal' Int (t a) a
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(elementOf)(traversed, n)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(element)  #149 (line in Coconut source)


def _first_only(k: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> _coconut.typing.Iterable[T.Any]:  #156 (line in Coconut source)
    first = (list)(_coconut_iter_getitem(xs, _coconut.slice(None, 1)))  #157 (line in Coconut source)
    if not first:  #158 (line in Coconut source)
        raise ValueError("singular: the traversal has no foci")  #159 (line in Coconut source)
    return [k(*first[0]),]  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_only)  #156 (line in Coconut source)


def singular(l: Traversal) -> Lens:  #163 (line in Coconut source)
    """
    singular :: Traversal s t a a -> Lens s t a a
    -- a traversal as a lens onto its first focus, which has to exist
    """  #167 (line in Coconut source)
    return _coconut_partial(onFoci, l, _first_only)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singular)  #163 (line in Coconut source)


unsafeSingular = singular  #171 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def partsOf(l: Traversal) -> Lens:  #174 (line in Coconut source)
    """
    partsOf :: Traversal s t a a -> Lens s t [a] [a]
    -- all the foci of l as one list, so that they can be sorted, reversed, ...:
    --  ((3, 1), 2) |> partsOf(beside(both, ident)) %~ sorted == ((1, 2), 3); if it's set to a shorter
    --  list, the rest of the foci are left alone, and any extras are ignored
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(lens)(_coconut_partial(toListOf, l), _coconut_partial(refill, l))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partsOf)  #174 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def _refill_all(l: Traversal, s: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #184 (line in Coconut source)
    new = list(xs)  #185 (line in Coconut source)
    if len(new) < len(toListOf(l, s)):  #186 (line in Coconut source)
        raise ValueError("unsafePartsOf: not enough elements were supplied")  #187 (line in Coconut source)
    return _coconut_tail_call_of(refill)(l, s, new)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refill_all)  #184 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def unsafePartsOf(l: Traversal) -> Lens:  #191 (line in Coconut source)
    """
    unsafePartsOf :: Traversal s t a b -> Lens s t [a] [b]
    -- partsOf, but it has to be set to a list of at least the same length
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(lens)(_coconut_partial(toListOf, l), _coconut_partial(_refill_all, l))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafePartsOf)  #191 (line in Coconut source)


partsOf_ = partsOf  #199 (line in Coconut source)
unsafePartsOf_ = unsafePartsOf  #200 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def _iparts(l: IndexedTraversal, k: _coconut.typing.Callable[[T.Any, T.Any], T.Any], s: T.Any) -> T.Any:  #203 (line in Coconut source)
    _coconut_where_pairs_0 = list(foci_from(l, (), s))  #205 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(_coconut_partial(refill, l, s), k([i for i, _ in _coconut_where_pairs_0], [x for _, x in _coconut_where_pairs_0]))  #204 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_iparts)  #203 (line in Coconut source)


def ipartsOf(l: IndexedTraversal) -> IndexedTraversal:  #208 (line in Coconut source)
    """
    ipartsOf :: IndexedTraversal i s t a a -> IndexedLens [i] s t [a] [a]
    """  #211 (line in Coconut source)
    return _coconut_partial(withIndices, _coconut_partial(_iparts, l))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ipartsOf)  #208 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def _with_hole(l: Traversal, s: T.Any, xs: T.List[T.Any], i: int, new: T.Any) -> T.Any:  #215 (line in Coconut source)
    return _coconut_tail_call_of(refill)(l, s, [*xs[:i], new, *xs[i + 1:]])  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_hole)  #215 (line in Coconut source)


def holesOf(l: Traversal, s: T.Any) -> T.List[Store[T.Any, T.Any]]:  #219 (line in Coconut source)
    """
    holesOf :: Traversal s t a a -> s -> [Store a t]
    -- for each focus of l, a Store of it that rebuilds s with just that one
    --  changed: [peek(0, hole) for hole in holesOf(traversed, [1, 2])]
    --  == [[0, 2], [1, 0]]
    """  #225 (line in Coconut source)
    xs = toListOf(l, s)  #226 (line in Coconut source)
    return [Store(_coconut_partial(_with_hole, l, s, xs, i), x) for i, x in enumerate(xs)]  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(holesOf)  #219 (line in Coconut source)


holes1Of = holesOf  #230 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def _at_end(choose: _coconut.typing.Callable[..., T.Any], k: _coconut.typing.Callable[[T.Any, T.Any], T.Any], s: _Mapping[T.Any, T.Any]) -> T.Any:  #233 (line in Coconut source)
    if not s:  #234 (line in Coconut source)
        return _coconut_tail_call_of(pure)(s)  #235 (line in Coconut source)
    key: T.Any = choose(s)  #236 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda x: type(s)({**s, key: x}), k(key, s[key]))  # type: ignore  #237 (line in Coconut source)


#: traverseMin :: TraverseMin k m => IndexedTraversal' k (m v) v
#: -- the value of a mapping's smallest key
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at_end)  #233 (line in Coconut source)


traverseMin: IndexedTraversal = _coconut_partial(withIndices, _coconut_partial(_at_end, min))  #242 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #242 (line in Coconut source)

#: traverseMax :: TraverseMax k m => IndexedTraversal' k (m v) v
#: -- the value of a mapping's largest key
traverseMax: IndexedTraversal = _coconut_partial(withIndices, _coconut_partial(_at_end, max))  #246 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #246 (line in Coconut source)


# Using traversals:


@_coconut_tco  #252 (line in Coconut source)
def traverseOf(l: Traversal, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #252 (line in Coconut source)
    """
    traverseOf :: Applicative f => Traversal s t a b -> (a -> f b) -> s -> f t
    (%%~) = traverseOf
    -- runs an effectful function on every focus
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(applied)(l, func, s)  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseOf)  #252 (line in Coconut source)


mapMOf = traverseOf  #261 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def forOf(l: Traversal, s: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #264 (line in Coconut source)
    """
    forOf :: Applicative f => Traversal s t a b -> s -> (a -> f b) -> f t
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(applied)(l, func, s)  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forOf)  #264 (line in Coconut source)


forMOf = forOf  #271 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def sequenceAOf(l: Traversal, s: T.Any) -> T.Any:  #274 (line in Coconut source)
    """
    sequenceAOf :: Applicative f => Traversal s t (f b) b -> s -> f t
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(applied)(l, ident, s)  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceAOf)  #274 (line in Coconut source)


sequenceOf = sequenceAOf  #281 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def itraverseOf(l: IndexedTraversal, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], s: T.Any) -> T.Any:  #284 (line in Coconut source)
    """
    itraverseOf :: Applicative f => IndexedTraversal i s t a b -> (i -> a -> f b) -> s -> f t
    (%%@~) = itraverseOf
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(applied)(l, Indexed(func), s)  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(itraverseOf)  #284 (line in Coconut source)


imapMOf = itraverseOf  #292 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def iforOf(l: IndexedTraversal, s: T.Any, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #295 (line in Coconut source)
    """
    iforOf :: Applicative f => IndexedTraversal i s t a b -> s -> (i -> a -> f b) -> f t
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of(itraverseOf)(l, func, s)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iforOf)  #295 (line in Coconut source)


iforMOf = iforOf  #302 (line in Coconut source)


def transposeOf(l: Traversal, s: T.Any) -> T.List[T.Any]:  #305 (line in Coconut source)
    """
    transposeOf :: Traversal s t [a] a -> s -> [t]
    -- transposeOf(traversed, [[1, 2], [3, 4]]) == [[1, 3], [2, 4]]
    """  #309 (line in Coconut source)
    return list(applied(l, ZipList, s).getZipList)  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transposeOf)  #305 (line in Coconut source)


def mapAccumLOf(l: Traversal, func: _coconut.typing.Callable[[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], init: T.Any, s: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #313 (line in Coconut source)
    """
    mapAccumLOf :: Traversal s t a b -> (acc -> a -> (acc, b)) -> acc -> s -> (acc, t)
    -- updates the foci from left to right, passing along an accumulator
    """  #317 (line in Coconut source)
    _coconut_where_acc_0, _coconut_where_new_0 = mapAccumL(func, init, toListOf(l, s))  #319 (line in Coconut source)


    return (_coconut_where_acc_0, refill(l, s, _coconut_where_new_0))  #318 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumLOf)  #313 (line in Coconut source)


def mapAccumROf(l: Traversal, func: _coconut.typing.Callable[[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], init: T.Any, s: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #322 (line in Coconut source)
    """
    mapAccumROf :: Traversal s t a b -> (acc -> a -> (acc, b)) -> acc -> s -> (acc, t)
    """  #325 (line in Coconut source)
    _coconut_where_acc_1, _coconut_where_new_1 = mapAccumR(func, init, toListOf(l, s))  #327 (line in Coconut source)


    return (_coconut_where_acc_1, refill(l, s, _coconut_where_new_1))  #326 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumROf)  #322 (line in Coconut source)


def imapAccumLOf(l: IndexedTraversal, func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], init: T.Any, s: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #330 (line in Coconut source)
    """
    imapAccumLOf :: IndexedTraversal i s t a b -> (i -> acc -> a -> (acc, b)) -> acc -> s -> (acc, t)
    """  #333 (line in Coconut source)
    if TYPE_CHECKING:  #334 (line in Coconut source)
        _coconut_lambda_0 = (lambda z, _coconut_lambda_arg_1: ([(func(i, z, x)) for [i, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #334 (line in Coconut source)
    else:  #334 (line in Coconut source)
        @_coconut_tco  #334 (line in Coconut source)
        @_coconut_match_params('2 z, _coconut_match_arg_1')  #334 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #334 (line in Coconut source)
            _coconut_match_check_0 = False  #334 (line in Coconut source)
            if TYPE_CHECKING:  #334 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_sentinel  #334 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #334 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #334 (line in Coconut source)
                z = _coconut_sentinel  #334 (line in Coconut source)
                i = _coconut_sentinel  #334 (line in Coconut source)
                x = _coconut_sentinel  #334 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #334 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #334 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("z" not in _coconut_match_kwargs):  #334 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_match_args[0]  #334 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #334 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #334 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_0[0]  #334 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0[1]  #334 (line in Coconut source)
                    if not _coconut_match_kwargs:  #334 (line in Coconut source)
                        _coconut_match_check_0 = True  #334 (line in Coconut source)
            if _coconut_match_check_0:  #334 (line in Coconut source)
                z = _coconut_match_set_name_z  #334 (line in Coconut source)
                i = _coconut_match_set_name_i  #334 (line in Coconut source)
                x = _coconut_match_set_name_x  #334 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #334 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'acc, new = mapAccumL((def (z, (i, x)) => func(i, z, x)), init, list(foci_from(l, (), s)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #334 (line in Coconut source)
            if _coconut_match_check_0 is False:  #334 (line in Coconut source)
                raise _coconut_FunctionMatchError('acc, new = mapAccumL((def (z, (i, x)) => func(i, z, x)), init, list(foci_from(l, (), s)))', _coconut_match_args)  #334 (line in Coconut source)
            return _coconut_tail_call_of(func)(i, z, x)  #334 (line in Coconut source)

    _coconut_where_acc_2, _coconut_where_new_2 = mapAccumL((((lambda z, _coconut_lambda_arg_1: ([(func(i, z, x)) for [i, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), init, list(foci_from(l, (), s)))  #335 (line in Coconut source)


    return (_coconut_where_acc_2, refill(l, s, _coconut_where_new_2))  #334 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapAccumLOf)  #330 (line in Coconut source)


def imapAccumROf(l: IndexedTraversal, func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], init: T.Any, s: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #338 (line in Coconut source)
    """
    imapAccumROf :: IndexedTraversal i s t a b -> (i -> acc -> a -> (acc, b)) -> acc -> s -> (acc, t)
    """  #341 (line in Coconut source)
    if TYPE_CHECKING:  #342 (line in Coconut source)
        _coconut_lambda_1 = (lambda z, _coconut_lambda_arg_1: ([(func(i, z, x)) for [i, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #342 (line in Coconut source)
    else:  #342 (line in Coconut source)
        @_coconut_tco  #342 (line in Coconut source)
        @_coconut_match_params('2 z, _coconut_match_arg_1')  #342 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #342 (line in Coconut source)
            _coconut_match_check_1 = False  #342 (line in Coconut source)
            if TYPE_CHECKING:  #342 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_sentinel  #342 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #342 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #342 (line in Coconut source)
                z = _coconut_sentinel  #342 (line in Coconut source)
                i = _coconut_sentinel  #342 (line in Coconut source)
                x = _coconut_sentinel  #342 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #342 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #342 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("z" not in _coconut_match_kwargs):  #342 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_match_args[0]  #342 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #342 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #342 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_1[0]  #342 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[1]  #342 (line in Coconut source)
                    if not _coconut_match_kwargs:  #342 (line in Coconut source)
                        _coconut_match_check_1 = True  #342 (line in Coconut source)
            if _coconut_match_check_1:  #342 (line in Coconut source)
                z = _coconut_match_set_name_z  #342 (line in Coconut source)
                i = _coconut_match_set_name_i  #342 (line in Coconut source)
                x = _coconut_match_set_name_x  #342 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #342 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'acc, new = mapAccumR((def (z, (i, x)) => func(i, z, x)), init, list(foci_from(l, (), s)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #342 (line in Coconut source)
            if _coconut_match_check_1 is False:  #342 (line in Coconut source)
                raise _coconut_FunctionMatchError('acc, new = mapAccumR((def (z, (i, x)) => func(i, z, x)), init, list(foci_from(l, (), s)))', _coconut_match_args)  #342 (line in Coconut source)
            return _coconut_tail_call_of(func)(i, z, x)  #342 (line in Coconut source)

    _coconut_where_acc_3, _coconut_where_new_3 = mapAccumR((((lambda z, _coconut_lambda_arg_1: ([(func(i, z, x)) for [i, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), init, list(foci_from(l, (), s)))  #343 (line in Coconut source)


    return (_coconut_where_acc_3, refill(l, s, _coconut_where_new_3))  #342 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapAccumROf)  #338 (line in Coconut source)


@_coconut_tco  #346 (line in Coconut source)
def scanl1Of(l: Traversal, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], s: T.Any) -> T.Any:  #346 (line in Coconut source)
    """
    scanl1Of :: Traversal s t a a -> (a -> a -> a) -> s -> t
    """  #349 (line in Coconut source)
    return _coconut_tail_call_of(refill)(l, s, scan(func, toListOf(l, s)))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl1Of)  #346 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def scanr1Of(l: Traversal, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], s: T.Any) -> T.Any:  #353 (line in Coconut source)
    """
    scanr1Of :: Traversal s t a a -> (a -> a -> a) -> s -> t
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(refill)(l, s, list(scan(lambda acc, x: func(x, acc), toListOf(l, s)[::-1]))[::-1])  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1Of)  #353 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def failover(l: Traversal, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> Maybe[T.Any]:  #360 (line in Coconut source)
    """
    failover :: Alternative m => Traversal s t a b -> (a -> b) -> s -> m t
    -- over, but Nothing if there are no foci
    """  #364 (line in Coconut source)
    if has(l, s):  #365 (line in Coconut source)
        return _coconut_tail_call_of(Just)(over(l, func, s))  #365 (line in Coconut source)
    return nothing  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failover)  #360 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def ifailover(l: IndexedTraversal, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], s: T.Any) -> Maybe[T.Any]:  #368 (line in Coconut source)
    """
    ifailover :: Alternative m => IndexedTraversal i s t a b -> (i -> a -> b) -> s -> m t
    """  #371 (line in Coconut source)
    if has(l, s):  #372 (line in Coconut source)
        return _coconut_tail_call_of(Just)(iover(l, func, s))  #372 (line in Coconut source)
    return nothing  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifailover)  #368 (line in Coconut source)


cloneTraversal = ident  #375 (line in Coconut source)
cloneIndexedTraversal = ident  #376 (line in Coconut source)
cloneIndexPreservingTraversal = ident  #377 (line in Coconut source)
confusing = ident  #378 (line in Coconut source)


__all__ = [  #381 (line in Coconut source)
    "traversal",  #382 (line in Coconut source)
    "traversed",  #383 (line in Coconut source)
    "traversed64",  #384 (line in Coconut source)
    "indexing",  #385 (line in Coconut source)
    "indexing64",  #386 (line in Coconut source)
    "both",  #387 (line in Coconut source)
    "both1",  #388 (line in Coconut source)
    "beside",  #389 (line in Coconut source)
    "ignored",  #390 (line in Coconut source)
    "failing",  #391 (line in Coconut source)
    "deepOf",  #392 (line in Coconut source)
    "taking",  #393 (line in Coconut source)
    "dropping",  #394 (line in Coconut source)
    "elementsOf",  #395 (line in Coconut source)
    "elements",  #396 (line in Coconut source)
    "elementOf",  #397 (line in Coconut source)
    "element",  #398 (line in Coconut source)
    "singular",  #399 (line in Coconut source)
    "unsafeSingular",  #400 (line in Coconut source)
    "partsOf",  #401 (line in Coconut source)
    "unsafePartsOf",  #402 (line in Coconut source)
    "partsOf_",  #403 (line in Coconut source)
    "unsafePartsOf_",  #404 (line in Coconut source)
    "ipartsOf",  #405 (line in Coconut source)
    "holesOf",  #406 (line in Coconut source)
    "holes1Of",  #407 (line in Coconut source)
    "traverseMin",  #408 (line in Coconut source)
    "traverseMax",  #409 (line in Coconut source)
    "traverseOf",  #410 (line in Coconut source)
    "mapMOf",  #411 (line in Coconut source)
    "forOf",  #412 (line in Coconut source)
    "forMOf",  #413 (line in Coconut source)
    "sequenceAOf",  #414 (line in Coconut source)
    "sequenceOf",  #415 (line in Coconut source)
    "itraverseOf",  #416 (line in Coconut source)
    "imapMOf",  #417 (line in Coconut source)
    "iforOf",  #418 (line in Coconut source)
    "iforMOf",  #419 (line in Coconut source)
    "transposeOf",  #420 (line in Coconut source)
    "mapAccumLOf",  #421 (line in Coconut source)
    "mapAccumROf",  #422 (line in Coconut source)
    "imapAccumLOf",  #423 (line in Coconut source)
    "imapAccumROf",  #424 (line in Coconut source)
    "scanl1Of",  #425 (line in Coconut source)
    "scanr1Of",  #426 (line in Coconut source)
    "failover",  #427 (line in Coconut source)
    "ifailover",  #428 (line in Coconut source)
    "cloneTraversal",  #429 (line in Coconut source)
    "cloneIndexedTraversal",  #430 (line in Coconut source)
    "cloneIndexPreservingTraversal",  #431 (line in Coconut source)
    "confusing"]  #432 (line in Coconut source)
