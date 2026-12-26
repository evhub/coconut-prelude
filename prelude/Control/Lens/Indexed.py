#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb8bb35e7

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Control/Lens/Indexed.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Lens.Indexed: optics that know where their foci are.

    {"a": 1, "b": 2} ^@.. itraversed == [("a", 1), ("b", 2)]
    [5, 6, 7] |> itraversed %@~ ((i, x) => i * x) == [0, 6, 14]

An optic without indices keeps the ones of the optic outside it, so
itraversed .. _1 focuses on the first half of each pair by key. When both
have them, .. keeps only the inner one's; compose with <. to keep the
outer one's, or with <.> for a pair of both.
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.classes import fmap  #15 (line in Coconut source)
from prelude.base.classes import pure  #15 (line in Coconut source)
from prelude.Control.Lens.Internal import Indexed  #16 (line in Coconut source)
from prelude.Control.Lens.Internal import run_at  #16 (line in Coconut source)
from prelude.Control.Lens.Internal import withIndices  #16 (line in Coconut source)
from prelude.Control.Lens.Internal import phantom  #16 (line in Coconut source)
from prelude.Control.Lens.Traversal import indexing  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Control.Lens.Traversal import indexing64  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Control.Lens.Type import Optic  #18 (line in Coconut source)
from prelude.Control.Lens.Type import IndexedTraversal  #18 (line in Coconut source)
from prelude.Control.Lens.Type import IndexedGetter  #18 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import itoList  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import ifoldMap  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import ifoldMap_  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import ifoldr  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import ifoldl  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import ifoldr_  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import ifoldl_  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import itraverse_  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import ifor_  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import imapM_  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import iforM_  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import iconcatMap  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import iany  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import iall  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import inone  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import ifind  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import ifoldrM  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import ifoldlM  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.Functor.WithIndex import imap  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Data.Traversable.WithIndex import itraverse  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.Traversable.WithIndex import ifor  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.Traversable.WithIndex import imapM  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.Traversable.WithIndex import iforM  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.Traversable.WithIndex import imapAccumL  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.Traversable.WithIndex import imapAccumR  # NOQA (re-exported)  #40 (line in Coconut source)


#: itraversed :: TraversableWithIndex i t => IndexedTraversal i (t a) (t b) a b
#: -- every element of any Traversable by its index: a mapping's key, an
#: --  Array's index, a path in a Tree, or otherwise a position
itraversed: IndexedTraversal = _coconut_partial(withIndices, itraverse)  #46 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #46 (line in Coconut source)

#: selfIndex :: IndexedGetter a a b
#: -- a value as its own index
selfIndex: IndexedGetter = _coconut_lambda_partial(withIndices, lambda k, s: phantom(k(s, s)))  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)


def icompose(combine: _coconut.typing.Callable[[T.Any, T.Any], T.Any], l: Optic, r: Optic) -> Optic:  #53 (line in Coconut source)
    """
    icompose :: (i -> j -> p) -> IndexedTraversal i s t a b -> IndexedTraversal j a b c d -> IndexedTraversal p s t c d
    -- l .. r with the indices of both, combined
    """  #57 (line in Coconut source)
    return lambda k: l(  #58 (line in Coconut source)
        Indexed(  #59 (line in Coconut source)
            lambda i, s: run_at(r(Indexed(lambda j, x: run_at(k, combine(i, j), x))), i, s)))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(icompose)  #53 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def indexBy(l: Optic, r: Optic) -> Optic:  #65 (line in Coconut source)
    """
    (<.) :: IndexedTraversal i s t a b -> Traversal a b c d -> IndexedTraversal i s t c d
    -- l .. r with the indices of l, even if r has its own
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(icompose)(lambda i, _: i, l, r)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indexBy)  #65 (line in Coconut source)


def reindexed(func: _coconut.typing.Callable[[T.Any], T.Any], l: Optic) -> Optic:  #73 (line in Coconut source)
    """
    reindexed :: (i -> j) -> IndexedTraversal i s t a b -> IndexedTraversal j s t a b
    """  #76 (line in Coconut source)
    return lambda k: l(Indexed(lambda i, x: run_at(k, func(i), x)))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reindexed)  #73 (line in Coconut source)


def indices(pred: _coconut.typing.Callable[[T.Any], bool]) -> IndexedTraversal:  #80 (line in Coconut source)
    """
    indices :: (i -> Bool) -> IndexedTraversal' i a a
    -- only the foci whose indices satisfy pred: itraversed .. indices(str.isupper)
    """  #84 (line in Coconut source)
    return lambda k: Indexed(lambda i, x: run_at(k, i, x) if pred(i) else pure(x))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indices)  #80 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def index(i: T.Any) -> IndexedTraversal:  #88 (line in Coconut source)
    """
    index :: Eq i => i -> IndexedTraversal' i a a
    -- only the foci with this index
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(indices)((_coconut_complex_partial(_coconut.operator.eq, {1: i}, 2, ())))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #88 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def withIndex(k: T.Any) -> Indexed:  #96 (line in Coconut source)
    """
    withIndex :: IndexedLens i s t (i, s) (j, t)
    -- each focus paired with its index: xs ^.. itraversed .. withIndex
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(Indexed)(lambda i, x: (fmap)(_coconut.operator.itemgetter((1)), run_at(k, i, (i, x))))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withIndex)  #96 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def asIndex(k: T.Any) -> Indexed:  #104 (line in Coconut source)
    """
    asIndex :: IndexedGetter i s i
    -- the index of each focus, instead of the focus: xs ^.. itraversed .. asIndex
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(Indexed)(lambda i, _: phantom(run_at(k, i, i)))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asIndex)  #104 (line in Coconut source)


__all__ = [  #112 (line in Coconut source)
    "indexing",  #113 (line in Coconut source)
    "indexing64",  #114 (line in Coconut source)
    "imap",  #115 (line in Coconut source)
    "itraverse",  #116 (line in Coconut source)
    "ifor",  #117 (line in Coconut source)
    "imapM",  #118 (line in Coconut source)
    "iforM",  #119 (line in Coconut source)
    "imapAccumL",  #120 (line in Coconut source)
    "imapAccumR",  #121 (line in Coconut source)
    "itoList",  #122 (line in Coconut source)
    "ifoldMap",  #123 (line in Coconut source)
    "ifoldMap_",  #124 (line in Coconut source)
    "ifoldr",  #125 (line in Coconut source)
    "ifoldl",  #126 (line in Coconut source)
    "ifoldr_",  #127 (line in Coconut source)
    "ifoldl_",  #128 (line in Coconut source)
    "itraverse_",  #129 (line in Coconut source)
    "ifor_",  #130 (line in Coconut source)
    "imapM_",  #131 (line in Coconut source)
    "iforM_",  #132 (line in Coconut source)
    "iconcatMap",  #133 (line in Coconut source)
    "iany",  #134 (line in Coconut source)
    "iall",  #135 (line in Coconut source)
    "inone",  #136 (line in Coconut source)
    "ifind",  #137 (line in Coconut source)
    "ifoldrM",  #138 (line in Coconut source)
    "ifoldlM",  #139 (line in Coconut source)
    "itraversed",  #140 (line in Coconut source)
    "selfIndex",  #141 (line in Coconut source)
    "icompose",  #142 (line in Coconut source)
    "indexBy",  #143 (line in Coconut source)
    "reindexed",  #144 (line in Coconut source)
    "indices",  #145 (line in Coconut source)
    "index",  #146 (line in Coconut source)
    "withIndex",  #147 (line in Coconut source)
    "asIndex"]  #148 (line in Coconut source)
