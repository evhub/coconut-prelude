#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x448f85df

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Numeric/Backprop/Prelude.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.Backprop.Prelude: the Prelude's functions on variables of containers,
instead of containers of variables (Prelude.Backprop, in Haskell). Import it qualified.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

import prelude.base.classes as _C  #8 (line in Coconut source)
import prelude.base.foldable as _F  #9 (line in Coconut source)
import prelude.Data.Traversable as _T  #10 (line in Coconut source)
from prelude.Numeric.Backprop.Class import add  #11 (line in Coconut source)
from prelude.Numeric.Backprop.Class import elements  #11 (line in Coconut source)
from prelude.Numeric.Backprop.Class import zero  #11 (line in Coconut source)
from prelude.Numeric.Backprop.Internal import BVar  #12 (line in Coconut source)
from prelude.Numeric.Backprop.Internal import collectVar  #12 (line in Coconut source)
from prelude.Numeric.Backprop.Internal import constVar  #12 (line in Coconut source)
from prelude.Numeric.Backprop.Internal import joinBV  #12 (line in Coconut source)
from prelude.Numeric.Backprop.Internal import liftOp1  #12 (line in Coconut source)
from prelude.Numeric.Backprop.Internal import liftOp2  #12 (line in Coconut source)
from prelude.Numeric.Backprop.Internal import refilled  #12 (line in Coconut source)
from prelude.Numeric.Backprop.Internal import sequenceVar  #12 (line in Coconut source)
from prelude.Numeric.Backprop.Op import Op  #15 (line in Coconut source)
from prelude.Numeric.Backprop.Op import op1  #15 (line in Coconut source)
from prelude.Numeric.Backprop.Op import opCoerce  #15 (line in Coconut source)
from prelude.Numeric.Backprop.Op import opIso  #15 (line in Coconut source)


@_coconut_tco  #18 (line in Coconut source)
def _constant(xs: T.Any, x: T.Any) -> T.Any:  #18 (line in Coconut source)
    """A container like another with the same thing everywhere."""  #19 (line in Coconut source)
    return _coconut_tail_call_of(refilled)(xs, [x,] * len(elements(xs)))  #20 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constant)  #18 (line in Coconut source)


@_coconut_tco  #23 (line in Coconut source)
def sum(v: T.Any) -> BVar[T.Any]:  #23 (line in Coconut source)
    """
    sum :: (Foldable t, Functor t, Backprop (t a), Num a, Reifies s W) => BVar s (t a) -> BVar s a
    """  #26 (line in Coconut source)
    return _coconut_tail_call_of(liftOp1)(op1(lambda xs: (_F.sum(xs), _coconut_partial(_constant, xs))), v)  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum)  #23 (line in Coconut source)


@_coconut_tco  #30 (line in Coconut source)
def product(v: T.Any) -> BVar[T.Any]:  #30 (line in Coconut source)
    """
    product ::
        (Foldable t, Functor t, Backprop (t a), Fractional a, Reifies s W) => BVar s (t a) -> BVar s a
    -- (unlike in Haskell, one of the elements can be 0)
    """  #35 (line in Coconut source)
    return _coconut_tail_call_of(liftOp1)(op1(lambda xs: (_F.product(xs), lambda d: refilled(  #36 (line in Coconut source)
        xs, [d * others for others in _products_of_others(elements(xs))])))  #37 (line in Coconut source)
        , v)  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product)  #30 (line in Coconut source)


def _products_of_others(xs: T.List[T.Any]) -> _coconut.typing.Iterable[T.Any]:  #41 (line in Coconut source)
    return map((_coconut.operator.mul), scan((_coconut.operator.mul), xs[:-1], 1), list(scan((_coconut.operator.mul), xs[:0:-1], 1))[::-1]) if xs else []  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_products_of_others)  #41 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def length(v: T.Any) -> BVar[int]:  #45 (line in Coconut source)
    """
    length :: (Foldable t, Backprop (t a), Num b, Reifies s W) => BVar s (t a) -> BVar s b
    """  #48 (line in Coconut source)
    return _coconut_tail_call_of(liftOp1)(op1(lambda xs: (len(elements(xs)), lambda _: zero(xs))), v)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #45 (line in Coconut source)


def _extreme(best: _coconut.typing.Callable[[_coconut.typing.Iterable[T.Any]], T.Any], xs: T.Any) -> T.Any:  #52 (line in Coconut source)
    _coconut_where_m_0 = best(elements(xs))  #54 (line in Coconut source)


    return (_coconut_where_m_0, lambda d: refilled(xs, [d if x == _coconut_where_m_0 else zero(x) for x in elements(xs)]))  #53 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_extreme)  #52 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def minimum(v: T.Any) -> BVar[T.Any]:  #57 (line in Coconut source)
    """
    minimum ::
        (Foldable t, Functor t, Backprop a, Ord a, Backprop (t a), Reifies s W) =>
            BVar s (t a) -> BVar s a
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(liftOp1)(op1(_coconut_partial(_extreme, min)), v)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #57 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def maximum(v: T.Any) -> BVar[T.Any]:  #66 (line in Coconut source)
    """
    maximum ::
        (Foldable t, Functor t, Backprop a, Ord a, Backprop (t a), Reifies s W) =>
            BVar s (t a) -> BVar s a
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(liftOp1)(op1(_coconut_partial(_extreme, max)), v)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum)  #66 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def toList(v: T.Any) -> T.List[BVar[T.Any]]:  #75 (line in Coconut source)
    """
    toList :: (Traversable t, Backprop a, Reifies s W) => BVar s (t a) -> [BVar s a]
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(elements)(sequenceVar(v))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #75 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def fmap(func: _coconut.typing.Callable[[BVar[T.Any]], T.Any], v: T.Any) -> BVar[T.Any]:  #82 (line in Coconut source)
    """
    fmap ::
        (Traversable f, Backprop a, Backprop b, Reifies s W) =>
            (BVar s a -> BVar s b) -> BVar s (f a) -> BVar s (f b)
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(collectVar)(_C.fmap(func, sequenceVar(v)))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmap)  #82 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def fmapConst(x: T.Any, v: T.Any) -> BVar[T.Any]:  #91 (line in Coconut source)
    """
    fmapConst ::
        (Functor f, Foldable f, Backprop b, Backprop (f a), Reifies s W) =>
            BVar s b -> BVar s (f a) -> BVar s (f b)
    """  #96 (line in Coconut source)
    if TYPE_CHECKING:  #97 (line in Coconut source)
        _coconut_lambda_0 = (  #98 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #97 (line in Coconut source)
            _constant(xs, y), lambda d: [reduce(add, elements(d), zero(y)), zero(xs)])) for  #98 (line in Coconut source)
            [y, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #97 (line in Coconut source)
    else:  #97 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #97 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)
            if TYPE_CHECKING:  #97 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #97 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut.unmatched  #97 (line in Coconut source)
                y = _coconut.unmatched  #97 (line in Coconut source)
                xs = _coconut.unmatched  #97 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #97 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ([y, xs])', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #97 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #97 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ([y, xs])', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_0[0]  #97 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_match_temp_0[1]  #97 (line in Coconut source)
            if _coconut_match_kwargs:  #97 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ([y, xs])', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)
            y = _coconut_match_set_name_y  #97 (line in Coconut source)
            xs = _coconut_match_set_name_xs  #97 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #97 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ([y, xs])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #97 (line in Coconut source)
            return (_constant(xs, y), lambda d: [reduce(add, elements(d), zero(y)), zero(xs)])  #98 (line in Coconut source)

    return _coconut_tail_call_of(liftOp2)(Op(((lambda _coconut_lambda_arg_0: ([((  #97 (line in Coconut source)
        _constant(xs, y), lambda d: [reduce(add, elements(d), zero(y)), zero(xs)])) for  #98 (line in Coconut source)
        [y, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #97 (line in Coconut source)
        , x, v)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConst)  #91 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def pure(x: T.Any, like: T.Any) -> BVar[T.Any]:  #102 (line in Coconut source)
    """
    pure :: (Foldable t, Applicative t, Backprop a, Reifies s W) => BVar s a -> BVar s (t a)
    -- in the container that like is
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(fmapConst)(x, constVar((_C.asTypeOf)(_C.pure(None), like)))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pure)  #102 (line in Coconut source)


def foldr(func: _coconut.typing.Callable[[BVar[T.Any], T.Any], T.Any], x: T.Any, v: T.Any) -> T.Any:  #110 (line in Coconut source)
    """
    foldr ::
        (Traversable t, Backprop a, Reifies s W) =>
            (BVar s a -> BVar s b -> BVar s b) -> BVar s b -> BVar s (t a) -> BVar s b
    """  #115 (line in Coconut source)
    return reduce(lambda so_far, y: func(y, so_far), toList(v)[::-1], x)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr)  #110 (line in Coconut source)


def foldl_(func: _coconut.typing.Callable[[T.Any, BVar[T.Any]], T.Any], x: T.Any, v: T.Any) -> T.Any:  #119 (line in Coconut source)
    """
    foldl' ::
        (Traversable t, Backprop a, Reifies s W) =>
            (BVar s b -> BVar s a -> BVar s b) -> BVar s b -> BVar s (t a) -> BVar s b
    """  #124 (line in Coconut source)
    return reduce(func, toList(v), x)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl_)  #119 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def traverse(func: _coconut.typing.Callable[[BVar[T.Any]], T.Any], v: T.Any) -> BVar[T.Any]:  #128 (line in Coconut source)
    """
    traverse ::
        (Traversable t, Applicative f, Foldable f, …) =>
            (BVar s a -> f (BVar s b)) -> BVar s (t a) -> BVar s (f (t b))
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(joinBV)(_F.traverse(func, sequenceVar(v)))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverse)  #128 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def liftA2(  #137 (line in Coconut source)
    func: _coconut.typing.Callable[[BVar[T.Any], BVar[T.Any]], T.Any],  #138 (line in Coconut source)
    v: T.Any,  #139 (line in Coconut source)
    w: T.Any  #140 (line in Coconut source)
    ) -> BVar[T.Any]:  #141 (line in Coconut source)
    """
    liftA2 ::
        (Traversable f, Applicative f, …) =>
            (BVar s a -> BVar s b -> BVar s c) -> BVar s (f a) -> BVar s (f b) -> BVar s (f c)
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(collectVar)(_C.liftA2(func, sequenceVar(v), sequenceVar(w)))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA2)  #137 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def liftA3(  #150 (line in Coconut source)
    func: _coconut.typing.Callable[[BVar[T.Any], BVar[T.Any], BVar[T.Any]], T.Any],  #151 (line in Coconut source)
    v: T.Any,  #152 (line in Coconut source)
    w: T.Any,  #153 (line in Coconut source)
    u: T.Any  #154 (line in Coconut source)
    ) -> BVar[T.Any]:  #155 (line in Coconut source)
    """
    liftA3 ::
        (Traversable f, Applicative f, …) =>
            (BVar s a -> BVar s b -> BVar s c -> BVar s d)
                -> BVar s (f a) -> BVar s (f b) -> BVar s (f c) -> BVar s (f d)
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(collectVar)(_C.liftA3(func, sequenceVar(v), sequenceVar(w), sequenceVar(u)))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA3)  #150 (line in Coconut source)


def mapAccumL(  #165 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, BVar[T.Any]], (_coconut.typing.Tuple[T.Any, T.Any])],  #166 (line in Coconut source)
    state: T.Any,  #167 (line in Coconut source)
    v: T.Any) -> (  #168 (line in Coconut source)
    _coconut.typing.Tuple[T.Any, BVar[T.Any]]):  #169 (line in Coconut source)
    """
    mapAccumL ::
        (Traversable t, Backprop b, Backprop c, Reifies s W) =>
            (BVar s a -> BVar s b -> (BVar s a, BVar s c)) -> BVar s a -> BVar s (t b)
                -> (BVar s a, BVar s (t c))
    """  #175 (line in Coconut source)
    _coconut_where_after_0, _coconut_where_ys_0 = _T.mapAccumL(func, state, sequenceVar(v))  #177 (line in Coconut source)


    return (_coconut_where_after_0, collectVar(_coconut_where_ys_0))  #176 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumL)  #165 (line in Coconut source)


def mapAccumR(  #180 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, BVar[T.Any]], (_coconut.typing.Tuple[T.Any, T.Any])],  #181 (line in Coconut source)
    state: T.Any,  #182 (line in Coconut source)
    v: T.Any) -> (  #183 (line in Coconut source)
    _coconut.typing.Tuple[T.Any, BVar[T.Any]]):  #184 (line in Coconut source)
    """
    mapAccumR ::
        (Traversable t, Backprop b, Backprop c, Reifies s W) =>
            (BVar s a -> BVar s b -> (BVar s a, BVar s c)) -> BVar s a -> BVar s (t b)
                -> (BVar s a, BVar s (t c))
    """  #190 (line in Coconut source)
    _coconut_where_after_1, _coconut_where_ys_1 = _T.mapAccumR(func, state, sequenceVar(v))  #192 (line in Coconut source)


    return (_coconut_where_after_1, collectVar(_coconut_where_ys_1))  #191 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumR)  #180 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def realToFrac(v: T.Any) -> BVar[float]:  #195 (line in Coconut source)
    """
    realToFrac ::
        (Backprop a, Fractional a, Real a, Fractional b, Real b, Reifies s W) => BVar s a -> BVar s b
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(liftOp1)(op1(_as_float), v)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(realToFrac)  #195 (line in Coconut source)


def _as_float(x: T.Any) -> (_coconut.typing.Tuple[float, T.Any]):  #203 (line in Coconut source)
    return (float(x), type(x))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_float)  #203 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def round(v: T.Any) -> BVar[int]:  #206 (line in Coconut source)
    """
    round :: (RealFrac a, Integral b, Reifies s W) => BVar s a -> BVar s b
    -- the gradient goes through as if it hadn't been rounded
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of(liftOp1)(opIso(_rounded, float), v)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(round)  #206 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def _rounded(x: T.Any) -> int:  #214 (line in Coconut source)
    return _coconut_tail_call_of(getattr(x, "__round__"))()  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rounded)  #214 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def fromIntegral(v: T.Any) -> BVar[float]:  #217 (line in Coconut source)
    """
    fromIntegral :: (Backprop a, Integral a, Integral b, Reifies s W) => BVar s a -> BVar s b
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(liftOp1)(opIso(float, ident), v)  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromIntegral)  #217 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def coerce(there: T.Any, back: T.Any, v: T.Any) -> BVar[T.Any]:  #224 (line in Coconut source)
    """
    coerce :: Coercible a b => BVar s a -> BVar s b
    -- there is the type to go to, and back the one that v is of
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(liftOp1)(opCoerce(there, back), v)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coerce)  #224 (line in Coconut source)


__all__ = [  #232 (line in Coconut source)
    "sum",  #233 (line in Coconut source)
    "product",  #234 (line in Coconut source)
    "length",  #235 (line in Coconut source)
    "minimum",  #236 (line in Coconut source)
    "maximum",  #237 (line in Coconut source)
    "toList",  #238 (line in Coconut source)
    "fmap",  #239 (line in Coconut source)
    "fmapConst",  #240 (line in Coconut source)
    "pure",  #241 (line in Coconut source)
    "foldr",  #242 (line in Coconut source)
    "foldl_",  #243 (line in Coconut source)
    "traverse",  #244 (line in Coconut source)
    "liftA2",  #245 (line in Coconut source)
    "liftA3",  #246 (line in Coconut source)
    "mapAccumL",  #247 (line in Coconut source)
    "mapAccumR",  #248 (line in Coconut source)
    "realToFrac",  #249 (line in Coconut source)
    "round",  #250 (line in Coconut source)
    "fromIntegral",  #251 (line in Coconut source)
    "coerce"]  #252 (line in Coconut source)
