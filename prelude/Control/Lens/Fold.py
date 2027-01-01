#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x355b27db

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Control/Lens/Fold.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Lens.Fold: reading any number of foci.

Folds are lazy, so preview, anyOf, and so on stop as soon as they know the
answer, and a Fold can be infinite:

    1 ^.. taking(5, iterated((.*2))) == [1, 2, 4, 8, 16]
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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
import functools as _functools  #11 (line in Coconut source)

from prelude.base.classes import fmap  #13 (line in Coconut source)
from prelude.base.classes import pure  #13 (line in Coconut source)
from prelude.base.classes import bind  #13 (line in Coconut source)
from prelude.base.classes import mappend  #13 (line in Coconut source)
from prelude.base.classes import mempty  #13 (line in Coconut source)
from prelude.base.classes import alt  #13 (line in Coconut source)
from prelude.base.classes import empty  #13 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.base.types import Ordering  #14 (line in Coconut source)
from prelude.base.enum import fromEnum  #15 (line in Coconut source)
from prelude.base.foldable import toList  #16 (line in Coconut source)
from prelude.base.foldable import traverse_  #16 (line in Coconut source)
from prelude.base.foldable import mapM_  #16 (line in Coconut source)
from prelude.base.foldable import foldrM  #16 (line in Coconut source)
from prelude.base.foldable import foldlM  #16 (line in Coconut source)
from prelude.Control.Applicative.Backwards import Backwards  #17 (line in Coconut source)
from prelude.Control.Applicative.Backwards import forwards  #17 (line in Coconut source)
from prelude.Control.Lens.Internal import Indexed  #18 (line in Coconut source)
from prelude.Control.Lens.Internal import run_at  #18 (line in Coconut source)
from prelude.Control.Lens.Internal import applied  #18 (line in Coconut source)
from prelude.Control.Lens.Internal import plain  #18 (line in Coconut source)
from prelude.Control.Lens.Internal import withIndices  #18 (line in Coconut source)
from prelude.Control.Lens.Internal import phantom  #18 (line in Coconut source)
from prelude.Control.Lens.Internal import in_sequence  #18 (line in Coconut source)
from prelude.Control.Lens.Internal import onFoci  #18 (line in Coconut source)
from prelude.Control.Lens.Internal import foci  #18 (line in Coconut source)
from prelude.Control.Lens.Internal import foci_from  #18 (line in Coconut source)
from prelude.Control.Lens.Type import Fold  #30 (line in Coconut source)
from prelude.Control.Lens.Type import Traversal  #30 (line in Coconut source)
from prelude.Control.Lens.Type import IndexedFold  #30 (line in Coconut source)
from prelude.Control.Lens.Type import IndexedTraversal  #30 (line in Coconut source)
from prelude.Control.Monad.State.Class import gets  #31 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import itoList  #32 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #33 (line in Coconut source)


# Making folds:


@_coconut_tco  #39 (line in Coconut source)
def _elements(xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #39 (line in Coconut source)
    if (isinstance)(xs, T.Iterator):  #39 (line in Coconut source)
        return xs  #39 (line in Coconut source)
    return _coconut_tail_call_of(toList)(xs)  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_elements)  #39 (line in Coconut source)


def folding(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Fold:  #42 (line in Coconut source)
    """
    folding :: Foldable f => (s -> f a) -> Fold s a
    -- "a b" ^.. folding(str.split) == ["a", "b"]
    """  #46 (line in Coconut source)
    return _coconut_lambda_partial(plain, lambda k, s: phantom(in_sequence(map(k, _elements(func(s))))))  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(folding)  #42 (line in Coconut source)


def ifolding(func: _coconut.typing.Callable[[T.Any], T.Any]) -> IndexedFold:  #50 (line in Coconut source)
    """
    ifolding :: Foldable f => (s -> f (i, a)) -> IndexedFold i s a
    """  #53 (line in Coconut source)
    return _coconut_lambda_partial(withIndices, lambda k, s: phantom(in_sequence(starmap(k, _elements(func(s))))))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifolding)  #50 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def foldring(fold_right: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any, T.Any], T.Any], T.Any, T.Any], T.Any]) -> Fold:  #57 (line in Coconut source)
    """
    foldring :: ((a -> b -> b) -> b -> s -> b) -> Fold s a
    -- a Fold from a function like foldr
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(folding)(lambda s: fold_right(lambda x, xs: _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: [x,], _coconut_eager_thunk(lambda: xs)))), (), s))  #62 (line in Coconut source)


#: folded :: Foldable f => IndexedFold Int (f a) a
#: -- the elements of anything Foldable, by position (lazily, for an iterator)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldring)  #57 (line in Coconut source)


folded: IndexedFold = ifolding(_coconut_forward_compose(_elements, enumerate))  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)

#: ifolded :: FoldableWithIndex i f => IndexedFold i (f a) a
#: -- the elements of anything Foldable, by index (so by key, for a mapping)
ifolded: IndexedFold = ifolding(itoList)  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def unfolded(func: _coconut.typing.Callable[[T.Any], Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]]) -> Fold:  #74 (line in Coconut source)
    """
    unfolded :: (b -> Maybe (a, b)) -> Fold b a
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(folding)(  #78 (line in Coconut source)
            lambda s:  #80 (line in Coconut source)
        (iter)(  #81 (line in Coconut source)
        unfold(  #79 (line in Coconut source)
            lambda state: ((lambda m: m.x if (isinstance)(m, Just) else None))(func(state)), s)))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfolded)  #74 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def iterated(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Fold:  #85 (line in Coconut source)
    """
    iterated :: (a -> a) -> Fold1 a a
    -- x, func(x), func(func(x)), and so on forever
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(folding)(lambda s: (iter)(iterate(func, s)))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterated)  #85 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def repeated(k: T.Any) -> T.Any:  #93 (line in Coconut source)
    """
    repeated :: Fold1 a a
    -- its input, forever
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(iterated(ident))(k)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeated)  #93 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def replicated(n: int) -> Fold:  #101 (line in Coconut source)
    """
    replicated :: Int -> Fold a a
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(folding)(lambda s: (s,) * n)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicated)  #101 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def cycled(l: Fold) -> Fold:  #108 (line in Coconut source)
    """
    cycled :: Fold1 s a -> Fold1 s a
    -- the foci of l, over and over
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(folding)(lambda s: (iter)((cycle)(list(foci(l, s)))))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cycled)  #108 (line in Coconut source)


def filtered(pred: _coconut.typing.Callable[[T.Any], bool]) -> Traversal:  #116 (line in Coconut source)
    """
    filtered :: (a -> Bool) -> Traversal' a a
    -- focuses on its input only if it satisfies pred (use after a traversal)
    """  #120 (line in Coconut source)
    return _coconut_lambda_partial(plain, lambda k, x: k(x) if pred(x) else pure(x))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filtered)  #116 (line in Coconut source)


def filteredBy(l: Fold) -> IndexedTraversal:  #124 (line in Coconut source)
    """
    filteredBy :: Fold a i -> IndexedTraversal' i a a
    -- focuses on its input only if l has a focus in it, which is the index
    """  #128 (line in Coconut source)
    return _coconut_lambda_partial(withIndices,  #129 (line in Coconut source)
        lambda k, x: ((lambda m: k(m.x, x) if (isinstance)(m, Just) else pure(x)))(preview(l, x)))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filteredBy)  #124 (line in Coconut source)


def backwards(l: Traversal) -> Traversal:  #134 (line in Coconut source)
    """
    backwards :: Traversal s t a b -> Traversal s t a b
    -- the foci from last to first (for a Traversal, only the effects are reversed)
    """  #138 (line in Coconut source)
    return _coconut_lambda_partial(plain, lambda k, s: forwards(applied(l, _coconut_base_compose(k, (Backwards, 0, False)), s)))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(backwards)  #134 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def takingWhile(pred: _coconut.typing.Callable[[T.Any], bool], l: Traversal) -> Traversal:  #142 (line in Coconut source)
    """
    takingWhile :: (a -> Bool) -> Traversal s t a a -> Traversal s t a a
    -- the foci of l up to the first that doesn't satisfy pred
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(itakingWhile)(lambda _, x: pred(x), l)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takingWhile)  #142 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def droppingWhile(pred: _coconut.typing.Callable[[T.Any], bool], l: Traversal) -> Traversal:  #150 (line in Coconut source)
    """
    droppingWhile :: (a -> Bool) -> Traversal s t a a -> Traversal s t a a
    -- the foci of l from the first that doesn't satisfy pred
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(idroppingWhile)(lambda _, x: pred(x), l)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(droppingWhile)  #150 (line in Coconut source)


def itakingWhile(pred: _coconut.typing.Callable[[T.Any, T.Any], bool], l: IndexedTraversal) -> IndexedTraversal:  #158 (line in Coconut source)
    """
    itakingWhile :: (i -> a -> Bool) -> IndexedTraversal i s t a a -> IndexedTraversal i s t a a
    """  #161 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #162 (line in Coconut source)
        if TYPE_CHECKING:  #162 (line in Coconut source)
            k = xs = _coconut.typing.cast(_coconut.typing.Any, None)  #162 (line in Coconut source)
        else:  #162 (line in Coconut source)
            try: k = _coconut_lambda_locals_0['k'] if 'k' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #162 (line in Coconut source)
            except _coconut.NameError: pass  #162 (line in Coconut source)
            try: xs = _coconut_lambda_locals_0['xs'] if 'xs' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #162 (line in Coconut source)
            except _coconut.NameError: pass  #162 (line in Coconut source)
        @_coconut_tco  #162 (line in Coconut source)
        def _coconut_lambda_0(ix: T.Any):  #162 (line in Coconut source)
            return _coconut_tail_call_of(pred)(*ix)  #162 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"T": lambda: T})  #162 (line in Coconut source)




        return _coconut_lambda_0  #162 (line in Coconut source)
    return _coconut_lambda_partial(onFoci, l, lambda k, xs: (starmap)(k, (takewhile)(_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: k, lambda: xs, ))), xs)))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(itakingWhile)  #158 (line in Coconut source)


def _drop_while(  #165 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any, T.Any], bool],  #166 (line in Coconut source)
    k: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #167 (line in Coconut source)
    xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> _coconut.typing.Iterable[T.Any]:  #168 (line in Coconut source)
    # (whether we're still dropping, after each focus)
    _coconut_where_shared_0 = reiterable(xs)  #174 (line in Coconut source)
    _coconut_where_dropping_0 = _coconut_iter_getitem(scan(lambda drop, ix: drop and pred(*ix), _coconut_where_shared_0, True), _coconut.slice(1, None))  #175 (line in Coconut source)


    return (starmap)(  #171 (line in Coconut source)
        lambda drop, ix: pure(ix[1]) if drop else k(*ix),  #172 (line in Coconut source)
        zip(_coconut_where_dropping_0, _coconut_where_shared_0))  #171 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drop_while)  #165 (line in Coconut source)


def idroppingWhile(  #178 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any, T.Any], bool],  #179 (line in Coconut source)
    l: IndexedTraversal  #180 (line in Coconut source)
    ) -> IndexedTraversal:  #181 (line in Coconut source)
    """
    idroppingWhile :: (i -> a -> Bool) -> IndexedTraversal i s t a a -> IndexedTraversal i s t a a
    """  #184 (line in Coconut source)
    return _coconut_partial(onFoci, l, _coconut_partial(_drop_while, pred))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(idroppingWhile)  #178 (line in Coconut source)


def ifiltered(pred: _coconut.typing.Callable[[T.Any, T.Any], bool]) -> IndexedTraversal:  #188 (line in Coconut source)
    """
    ifiltered :: (i -> a -> Bool) -> IndexedTraversal' i a a
    -- filtered with the index of the optic before it: itraversed .. ifiltered(...)
    """  #192 (line in Coconut source)
    return lambda k: Indexed(lambda i, x: run_at(k, i, x) if pred(i, x) else pure(x))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifiltered)  #188 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def _split_by(  #196 (line in Coconut source)
    split: _coconut.typing.Callable[[str], T.List[str]],  #197 (line in Coconut source)
    sep: str,  #198 (line in Coconut source)
    k: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #199 (line in Coconut source)
    s: str  #200 (line in Coconut source)
    ) -> T.Any:  #201 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(sep.join, in_sequence(starmap(k, enumerate(split(s)))))  #202 (line in Coconut source)


#: lined :: IndexedTraversal' Int String String
#: -- the lines of a str
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_by)  #196 (line in Coconut source)


lined: IndexedTraversal = _coconut_partial(withIndices, _coconut_partial(_split_by, str.splitlines, "\n"))  #207 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #207 (line in Coconut source)

#: worded :: IndexedTraversal' Int String String
#: -- the words of a str (setting them puts one space between each)
worded: IndexedTraversal = _coconut_partial(withIndices, _coconut_partial(_split_by, str.split, " "))  #211 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #211 (line in Coconut source)


# Using folds:


def toListOf(l: Fold, s: T.Any) -> T.List[T.Any]:  #217 (line in Coconut source)
    """
    toListOf :: Fold s a -> s -> [a]
    (^..) = flip toListOf
    """  #221 (line in Coconut source)
    return list(foci(l, s))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toListOf)  #217 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def toNonEmptyOf(l: Fold, s: T.Any) -> NonEmpty:  #225 (line in Coconut source)
    """
    toNonEmptyOf :: Fold1 s a -> s -> NonEmpty a
    """  #228 (line in Coconut source)
    _coconut_match_to_0 = toListOf(l, s)  #229 (line in Coconut source)
    _coconut_match_check_0 = False  #229 (line in Coconut source)
    if TYPE_CHECKING:  #229 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_match_to_0,)))  #229 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #229 (line in Coconut source)
        _coconut_match_set_name_xs = _coconut.unmatched  #229 (line in Coconut source)
        _coconut_where_x_0 = _coconut.unmatched  #229 (line in Coconut source)
        _coconut_where_xs_0 = _coconut.unmatched  #229 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_to_0) >= 1):  #229 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_to_0[0]  #229 (line in Coconut source)
        _coconut_match_temp_0 = _coconut.list(_coconut_match_to_0)[1:]  #229 (line in Coconut source)
        _coconut_match_set_name_xs = _coconut_match_temp_0  #229 (line in Coconut source)
        _coconut_match_check_0 = True  #229 (line in Coconut source)
    if _coconut_match_check_0:  #229 (line in Coconut source)
        _coconut_where_x_0 = _coconut_match_set_name_x  #229 (line in Coconut source)
        _coconut_where_xs_0 = _coconut_match_set_name_xs  #229 (line in Coconut source)
    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_match_to_0, _coconut.str_like_types)):  #229 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'[x] + xs = toListOf(l, s)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #229 (line in Coconut source)
    if _coconut_match_check_0 is False:  #229 (line in Coconut source)
        raise _coconut_MatchError('[x] + xs = toListOf(l, s)', _coconut_match_to_0)  #229 (line in Coconut source)



    return _coconut_tail_call_of(NonEmpty)(_coconut_where_x_0, _coconut_where_xs_0)  #229 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toNonEmptyOf)  #225 (line in Coconut source)


def foldMapOf(l: Fold, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #233 (line in Coconut source)
    """
    foldMapOf :: Monoid m => Fold s a -> (a -> m) -> s -> m
    """  #236 (line in Coconut source)
    return (  #237 (line in Coconut source)
        (reduce)(mappend,  #240 (line in Coconut source)
        (map)(func,  #239 (line in Coconut source)
        foci(l, s))  #238 (line in Coconut source)
        , mempty))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMapOf)  #233 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def foldOf(l: Fold, s: T.Any) -> T.Any:  #244 (line in Coconut source)
    """
    foldOf :: Monoid a => Fold s a -> s -> a
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(foldMapOf)(l, ident, s)  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldOf)  #244 (line in Coconut source)


def foldrOf(l: Fold, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], init: T.Any, s: T.Any) -> T.Any:  #251 (line in Coconut source)
    """
    foldrOf :: Fold s a -> (a -> r -> r) -> r -> s -> r
    """  #254 (line in Coconut source)
    return reduce(lambda acc, x: func(x, acc), toListOf(l, s)[::-1], init)  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrOf)  #251 (line in Coconut source)


def foldlOf(l: Fold, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], init: T.Any, s: T.Any) -> T.Any:  #258 (line in Coconut source)
    """
    foldlOf :: Fold s a -> (r -> a -> r) -> r -> s -> r
    """  #261 (line in Coconut source)
    return reduce(func, foci(l, s), init)  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlOf)  #258 (line in Coconut source)


foldrOf_ = foldrOf  #265 (line in Coconut source)
foldlOf_ = foldlOf  #266 (line in Coconut source)


def foldr1Of(l: Fold, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], s: T.Any) -> T.Any:  #269 (line in Coconut source)
    """
    foldr1Of :: Fold s a -> (a -> a -> a) -> s -> a
    """  #272 (line in Coconut source)
    return reduce(lambda acc, x: func(x, acc), toListOf(l, s)[::-1])  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr1Of)  #269 (line in Coconut source)


def foldl1Of(l: Fold, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], s: T.Any) -> T.Any:  #276 (line in Coconut source)
    """
    foldl1Of :: Fold s a -> (a -> a -> a) -> s -> a
    """  #279 (line in Coconut source)
    return reduce(func, foci(l, s))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl1Of)  #276 (line in Coconut source)


foldr1Of_ = foldr1Of  #283 (line in Coconut source)
foldl1Of_ = foldl1Of  #284 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def foldrMOf(l: Fold, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], init: T.Any, s: T.Any) -> T.Any:  #287 (line in Coconut source)
    """
    foldrMOf :: Monad m => Fold s a -> (a -> r -> m r) -> r -> s -> m r
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(foldrM)(func, init, toListOf(l, s))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrMOf)  #287 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def foldlMOf(l: Fold, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], init: T.Any, s: T.Any) -> T.Any:  #294 (line in Coconut source)
    """
    foldlMOf :: Monad m => Fold s a -> (r -> a -> m r) -> r -> s -> m r
    """  #297 (line in Coconut source)
    return _coconut_tail_call_of(foldlM)(func, init, toListOf(l, s))  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlMOf)  #294 (line in Coconut source)


def preview(l: Fold, s: T.Any) -> Maybe[T.Any]:  #301 (line in Coconut source)
    """
    preview :: Fold s a -> s -> Maybe a
    (^?) = flip preview
    -- the first focus, if there is one
    """  #306 (line in Coconut source)
    return next((Just(x) for x in foci(l, s)), nothing)  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preview)  #301 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def previews(l: Fold, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> Maybe[T.Any]:  #310 (line in Coconut source)
    """
    previews :: Fold s a -> (a -> r) -> s -> Maybe r
    """  #313 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(func, preview(l, s))  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(previews)  #310 (line in Coconut source)


def ipreview(l: IndexedFold, s: T.Any) -> Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]:  #317 (line in Coconut source)
    """
    ipreview :: IndexedFold i s a -> s -> Maybe (i, a)
    (^@?) = flip ipreview
    """  #321 (line in Coconut source)
    return next((Just(ix) for ix in foci_from(l, (), s)), nothing)  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ipreview)  #317 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def ipreviews(l: IndexedFold, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], s: T.Any) -> Maybe[T.Any]:  #325 (line in Coconut source)
    """
    ipreviews :: IndexedFold i s a -> (i -> a -> r) -> s -> Maybe r
    """  #328 (line in Coconut source)
    if TYPE_CHECKING:  #329 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #329 (line in Coconut source)
    else:  #329 (line in Coconut source)
        @_coconut_tco  #329 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #329 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #329 (line in Coconut source)
            if TYPE_CHECKING:  #329 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #329 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #329 (line in Coconut source)
                i = _coconut.unmatched  #329 (line in Coconut source)
                x = _coconut.unmatched  #329 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #329 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #329 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #329 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #329 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #329 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #329 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #329 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_1[0]  #329 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_1[1]  #329 (line in Coconut source)
            if _coconut_match_kwargs:  #329 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #329 (line in Coconut source)
            i = _coconut_match_set_name_i  #329 (line in Coconut source)
            x = _coconut_match_set_name_x  #329 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #329 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #329 (line in Coconut source)
            return _coconut_tail_call_of(func)(i, x)  #329 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1), ipreview(l, s))  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ipreviews)  #325 (line in Coconut source)


def pre(l: Fold) -> Fold:  #332 (line in Coconut source)
    """
    pre :: Fold s a -> IndexPreservingGetter s (Maybe a)
    -- a Getter of the first focus of a Fold, as a Maybe
    """  #336 (line in Coconut source)
    return _coconut_lambda_partial(plain, lambda k, s: phantom(k(preview(l, s))))  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pre)  #332 (line in Coconut source)


def ipre(l: IndexedFold) -> Fold:  #340 (line in Coconut source)
    """
    ipre :: IndexedFold i s a -> IndexPreservingGetter s (Maybe (i, a))
    """  #343 (line in Coconut source)
    return _coconut_lambda_partial(plain, lambda k, s: phantom(k(ipreview(l, s))))  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ipre)  #340 (line in Coconut source)


@_coconut_tco  #347 (line in Coconut source)
def preuse(l: Fold) -> T.Any:  #347 (line in Coconut source)
    """
    preuse :: MonadState s m => Fold s a -> m (Maybe a)
    """  #350 (line in Coconut source)
    return _coconut_tail_call_of(gets)(_coconut_partial(preview, l))  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preuse)  #347 (line in Coconut source)


@_coconut_tco  #354 (line in Coconut source)
def preuses(l: Fold, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #354 (line in Coconut source)
    """
    preuses :: MonadState s m => Fold s a -> (a -> r) -> m (Maybe r)
    """  #357 (line in Coconut source)
    return _coconut_tail_call_of(gets)(_coconut_partial(previews, l, func))  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preuses)  #354 (line in Coconut source)


@_coconut_tco  #361 (line in Coconut source)
def ipreuse(l: IndexedFold) -> T.Any:  #361 (line in Coconut source)
    """
    ipreuse :: MonadState s m => IndexedFold i s a -> m (Maybe (i, a))
    """  #364 (line in Coconut source)
    return _coconut_tail_call_of(gets)(_coconut_partial(ipreview, l))  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ipreuse)  #361 (line in Coconut source)


firstOf = preview  #368 (line in Coconut source)
first1Of = _coconut_complex_partial(foldl1Of, {1: lambda x, _: x}, 3, ())  #369 (line in Coconut source)
last1Of = _coconut_complex_partial(foldl1Of, {1: lambda _, x: x}, 3, ())  #370 (line in Coconut source)


def lastOf(l: Fold, s: T.Any) -> Maybe[T.Any]:  #373 (line in Coconut source)
    """
    lastOf :: Fold s a -> s -> Maybe a
    """  #376 (line in Coconut source)
    return reduce(lambda _, x: Just(x), foci(l, s), T.cast(T.Any, nothing))  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lastOf)  #373 (line in Coconut source)


def has(l: Fold, s: T.Any) -> bool:  #380 (line in Coconut source)
    """
    has :: Fold s a -> s -> Bool
    -- whether there are any foci
    """  #384 (line in Coconut source)
    return any((True for _ in foci(l, s)))  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(has)  #380 (line in Coconut source)


def hasn_t(l: Fold, s: T.Any) -> bool:  #388 (line in Coconut source)
    """
    hasn't :: Fold s a -> s -> Bool
    """  #391 (line in Coconut source)
    return not has(l, s)  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasn_t)  #388 (line in Coconut source)


notNullOf = has  #395 (line in Coconut source)
nullOf = hasn_t  #396 (line in Coconut source)


def lengthOf(l: Fold, s: T.Any) -> int:  #399 (line in Coconut source)
    """
    lengthOf :: Fold s a -> s -> Int
    """  #402 (line in Coconut source)
    return sum((1 for _ in foci(l, s)))  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lengthOf)  #399 (line in Coconut source)


def sumOf(l: Fold, s: T.Any) -> T.Any:  #406 (line in Coconut source)
    """
    sumOf :: Num a => Fold s a -> s -> a
    """  #409 (line in Coconut source)
    return sum(foci(l, s))  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sumOf)  #406 (line in Coconut source)


def productOf(l: Fold, s: T.Any) -> T.Any:  #413 (line in Coconut source)
    """
    productOf :: Num a => Fold s a -> s -> a
    """  #416 (line in Coconut source)
    return reduce((_coconut.operator.mul), foci(l, s), 1)  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(productOf)  #413 (line in Coconut source)


def anyOf(l: Fold, pred: _coconut.typing.Callable[[T.Any], bool], s: T.Any) -> bool:  #420 (line in Coconut source)
    """
    anyOf :: Fold s a -> (a -> Bool) -> s -> Bool
    """  #423 (line in Coconut source)
    return (  #424 (line in Coconut source)
        (any)(  #427 (line in Coconut source)
        (map)(pred,  #426 (line in Coconut source)
        foci(l, s))))  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anyOf)  #420 (line in Coconut source)


def allOf(l: Fold, pred: _coconut.typing.Callable[[T.Any], bool], s: T.Any) -> bool:  #431 (line in Coconut source)
    """
    allOf :: Fold s a -> (a -> Bool) -> s -> Bool
    """  #434 (line in Coconut source)
    return (  #435 (line in Coconut source)
        (all)(  #438 (line in Coconut source)
        (map)(pred,  #437 (line in Coconut source)
        foci(l, s))))  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allOf)  #431 (line in Coconut source)


def noneOf(l: Fold, pred: _coconut.typing.Callable[[T.Any], bool], s: T.Any) -> bool:  #442 (line in Coconut source)
    """
    noneOf :: Fold s a -> (a -> Bool) -> s -> Bool
    """  #445 (line in Coconut source)
    return not anyOf(l, pred, s)  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noneOf)  #442 (line in Coconut source)


def andOf(l: Fold, s: T.Any) -> bool:  #449 (line in Coconut source)
    """
    andOf :: Fold s Bool -> s -> Bool
    """  #452 (line in Coconut source)
    return all(foci(l, s))  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(andOf)  #449 (line in Coconut source)


def orOf(l: Fold, s: T.Any) -> bool:  #456 (line in Coconut source)
    """
    orOf :: Fold s Bool -> s -> Bool
    """  #459 (line in Coconut source)
    return any(foci(l, s))  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orOf)  #456 (line in Coconut source)


@_coconut_tco  #463 (line in Coconut source)
def elemOf(l: Fold, x: T.Any, s: T.Any) -> bool:  #463 (line in Coconut source)
    """
    elemOf :: Eq a => Fold s a -> a -> s -> Bool
    """  #466 (line in Coconut source)
    return _coconut_tail_call_of(anyOf)(l, (_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), s)  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemOf)  #463 (line in Coconut source)


def notElemOf(l: Fold, x: T.Any, s: T.Any) -> bool:  #470 (line in Coconut source)
    """
    notElemOf :: Eq a => Fold s a -> a -> s -> Bool
    """  #473 (line in Coconut source)
    return not elemOf(l, x, s)  #474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElemOf)  #470 (line in Coconut source)


def concatMapOf(l: Fold, func: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], s: T.Any) -> T.List[T.Any]:  #477 (line in Coconut source)
    """
    concatMapOf :: Fold s a -> (a -> [r]) -> s -> [r]
    """  #480 (line in Coconut source)
    return (  #481 (line in Coconut source)
        (list)(  #485 (line in Coconut source)
        (flatten)(  #484 (line in Coconut source)
        (map)(func,  #483 (line in Coconut source)
        foci(l, s)))))  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMapOf)  #477 (line in Coconut source)


@_coconut_tco  #489 (line in Coconut source)
def concatOf(l: Fold, s: T.Any) -> T.List[T.Any]:  #489 (line in Coconut source)
    """
    concatOf :: Fold s [r] -> s -> [r]
    """  #492 (line in Coconut source)
    return _coconut_tail_call_of(concatMapOf)(l, ident, s)  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatOf)  #489 (line in Coconut source)


def altOf(l: Fold, s: T.Any) -> T.Any:  #496 (line in Coconut source)
    """
    altOf :: Applicative f => Fold s a -> s -> f a
    """  #499 (line in Coconut source)
    return (  #500 (line in Coconut source)
        (reduce)(alt,  #503 (line in Coconut source)
        (map)(pure,  #502 (line in Coconut source)
        foci(l, s))  #501 (line in Coconut source)
        , empty))  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(altOf)  #496 (line in Coconut source)


def asumOf(l: Fold, s: T.Any) -> T.Any:  #507 (line in Coconut source)
    """
    asumOf :: Alternative f => Fold s (f a) -> s -> f a
    """  #510 (line in Coconut source)
    return reduce(lambda acc, m: (alt)(m, acc), toListOf(l, s)[::-1], empty)  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asumOf)  #507 (line in Coconut source)


msumOf = asumOf  #514 (line in Coconut source)


@_coconut_tco  #517 (line in Coconut source)
def _best_of(choose: _coconut.typing.Callable[..., T.Any], l: Fold, s: T.Any) -> Maybe[T.Any]:  #517 (line in Coconut source)
    _coconut_where_xs_1 = toListOf(l, s)  #519 (line in Coconut source)


    if _coconut_where_xs_1:  #518 (line in Coconut source)
        return _coconut_tail_call_of(Just)(choose(_coconut_where_xs_1))  #518 (line in Coconut source)
    return nothing  #518 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_best_of)  #517 (line in Coconut source)


@_coconut_tco  #522 (line in Coconut source)
def maximumOf(l: Fold, s: T.Any) -> Maybe[T.Any]:  #522 (line in Coconut source)
    """
    maximumOf :: Ord a => Fold s a -> s -> Maybe a
    """  #525 (line in Coconut source)
    return _coconut_tail_call_of(_best_of)(max, l, s)  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumOf)  #522 (line in Coconut source)


@_coconut_tco  #529 (line in Coconut source)
def minimumOf(l: Fold, s: T.Any) -> Maybe[T.Any]:  #529 (line in Coconut source)
    """
    minimumOf :: Ord a => Fold s a -> s -> Maybe a
    """  #532 (line in Coconut source)
    return _coconut_tail_call_of(_best_of)(min, l, s)  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumOf)  #529 (line in Coconut source)


@_coconut_tco  #536 (line in Coconut source)
def _key_for(cmp: _coconut.typing.Callable[[T.Any, T.Any], Ordering]) -> T.Any:  #536 (line in Coconut source)
    return _coconut_tail_call_of(_functools.cmp_to_key)(lambda x, y: fromEnum(cmp(x, y)) - 1)  #537 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key_for)  #536 (line in Coconut source)


@_coconut_tco  #540 (line in Coconut source)
def maximumByOf(l: Fold, cmp: _coconut.typing.Callable[[T.Any, T.Any], Ordering], s: T.Any) -> Maybe[T.Any]:  #540 (line in Coconut source)
    """
    maximumByOf :: Fold s a -> (a -> a -> Ordering) -> s -> Maybe a
    """  #543 (line in Coconut source)
    return _coconut_tail_call_of(_best_of)(lambda xs: max(xs[::-1], key=_key_for(cmp)), l, s)  #544 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumByOf)  #540 (line in Coconut source)


@_coconut_tco  #547 (line in Coconut source)
def minimumByOf(l: Fold, cmp: _coconut.typing.Callable[[T.Any, T.Any], Ordering], s: T.Any) -> Maybe[T.Any]:  #547 (line in Coconut source)
    """
    minimumByOf :: Fold s a -> (a -> a -> Ordering) -> s -> Maybe a
    """  #550 (line in Coconut source)
    return _coconut_tail_call_of(_best_of)(_coconut_partial(min, key=_key_for(cmp)), l, s)  #551 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumByOf)  #547 (line in Coconut source)


maximum1Of = _coconut_complex_partial(foldl1Of, {1: max}, 3, ())  #554 (line in Coconut source)
minimum1Of = _coconut_complex_partial(foldl1Of, {1: min}, 3, ())  #555 (line in Coconut source)


def findOf(l: Fold, pred: _coconut.typing.Callable[[T.Any], bool], s: T.Any) -> Maybe[T.Any]:  #558 (line in Coconut source)
    """
    findOf :: Fold s a -> (a -> Bool) -> s -> Maybe a
    """  #561 (line in Coconut source)
    return next((Just(x) for x in foci(l, s) if pred(x)), nothing)  #562 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findOf)  #558 (line in Coconut source)


@_coconut_tco  #565 (line in Coconut source)
def findMOf(l: Fold, pred: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #565 (line in Coconut source)
    """
    findMOf :: Monad m => Fold s a -> (a -> m Bool) -> s -> m (Maybe a)
    """  #568 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(fmap, _coconut.operator.itemgetter((1))), ifindMOf(l, lambda _, x: pred(x), s))  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findMOf)  #565 (line in Coconut source)


def lookupOf(l: Fold, key: T.Any, s: T.Any) -> Maybe[T.Any]:  #572 (line in Coconut source)
    """
    lookupOf :: Eq k => Fold s (k, v) -> k -> s -> Maybe v
    """  #575 (line in Coconut source)
    return next((Just(v) for k, v in foci(l, s) if k == key), nothing)  #576 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupOf)  #572 (line in Coconut source)


@_coconut_tco  #579 (line in Coconut source)
def traverseOf_(l: Fold, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #579 (line in Coconut source)
    """
    traverseOf_ :: Applicative f => Fold s a -> (a -> f r) -> s -> f ()
    -- runs an action for every focus
    """  #583 (line in Coconut source)
    return _coconut_tail_call_of(traverse_)(func, toListOf(l, s))  #584 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseOf_)  #579 (line in Coconut source)


@_coconut_tco  #587 (line in Coconut source)
def forOf_(l: Fold, s: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #587 (line in Coconut source)
    """
    forOf_ :: Applicative f => Fold s a -> s -> (a -> f r) -> f ()
    """  #590 (line in Coconut source)
    return _coconut_tail_call_of(traverseOf_)(l, func, s)  #591 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forOf_)  #587 (line in Coconut source)


@_coconut_tco  #594 (line in Coconut source)
def sequenceAOf_(l: Fold, s: T.Any) -> T.Any:  #594 (line in Coconut source)
    """
    sequenceAOf_ :: Applicative f => Fold s (f a) -> s -> f ()
    """  #597 (line in Coconut source)
    return _coconut_tail_call_of(traverseOf_)(l, ident, s)  #598 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceAOf_)  #594 (line in Coconut source)


@_coconut_tco  #601 (line in Coconut source)
def mapMOf_(l: Fold, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #601 (line in Coconut source)
    """
    mapMOf_ :: Monad m => Fold s a -> (a -> m r) -> s -> m ()
    """  #604 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(func, toListOf(l, s))  #605 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMOf_)  #601 (line in Coconut source)


@_coconut_tco  #608 (line in Coconut source)
def forMOf_(l: Fold, s: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #608 (line in Coconut source)
    """
    forMOf_ :: Monad m => Fold s a -> s -> (a -> m r) -> m ()
    """  #611 (line in Coconut source)
    return _coconut_tail_call_of(mapMOf_)(l, func, s)  #612 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forMOf_)  #608 (line in Coconut source)


@_coconut_tco  #615 (line in Coconut source)
def sequenceOf_(l: Fold, s: T.Any) -> T.Any:  #615 (line in Coconut source)
    """
    sequenceOf_ :: Monad m => Fold s (m a) -> s -> m ()
    """  #618 (line in Coconut source)
    return _coconut_tail_call_of(mapMOf_)(l, ident, s)  #619 (line in Coconut source)


# (a fold that has at least one focus is an ordinary Fold here)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceOf_)  #615 (line in Coconut source)


traverse1Of_ = traverseOf_  #623 (line in Coconut source)
for1Of_ = forOf_  #624 (line in Coconut source)
sequence1Of_ = sequenceAOf_  #625 (line in Coconut source)


def foldByOf(l: Fold, op: _coconut.typing.Callable[[T.Any, T.Any], T.Any], unit: T.Any, s: T.Any) -> T.Any:  #628 (line in Coconut source)
    """
    foldByOf :: Fold s a -> (a -> a -> a) -> a -> s -> a
    -- foldOf with a monoid given as its operator and unit
    """  #632 (line in Coconut source)
    return reduce(op, foci(l, s), unit)  #633 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldByOf)  #628 (line in Coconut source)


def foldMapByOf(  #636 (line in Coconut source)
    l: Fold,  #637 (line in Coconut source)
    op: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #638 (line in Coconut source)
    unit: T.Any,  #639 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #640 (line in Coconut source)
    s: T.Any  #641 (line in Coconut source)
    ) -> T.Any:  #642 (line in Coconut source)
    """
    foldMapByOf :: Fold s a -> (r -> r -> r) -> r -> (a -> r) -> s -> r
    """  #645 (line in Coconut source)
    return (  #646 (line in Coconut source)
        (reduce)(op,  #649 (line in Coconut source)
        (map)(func,  #648 (line in Coconut source)
        foci(l, s))  #647 (line in Coconut source)
        , unit))  #649 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMapByOf)  #636 (line in Coconut source)


foldBy = _coconut_partial(foldByOf, folded)  #653 (line in Coconut source)
foldMapBy = _coconut_partial(foldMapByOf, folded)  #654 (line in Coconut source)


# Using indexed folds:


def itoListOf(l: IndexedFold, s: T.Any) -> T.List[(_coconut.typing.Tuple[T.Any, T.Any])]:  #660 (line in Coconut source)
    """
    itoListOf :: IndexedFold i s a -> s -> [(i, a)]
    (^@..) = flip itoListOf
    """  #664 (line in Coconut source)
    return list(foci_from(l, (), s))  #665 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(itoListOf)  #660 (line in Coconut source)


def ifoldMapOf(l: IndexedFold, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], s: T.Any) -> T.Any:  #668 (line in Coconut source)
    """
    ifoldMapOf :: Monoid m => IndexedFold i s a -> (i -> a -> m) -> s -> m
    """  #671 (line in Coconut source)
    return (  #672 (line in Coconut source)
        (reduce)(mappend,  #675 (line in Coconut source)
        (starmap)(func,  #674 (line in Coconut source)
        foci_from(l, (), s))  #673 (line in Coconut source)
        , mempty))  #675 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldMapOf)  #668 (line in Coconut source)


def ifoldrOf(  #679 (line in Coconut source)
    l: IndexedFold,  #680 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any],  #681 (line in Coconut source)
    init: T.Any,  #682 (line in Coconut source)
    s: T.Any  #683 (line in Coconut source)
    ) -> T.Any:  #684 (line in Coconut source)
    """
    ifoldrOf :: IndexedFold i s a -> (i -> a -> r -> r) -> r -> s -> r
    """  #687 (line in Coconut source)
    if TYPE_CHECKING:  #688 (line in Coconut source)
        _coconut_lambda_2 = (lambda acc, _coconut_lambda_arg_1: ([(func(i, x, acc)) for [i, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #688 (line in Coconut source)
    else:  #688 (line in Coconut source)
        @_coconut_tco  #688 (line in Coconut source)
        @_coconut_match_params('2 acc, _coconut_match_arg_1')  #688 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #688 (line in Coconut source)
            if TYPE_CHECKING:  #688 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut.unmatched  #688 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #688 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #688 (line in Coconut source)
                acc = _coconut.unmatched  #688 (line in Coconut source)
                i = _coconut.unmatched  #688 (line in Coconut source)
                x = _coconut.unmatched  #688 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #688 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #688 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs)):  #688 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (acc, (i, x))', _coconut_match_args, _coconut_match_kwargs)  #688 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_match_args[0]  #688 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[1]  #688 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #688 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (acc, (i, x))', _coconut_match_args, _coconut_match_kwargs)  #688 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_2[0]  #688 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_2[1]  #688 (line in Coconut source)
            if _coconut_match_kwargs:  #688 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (acc, (i, x))', _coconut_match_args, _coconut_match_kwargs)  #688 (line in Coconut source)
            acc = _coconut_match_set_name_acc  #688 (line in Coconut source)
            i = _coconut_match_set_name_i  #688 (line in Coconut source)
            x = _coconut_match_set_name_x  #688 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #688 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (acc, (i, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #688 (line in Coconut source)
            return _coconut_tail_call_of(func)(i, x, acc)  #688 (line in Coconut source)

    return reduce((((lambda acc, _coconut_lambda_arg_1: ([(func(i, x, acc)) for [i, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)), itoListOf(l, s)[::-1], init)  #688 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldrOf)  #679 (line in Coconut source)


def ifoldlOf(  #691 (line in Coconut source)
    l: IndexedFold,  #692 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any],  #693 (line in Coconut source)
    init: T.Any,  #694 (line in Coconut source)
    s: T.Any  #695 (line in Coconut source)
    ) -> T.Any:  #696 (line in Coconut source)
    """
    ifoldlOf :: IndexedFold i s a -> (i -> r -> a -> r) -> r -> s -> r
    """  #699 (line in Coconut source)
    if TYPE_CHECKING:  #700 (line in Coconut source)
        _coconut_lambda_3 = (lambda acc, _coconut_lambda_arg_1: ([(func(i, acc, x)) for [i, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #700 (line in Coconut source)
    else:  #700 (line in Coconut source)
        @_coconut_tco  #700 (line in Coconut source)
        @_coconut_match_params('2 acc, _coconut_match_arg_1')  #700 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #700 (line in Coconut source)
            if TYPE_CHECKING:  #700 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut.unmatched  #700 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #700 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #700 (line in Coconut source)
                acc = _coconut.unmatched  #700 (line in Coconut source)
                i = _coconut.unmatched  #700 (line in Coconut source)
                x = _coconut.unmatched  #700 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #700 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #700 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs)):  #700 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (acc, (i, x))', _coconut_match_args, _coconut_match_kwargs)  #700 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_match_args[0]  #700 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_args[1]  #700 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #700 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (acc, (i, x))', _coconut_match_args, _coconut_match_kwargs)  #700 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_3[0]  #700 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_3[1]  #700 (line in Coconut source)
            if _coconut_match_kwargs:  #700 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (acc, (i, x))', _coconut_match_args, _coconut_match_kwargs)  #700 (line in Coconut source)
            acc = _coconut_match_set_name_acc  #700 (line in Coconut source)
            i = _coconut_match_set_name_i  #700 (line in Coconut source)
            x = _coconut_match_set_name_x  #700 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #700 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (acc, (i, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #700 (line in Coconut source)
            return _coconut_tail_call_of(func)(i, acc, x)  #700 (line in Coconut source)

    return reduce((((lambda acc, _coconut_lambda_arg_1: ([(func(i, acc, x)) for [i, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)), foci_from(l, (), s), init)  #700 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldlOf)  #691 (line in Coconut source)


ifoldrOf_ = ifoldrOf  #703 (line in Coconut source)
ifoldlOf_ = ifoldlOf  #704 (line in Coconut source)


@_coconut_tco  #707 (line in Coconut source)
def ifoldrMOf(  #707 (line in Coconut source)
    l: IndexedFold,  #708 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any],  #709 (line in Coconut source)
    init: T.Any,  #710 (line in Coconut source)
    s: T.Any  #711 (line in Coconut source)
    ) -> T.Any:  #712 (line in Coconut source)
    """
    ifoldrMOf :: Monad m => IndexedFold i s a -> (i -> a -> r -> m r) -> r -> s -> m r
    """  #715 (line in Coconut source)
    if TYPE_CHECKING:  #716 (line in Coconut source)
        _coconut_lambda_4 = (lambda _coconut_lambda_arg_0, acc: ([(func(i, x, acc)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #716 (line in Coconut source)
    else:  #716 (line in Coconut source)
        @_coconut_tco  #716 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0, acc')  #716 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #716 (line in Coconut source)
            if TYPE_CHECKING:  #716 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #716 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #716 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut.unmatched  #716 (line in Coconut source)
                i = _coconut.unmatched  #716 (line in Coconut source)
                x = _coconut.unmatched  #716 (line in Coconut source)
                acc = _coconut.unmatched  #716 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #716 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #716 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs))):  #716 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, x), acc)', _coconut_match_args, _coconut_match_kwargs)  #716 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_args[0]  #716 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #716 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #716 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, x), acc)', _coconut_match_args, _coconut_match_kwargs)  #716 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_4[0]  #716 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_4[1]  #716 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_match_temp_5  #716 (line in Coconut source)
            if _coconut_match_kwargs:  #716 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, x), acc)', _coconut_match_args, _coconut_match_kwargs)  #716 (line in Coconut source)
            i = _coconut_match_set_name_i  #716 (line in Coconut source)
            x = _coconut_match_set_name_x  #716 (line in Coconut source)
            acc = _coconut_match_set_name_acc  #716 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #716 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, x), acc)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #716 (line in Coconut source)
            return _coconut_tail_call_of(func)(i, x, acc)  #716 (line in Coconut source)

    return _coconut_tail_call_of(foldrM)((((lambda _coconut_lambda_arg_0, acc: ([(func(i, x, acc)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)), init, itoListOf(l, s))  #716 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldrMOf)  #707 (line in Coconut source)


@_coconut_tco  #719 (line in Coconut source)
def ifoldlMOf(  #719 (line in Coconut source)
    l: IndexedFold,  #720 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any],  #721 (line in Coconut source)
    init: T.Any,  #722 (line in Coconut source)
    s: T.Any  #723 (line in Coconut source)
    ) -> T.Any:  #724 (line in Coconut source)
    """
    ifoldlMOf :: Monad m => IndexedFold i s a -> (i -> r -> a -> m r) -> r -> s -> m r
    """  #727 (line in Coconut source)
    if TYPE_CHECKING:  #728 (line in Coconut source)
        _coconut_lambda_5 = (lambda acc, _coconut_lambda_arg_1: ([(func(i, acc, x)) for [i, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #728 (line in Coconut source)
    else:  #728 (line in Coconut source)
        @_coconut_tco  #728 (line in Coconut source)
        @_coconut_match_params('2 acc, _coconut_match_arg_1')  #728 (line in Coconut source)
        def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #728 (line in Coconut source)
            if TYPE_CHECKING:  #728 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut.unmatched  #728 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #728 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #728 (line in Coconut source)
                acc = _coconut.unmatched  #728 (line in Coconut source)
                i = _coconut.unmatched  #728 (line in Coconut source)
                x = _coconut.unmatched  #728 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #728 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #728 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs)):  #728 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (acc, (i, x))', _coconut_match_args, _coconut_match_kwargs)  #728 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_match_args[0]  #728 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_args[1]  #728 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2)):  #728 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (acc, (i, x))', _coconut_match_args, _coconut_match_kwargs)  #728 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_6[0]  #728 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_6[1]  #728 (line in Coconut source)
            if _coconut_match_kwargs:  #728 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (acc, (i, x))', _coconut_match_args, _coconut_match_kwargs)  #728 (line in Coconut source)
            acc = _coconut_match_set_name_acc  #728 (line in Coconut source)
            i = _coconut_match_set_name_i  #728 (line in Coconut source)
            x = _coconut_match_set_name_x  #728 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #728 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (acc, (i, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #728 (line in Coconut source)
            return _coconut_tail_call_of(func)(i, acc, x)  #728 (line in Coconut source)

    return _coconut_tail_call_of(foldlM)((((lambda acc, _coconut_lambda_arg_1: ([(func(i, acc, x)) for [i, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5)), init, itoListOf(l, s))  #728 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldlMOf)  #719 (line in Coconut source)


def ianyOf(l: IndexedFold, pred: _coconut.typing.Callable[[T.Any, T.Any], bool], s: T.Any) -> bool:  #731 (line in Coconut source)
    """
    ianyOf :: IndexedFold i s a -> (i -> a -> Bool) -> s -> Bool
    """  #734 (line in Coconut source)
    return (  #735 (line in Coconut source)
        (any)(  #738 (line in Coconut source)
        (starmap)(pred,  #737 (line in Coconut source)
        foci_from(l, (), s))))  #736 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ianyOf)  #731 (line in Coconut source)


def iallOf(l: IndexedFold, pred: _coconut.typing.Callable[[T.Any, T.Any], bool], s: T.Any) -> bool:  #742 (line in Coconut source)
    """
    iallOf :: IndexedFold i s a -> (i -> a -> Bool) -> s -> Bool
    """  #745 (line in Coconut source)
    return (  #746 (line in Coconut source)
        (all)(  #749 (line in Coconut source)
        (starmap)(pred,  #748 (line in Coconut source)
        foci_from(l, (), s))))  #747 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iallOf)  #742 (line in Coconut source)


def inoneOf(l: IndexedFold, pred: _coconut.typing.Callable[[T.Any, T.Any], bool], s: T.Any) -> bool:  #753 (line in Coconut source)
    """
    inoneOf :: IndexedFold i s a -> (i -> a -> Bool) -> s -> Bool
    """  #756 (line in Coconut source)
    return not ianyOf(l, pred, s)  #757 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inoneOf)  #753 (line in Coconut source)


@_coconut_tco  #760 (line in Coconut source)
def itraverseOf_(l: IndexedFold, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], s: T.Any) -> T.Any:  #760 (line in Coconut source)
    """
    itraverseOf_ :: Applicative f => IndexedFold i s a -> (i -> a -> f r) -> s -> f ()
    """  #763 (line in Coconut source)
    if TYPE_CHECKING:  #764 (line in Coconut source)
        _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #764 (line in Coconut source)
    else:  #764 (line in Coconut source)
        @_coconut_tco  #764 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #764 (line in Coconut source)
        def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #764 (line in Coconut source)
            if TYPE_CHECKING:  #764 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #764 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #764 (line in Coconut source)
                i = _coconut.unmatched  #764 (line in Coconut source)
                x = _coconut.unmatched  #764 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #764 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #764 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #764 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #764 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_args[0]  #764 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2)):  #764 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #764 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_7[0]  #764 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_7[1]  #764 (line in Coconut source)
            if _coconut_match_kwargs:  #764 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #764 (line in Coconut source)
            i = _coconut_match_set_name_i  #764 (line in Coconut source)
            x = _coconut_match_set_name_x  #764 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #764 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #764 (line in Coconut source)
            return _coconut_tail_call_of(func)(i, x)  #764 (line in Coconut source)

    return _coconut_tail_call_of(traverse_)((((lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6)), itoListOf(l, s))  #764 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(itraverseOf_)  #760 (line in Coconut source)


@_coconut_tco  #767 (line in Coconut source)
def iforOf_(l: IndexedFold, s: T.Any, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #767 (line in Coconut source)
    """
    iforOf_ :: Applicative f => IndexedFold i s a -> s -> (i -> a -> f r) -> f ()
    """  #770 (line in Coconut source)
    return _coconut_tail_call_of(itraverseOf_)(l, func, s)  #771 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iforOf_)  #767 (line in Coconut source)


imapMOf_ = itraverseOf_  #774 (line in Coconut source)
iforMOf_ = iforOf_  #775 (line in Coconut source)


def iconcatMapOf(  #778 (line in Coconut source)
    l: IndexedFold,  #779 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], _coconut.typing.Iterable[T.Any]],  #780 (line in Coconut source)
    s: T.Any  #781 (line in Coconut source)
    ) -> T.List[T.Any]:  #782 (line in Coconut source)
    """
    iconcatMapOf :: IndexedFold i s a -> (i -> a -> [r]) -> s -> [r]
    """  #785 (line in Coconut source)
    return (  #786 (line in Coconut source)
        (list)(  #790 (line in Coconut source)
        (flatten)(  #789 (line in Coconut source)
        (starmap)(func,  #788 (line in Coconut source)
        foci_from(l, (), s)))))  #787 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iconcatMapOf)  #778 (line in Coconut source)


def ifindOf(l: IndexedFold, pred: _coconut.typing.Callable[[T.Any, T.Any], bool], s: T.Any) -> Maybe[T.Any]:  #794 (line in Coconut source)
    """
    ifindOf :: IndexedFold i s a -> (i -> a -> Bool) -> s -> Maybe a
    """  #797 (line in Coconut source)
    return next((Just(x) for i, x in foci_from(l, (), s) if pred(i, x)), nothing)  #798 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifindOf)  #794 (line in Coconut source)


if TYPE_CHECKING:  #801 (line in Coconut source)
    @_coconut_tco  #801 (line in Coconut source)
    def _find_in(pred: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Tuple[T.Any, ...]) -> T.Any:  #801 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #803 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and _coconut.len(xs) == 0:  #803 (line in Coconut source)
            return pure(nothing)  #803 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #804 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and _coconut.len(xs) >= 1 and _coconut.bool():  #804 (line in Coconut source)
            _coconut_case_item_0 = xs[0]  # pyright: ignore[reportGeneralTypeIssues]  #804 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #804 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #804 (line in Coconut source)
            i = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #804 (line in Coconut source)
            x = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #804 (line in Coconut source)
            rest = _coconut.tuple(xs)[1:]  #804 (line in Coconut source)
            return (bind)(pred(i, x),  #804 (line in Coconut source)
                (lambda found: pure(Just((i, x))) if found else _find_in(pred, rest)))  #805 (line in Coconut source)


        raise _coconut.NotImplementedError  #801 (line in Coconut source)
else:  #801 (line in Coconut source)
    @_coconut_tco  #801 (line in Coconut source)
    @_coconut_match_params('2 pred, xs', {"pred": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "xs": 'T.Tuple[T.Any, ...]', "return": 'T.Any'})  #801 (line in Coconut source)
    def _find_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #801 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #801 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #801 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #801 (line in Coconut source)
        if not _coconut_match_check_1:  #803 (line in Coconut source)
            if not TYPE_CHECKING:  #803 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #803 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #803 (line in Coconut source)
                if _coconut_match_args_len == 2:  #803 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #803 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 0):  #803 (line in Coconut source)
                        if not _coconut_match_kwargs:  #803 (line in Coconut source)
                            _coconut_match_check_1 = True  #803 (line in Coconut source)
                if _coconut_match_check_1:  #803 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #803 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #803 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(nothing)  #803 (line in Coconut source)

        if not _coconut_match_check_1:  #804 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #804 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pred" not in _coconut_match_kwargs):  #804 (line in Coconut source)
                    _coconut_match_set_name_pred = _coconut_match_args[0]  #804 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1]  #804 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) >= 1):  #804 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[0]  #804 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2):  #804 (line in Coconut source)
                            _coconut_match_set_name_i = _coconut_match_temp_10[0]  #804 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_10[1]  #804 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut.tuple(_coconut_match_temp_9)[1:]  #804 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_11  #804 (line in Coconut source)
                            if not _coconut_match_kwargs:  #804 (line in Coconut source)
                                _coconut_match_check_1 = True  #804 (line in Coconut source)
                if _coconut_match_check_1:  #804 (line in Coconut source)
                    pred = _coconut_match_set_name_pred  #804 (line in Coconut source)
                    i = _coconut_match_set_name_i  #804 (line in Coconut source)
                    x = _coconut_match_set_name_x  #804 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #804 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #804 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(pred, ((i, x),) + rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #804 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(pred(i, x),  #804 (line in Coconut source)
                        (lambda found: pure(Just((i, x))) if found else _find_in(pred, rest)))  #805 (line in Coconut source)



        if _coconut_match_check_1 is False:  #801 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _find_in', _coconut_match_args, _coconut_match_kwargs)  #801 (line in Coconut source)




@_coconut_tco  #809 (line in Coconut source)
def ifindMOf(l: IndexedFold, pred: _coconut.typing.Callable[[T.Any, T.Any], T.Any], s: T.Any) -> T.Any:  #809 (line in Coconut source)
    """
    ifindMOf :: Monad m => IndexedFold i s a -> (i -> a -> m Bool) -> s -> m (Maybe (i, a))
    -- (lens gives only the a)
    """  #813 (line in Coconut source)
    return _coconut_tail_call_of(_find_in)(pred, tuple(foci_from(l, (), s)))  #814 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifindMOf)  #809 (line in Coconut source)


def findIndexOf(l: IndexedFold, pred: _coconut.typing.Callable[[T.Any], bool], s: T.Any) -> Maybe[T.Any]:  #817 (line in Coconut source)
    """
    findIndexOf :: IndexedFold i s a -> (a -> Bool) -> s -> Maybe i
    """  #820 (line in Coconut source)
    return next((Just(i) for i, x in foci_from(l, (), s) if pred(x)), nothing)  #821 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndexOf)  #817 (line in Coconut source)


def findIndicesOf(l: IndexedFold, pred: _coconut.typing.Callable[[T.Any], bool], s: T.Any) -> T.List[T.Any]:  #824 (line in Coconut source)
    """
    findIndicesOf :: IndexedFold i s a -> (a -> Bool) -> s -> [i]
    """  #827 (line in Coconut source)
    return [i for i, x in foci_from(l, (), s) if pred(x)]  #828 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndicesOf)  #824 (line in Coconut source)


@_coconut_tco  #831 (line in Coconut source)
def elemIndexOf(l: IndexedFold, x: T.Any, s: T.Any) -> Maybe[T.Any]:  #831 (line in Coconut source)
    """
    elemIndexOf :: Eq a => IndexedFold i s a -> a -> s -> Maybe i
    """  #834 (line in Coconut source)
    return _coconut_tail_call_of(findIndexOf)(l, (_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), s)  #835 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndexOf)  #831 (line in Coconut source)


@_coconut_tco  #838 (line in Coconut source)
def elemIndicesOf(l: IndexedFold, x: T.Any, s: T.Any) -> T.List[T.Any]:  #838 (line in Coconut source)
    """
    elemIndicesOf :: Eq a => IndexedFold i s a -> a -> s -> [i]
    """  #841 (line in Coconut source)
    return _coconut_tail_call_of(findIndicesOf)(l, (_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), s)  #842 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndicesOf)  #838 (line in Coconut source)


__all__ = [  #845 (line in Coconut source)
    "folding",  #846 (line in Coconut source)
    "ifolding",  #847 (line in Coconut source)
    "foldring",  #848 (line in Coconut source)
    "folded",  #849 (line in Coconut source)
    "ifolded",  #850 (line in Coconut source)
    "unfolded",  #851 (line in Coconut source)
    "iterated",  #852 (line in Coconut source)
    "repeated",  #853 (line in Coconut source)
    "replicated",  #854 (line in Coconut source)
    "cycled",  #855 (line in Coconut source)
    "filtered",  #856 (line in Coconut source)
    "filteredBy",  #857 (line in Coconut source)
    "backwards",  #858 (line in Coconut source)
    "takingWhile",  #859 (line in Coconut source)
    "droppingWhile",  #860 (line in Coconut source)
    "itakingWhile",  #861 (line in Coconut source)
    "idroppingWhile",  #862 (line in Coconut source)
    "ifiltered",  #863 (line in Coconut source)
    "lined",  #864 (line in Coconut source)
    "worded",  #865 (line in Coconut source)
    "toListOf",  #866 (line in Coconut source)
    "toNonEmptyOf",  #867 (line in Coconut source)
    "foldMapOf",  #868 (line in Coconut source)
    "foldOf",  #869 (line in Coconut source)
    "foldrOf",  #870 (line in Coconut source)
    "foldlOf",  #871 (line in Coconut source)
    "foldrOf_",  #872 (line in Coconut source)
    "foldlOf_",  #873 (line in Coconut source)
    "foldr1Of",  #874 (line in Coconut source)
    "foldl1Of",  #875 (line in Coconut source)
    "foldr1Of_",  #876 (line in Coconut source)
    "foldl1Of_",  #877 (line in Coconut source)
    "foldrMOf",  #878 (line in Coconut source)
    "foldlMOf",  #879 (line in Coconut source)
    "preview",  #880 (line in Coconut source)
    "previews",  #881 (line in Coconut source)
    "ipreview",  #882 (line in Coconut source)
    "ipreviews",  #883 (line in Coconut source)
    "pre",  #884 (line in Coconut source)
    "ipre",  #885 (line in Coconut source)
    "preuse",  #886 (line in Coconut source)
    "preuses",  #887 (line in Coconut source)
    "ipreuse",  #888 (line in Coconut source)
    "firstOf",  #889 (line in Coconut source)
    "first1Of",  #890 (line in Coconut source)
    "last1Of",  #891 (line in Coconut source)
    "lastOf",  #892 (line in Coconut source)
    "has",  #893 (line in Coconut source)
    "hasn_t",  #894 (line in Coconut source)
    "notNullOf",  #895 (line in Coconut source)
    "nullOf",  #896 (line in Coconut source)
    "lengthOf",  #897 (line in Coconut source)
    "sumOf",  #898 (line in Coconut source)
    "productOf",  #899 (line in Coconut source)
    "anyOf",  #900 (line in Coconut source)
    "allOf",  #901 (line in Coconut source)
    "noneOf",  #902 (line in Coconut source)
    "andOf",  #903 (line in Coconut source)
    "orOf",  #904 (line in Coconut source)
    "elemOf",  #905 (line in Coconut source)
    "notElemOf",  #906 (line in Coconut source)
    "concatMapOf",  #907 (line in Coconut source)
    "concatOf",  #908 (line in Coconut source)
    "altOf",  #909 (line in Coconut source)
    "asumOf",  #910 (line in Coconut source)
    "msumOf",  #911 (line in Coconut source)
    "maximumOf",  #912 (line in Coconut source)
    "minimumOf",  #913 (line in Coconut source)
    "maximumByOf",  #914 (line in Coconut source)
    "minimumByOf",  #915 (line in Coconut source)
    "maximum1Of",  #916 (line in Coconut source)
    "minimum1Of",  #917 (line in Coconut source)
    "findOf",  #918 (line in Coconut source)
    "findMOf",  #919 (line in Coconut source)
    "lookupOf",  #920 (line in Coconut source)
    "traverseOf_",  #921 (line in Coconut source)
    "traverse1Of_",  #922 (line in Coconut source)
    "for1Of_",  #923 (line in Coconut source)
    "sequence1Of_",  #924 (line in Coconut source)
    "forOf_",  #925 (line in Coconut source)
    "sequenceAOf_",  #926 (line in Coconut source)
    "mapMOf_",  #927 (line in Coconut source)
    "forMOf_",  #928 (line in Coconut source)
    "sequenceOf_",  #929 (line in Coconut source)
    "foldByOf",  #930 (line in Coconut source)
    "foldMapByOf",  #931 (line in Coconut source)
    "foldBy",  #932 (line in Coconut source)
    "foldMapBy",  #933 (line in Coconut source)
    "itoListOf",  #934 (line in Coconut source)
    "ifoldMapOf",  #935 (line in Coconut source)
    "ifoldrOf",  #936 (line in Coconut source)
    "ifoldlOf",  #937 (line in Coconut source)
    "ifoldrOf_",  #938 (line in Coconut source)
    "ifoldlOf_",  #939 (line in Coconut source)
    "ifoldrMOf",  #940 (line in Coconut source)
    "ifoldlMOf",  #941 (line in Coconut source)
    "ianyOf",  #942 (line in Coconut source)
    "iallOf",  #943 (line in Coconut source)
    "inoneOf",  #944 (line in Coconut source)
    "itraverseOf_",  #945 (line in Coconut source)
    "iforOf_",  #946 (line in Coconut source)
    "imapMOf_",  #947 (line in Coconut source)
    "iforMOf_",  #948 (line in Coconut source)
    "iconcatMapOf",  #949 (line in Coconut source)
    "ifindOf",  #950 (line in Coconut source)
    "ifindMOf",  #951 (line in Coconut source)
    "findIndexOf",  #952 (line in Coconut source)
    "findIndicesOf",  #953 (line in Coconut source)
    "elemIndexOf",  #954 (line in Coconut source)
    "elemIndicesOf"]  #955 (line in Coconut source)
