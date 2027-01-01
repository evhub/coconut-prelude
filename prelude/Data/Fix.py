#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x269c2c82

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Data/Fix.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Fix (the data-fix package): the types that recursive data types are the fixed
points of functors as, and folds and unfolds between them.

    # expressions, whose subexpressions are an A:
    @deriving(Functor, Foldable, Traversable)
    data Lit[A](n: int)
    @deriving(Functor, Foldable, Traversable)
    data Add[A](x: A, y: A)

    case def value:
        case(Lit(n)) = n
        case(Add(x, y)) = x + y

    foldFix(value, Fix(Add(Fix(Lit(1)), Fix(Lit(2))))) == 3

Fix holds the layers, Mu is its own fold, and Nu is its own unfold, so it can go on
forever. Data.Functor.Foldable has many more ways to fold, which work on lists,
trees, and types of your own as well as on Fix; the folds here are the same ones, and
don't overflow the stack either.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #23 (line in Coconut source)
    import typing as T  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    try:  #23 (line in Coconut source)
        T = _coconut.typing  #23 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #23 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #23 (line in Coconut source)

from prelude.base.classes import bind  #25 (line in Coconut source)
from prelude.base.classes import fmap  #25 (line in Coconut source)
from prelude.base.foldable import traverse  #26 (line in Coconut source)
from prelude.Data.Functor.Foldable import Fix  #27 (line in Coconut source)
from prelude.Data.Functor.Foldable import ana  #27 (line in Coconut source)
from prelude.Data.Functor.Foldable import cata  #27 (line in Coconut source)
from prelude.Data.Functor.Foldable import hylo  #27 (line in Coconut source)
from prelude.Data.Functor.Foldable import refold  #27 (line in Coconut source)
from prelude.Data.Functor.Foldable import unFix  #27 (line in Coconut source)


if TYPE_CHECKING:  #30 (line in Coconut source)
    _Algebra = _coconut.TypeAliasType("_Algebra", '_coconut.typing.Callable[[T.Any], T.Any]')  # type: _coconut.typing.TypeAlias  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    _Algebra = _coconut_type_alias('_Algebra', '_coconut.typing.Callable[[T.Any], T.Any]', _coconut.globals())  #30 (line in Coconut source)



@_coconut_tco  #33 (line in Coconut source)
def foldFix(alg: _Algebra, t: Fix) -> T.Any:  #33 (line in Coconut source)
    """
    foldFix :: Functor f => (f a -> a) -> Fix f -> a
    -- replaces every layer, starting from the innermost
    """  #37 (line in Coconut source)
    return _coconut_tail_call_of(hylo)(alg, unFix, t)  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldFix)  #33 (line in Coconut source)


@_coconut_tco  #41 (line in Coconut source)
def unfoldFix(coalg: _Algebra, seed: T.Any) -> Fix:  #41 (line in Coconut source)
    """
    unfoldFix :: Functor f => (a -> f a) -> a -> Fix f
    -- makes a layer from the seed, and then from each seed in it
    """  #45 (line in Coconut source)
    return _coconut_tail_call_of(hylo)(Fix, coalg, seed)  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldFix)  #41 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def hoistFix(nat: _coconut.typing.Callable[[T.Any], T.Any], t: Fix) -> Fix:  #49 (line in Coconut source)
    """
    hoistFix :: Functor f => (forall a. f a -> g a) -> Fix f -> Fix g
    -- applies nat to every layer
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(hylo)(_coconut_base_compose(nat, (Fix, 0, False)), unFix, t)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistFix)  #49 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def hoistFix_(nat: _coconut.typing.Callable[[T.Any], T.Any], t: Fix) -> Fix:  #57 (line in Coconut source)
    """
    hoistFix' :: Functor g => (forall a. f a -> g a) -> Fix f -> Fix g
    -- hoistFix, which maps over the layers that nat makes, rather than the ones it's given
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(hylo)(Fix, _coconut_base_compose(unFix, (nat, 0, False)), t)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistFix_)  #57 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def wrapFix(layer: T.Any) -> Fix:  #65 (line in Coconut source)
    """
    wrapFix :: f (Fix f) -> Fix f
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(Fix)(layer)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrapFix)  #65 (line in Coconut source)


def unwrapFix(t: Fix) -> T.Any:  #72 (line in Coconut source)
    """
    unwrapFix :: Fix f -> f (Fix f)
    """  #75 (line in Coconut source)
    return t.unFix  #76 (line in Coconut source)


# With effects:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unwrapFix)  #72 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def refoldM(alg: _Algebra, coalg: _Algebra, seed: T.Any) -> T.Any:  #82 (line in Coconut source)
    """
    refoldM :: (Monad m, Traversable t) => (t b -> m b) -> (a -> m (t a)) -> a -> m b
    -- unfolds and folds at once, with the effects of both
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(bind)(coalg(seed), lambda layer: bind(traverse(_coconut_partial(refoldM, alg, coalg), layer), alg))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(refoldM)  #82 (line in Coconut source)


if TYPE_CHECKING:  #90 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    def foldFixM(alg: _Algebra, t: Fix) -> T.Any:  #90 (line in Coconut source)
        """
    foldFixM :: (Monad m, Traversable t) => (t a -> m a) -> Fix t -> m a
    -- foldFix, with effects
    """  #90 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #90 (line in Coconut source)
            if _coconut.isinstance(t, _coconut.unhandled_data_type(Fix, 1)[0] or Fix):  #90 (line in Coconut source)
                pass  #90 (line in Coconut source)
            else:  #90 (line in Coconut source)
                _coconut.match_must_be_total(t)  #90 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Fix, 'Fix', 1)  # type: _coconut_matched_fields  #96 (line in Coconut source)
        if _coconut.isinstance(t, Fix):  #96 (line in Coconut source)
            layer = _coconut.data_fields_tuple(_coconut.fields_of(Fix)(t))[0]  #96 (line in Coconut source)
            return bind(traverse(_coconut_partial(foldFixM, alg), layer), alg)  #96 (line in Coconut source)


        raise _coconut.NotImplementedError  #90 (line in Coconut source)
else:  #90 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    @_coconut_match_params('2 alg, t', {"alg": '_Algebra', "t": 'Fix', "return": 'T.Any'})  #90 (line in Coconut source)
    def foldFixM(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #90 (line in Coconut source)
        """
    foldFixM :: (Monad m, Traversable t) => (t a -> m a) -> Fix t -> m a
    -- foldFix, with effects
    """  #90 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #90 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #90 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #90 (line in Coconut source)
        if not _coconut_match_check_0:  #96 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("alg" not in _coconut_match_kwargs):  #96 (line in Coconut source)
                _coconut_match_set_name_alg = _coconut_match_args[0]  #96 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #96 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Fix if TYPE_CHECKING or _coconut_type(Fix) is _coconut_type else _coconut_checkable(Fix)):  #96 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Fix, 'Fix', 1)  # type: _coconut_matched_fields  #96 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #96 (line in Coconut source)
                        _coconut_match_set_name_layer = _coconut_match_temp_1[0]  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_0 = True  #96 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #96 (line in Coconut source)
                        _coconut_match_check_0 = None  #96 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Fix, 'Fix', 1, ())  #96 (line in Coconut source)
            if _coconut_match_check_0:  #96 (line in Coconut source)
                alg = _coconut_match_set_name_alg  #96 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #96 (line in Coconut source)

                return _coconut_tail_call_of(bind)(traverse(_coconut_partial(foldFixM, alg), layer), alg)  #96 (line in Coconut source)



        if not _coconut_match_check_0:  #90 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def foldFixM', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #90 (line in Coconut source)




@_coconut_tco  #99 (line in Coconut source)
def unfoldFixM(coalg: _Algebra, seed: T.Any) -> T.Any:  #99 (line in Coconut source)
    """
    unfoldFixM :: (Monad m, Traversable t) => (a -> m (t a)) -> a -> m (Fix t)
    -- unfoldFix, with effects
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(bind)(coalg(seed), lambda layer: fmap(Fix, traverse(_coconut_partial(unfoldFixM, coalg), layer)))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldFixM)  #99 (line in Coconut source)


cataM = foldFixM  #107 (line in Coconut source)

anaM = unfoldFixM  #109 (line in Coconut source)

hyloM = refoldM  #111 (line in Coconut source)


# Mu:


class Mu(_coconut.NamedTuple("Mu", [("unMu", '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]')])):  #117 (line in Coconut source)
    """
    newtype Mu f = Mu {unMu :: forall a. (f a -> a) -> a}
    -- a structure, as what folds it
    """  #121 (line in Coconut source)

    __slots__ = ()  #117 (line in Coconut source)
    _coconut_is_data = True  #117 (line in Coconut source)
    __match_args__ = ('unMu',)  #117 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #117 (line in Coconut source)
    if not TYPE_CHECKING:  #117 (line in Coconut source)
        unMu: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]  #117 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #117 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #117 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #117 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #117 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unMu,) = _coconut.data_field_getters(1)  #117 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #117 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #123 (line in Coconut source)
        return ((_coconut.isinstance)(other, Mu) and foldMu(Fix, self) == foldMu(Fix, other))  #124 (line in Coconut source)


    def __hash__(self) -> int:  #127 (line in Coconut source)
        return hash((Mu, foldMu(Fix, self)))  #127 (line in Coconut source)


    def __repr__(self) -> str:  #129 (line in Coconut source)
        return f"unfoldMu(unFix, {foldMu(Fix, self)!r})"  #129 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unMu',))  #129 (line in Coconut source)

@_coconut_tco  #132 (line in Coconut source)
def foldMu(alg: _Algebra, t: Mu) -> T.Any:  #132 (line in Coconut source)
    """
    foldMu :: (f a -> a) -> Mu f -> a
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(t.unMu)(alg)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMu)  #132 (line in Coconut source)


def unfoldMu(coalg: _Algebra, seed: T.Any) -> Mu:  #139 (line in Coconut source)
    """
    unfoldMu :: Functor f => (a -> f a) -> a -> Mu f
    """  #142 (line in Coconut source)
    return Mu(lambda alg: hylo(alg, coalg, seed))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldMu)  #139 (line in Coconut source)


def hoistMu(nat: _coconut.typing.Callable[[T.Any], T.Any], t: Mu) -> Mu:  #146 (line in Coconut source)
    """
    hoistMu :: (forall a. f a -> g a) -> Mu f -> Mu g
    """  #149 (line in Coconut source)
    return Mu(lambda alg: t.unMu(_coconut_base_compose(nat, (alg, 0, False))))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistMu)  #146 (line in Coconut source)


def wrapMu(layer: T.Any) -> Mu:  #153 (line in Coconut source)
    """
    wrapMu :: Functor f => f (Mu f) -> Mu f
    """  #156 (line in Coconut source)
    return Mu(lambda alg: alg(fmap(_coconut_partial(foldMu, alg), layer)))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrapMu)  #153 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def unwrapMu(t: Mu) -> T.Any:  #160 (line in Coconut source)
    """
    unwrapMu :: Functor f => Mu f -> f (Mu f)
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(foldMu)(_coconut_partial(fmap, wrapMu), t)  #164 (line in Coconut source)


# Nu:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unwrapMu)  #160 (line in Coconut source)


class Nu(_coconut.NamedTuple("Nu", [("step", '_coconut.typing.Callable[[T.Any], T.Any]'), ("seed", 'T.Any')])):  #170 (line in Coconut source)
    """
    data Nu f = forall a. Nu (a -> f a) a
    -- a structure, as what unfolds it
    """  #174 (line in Coconut source)

    __slots__ = ()  #170 (line in Coconut source)
    _coconut_is_data = True  #170 (line in Coconut source)
    __match_args__ = ('step', 'seed')  #170 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #170 (line in Coconut source)
    if not TYPE_CHECKING:  #170 (line in Coconut source)
        step: _coconut.typing.Callable[[T.Any], T.Any]  #170 (line in Coconut source)
        seed: T.Any  #170 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #170 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #170 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #170 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #170 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (step, seed,) = _coconut.data_field_getters(2)  #170 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #170 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #176 (line in Coconut source)
        return ((_coconut.isinstance)(other, Nu) and foldNu(Fix, self) == foldNu(Fix, other))  #177 (line in Coconut source)


    def __hash__(self) -> int:  #180 (line in Coconut source)
        return hash((Nu, foldNu(Fix, self)))  #180 (line in Coconut source)


    def __repr__(self) -> str:  #182 (line in Coconut source)
        return "<Nu>"  #182 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('step', 'seed'))  #182 (line in Coconut source)

@_coconut_tco  #185 (line in Coconut source)
def foldNu(alg: _Algebra, t: Nu) -> T.Any:  #185 (line in Coconut source)
    """
    foldNu :: Functor f => (f a -> a) -> Nu f -> a
    -- which only ends if the structure does
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(hylo)(alg, t.step, t.seed)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldNu)  #185 (line in Coconut source)


def unfoldNu(coalg: _Algebra, seed: T.Any) -> Nu:  #193 (line in Coconut source)
    """
    unfoldNu :: (a -> f a) -> a -> Nu f
    """  #196 (line in Coconut source)
    return Nu(coalg, seed)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldNu)  #193 (line in Coconut source)


def hoistNu(nat: _coconut.typing.Callable[[T.Any], T.Any], t: Nu) -> Nu:  #200 (line in Coconut source)
    """
    hoistNu :: (forall a. f a -> g a) -> Nu f -> Nu g
    """  #203 (line in Coconut source)
    return Nu(_coconut_base_compose(t.step, (nat, 0, False)), t.seed)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistNu)  #200 (line in Coconut source)


def wrapNu(layer: T.Any) -> Nu:  #207 (line in Coconut source)
    """
    wrapNu :: Functor f => f (Nu f) -> Nu f
    """  #210 (line in Coconut source)
    return Nu(_coconut_partial(fmap, unwrapNu), layer)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrapNu)  #207 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def unwrapNu(t: Nu) -> T.Any:  #214 (line in Coconut source)
    """
    unwrapNu :: Functor f => Nu f -> f (Nu f)
    -- the first layer, with what's below it still to be unfolded
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_partial(Nu, t.step), t.step(t.seed))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unwrapNu)  #214 (line in Coconut source)


__all__ = [  #222 (line in Coconut source)
    "Fix",  #223 (line in Coconut source)
    "ana",  #224 (line in Coconut source)
    "cata",  #225 (line in Coconut source)
    "hylo",  #226 (line in Coconut source)
    "refold",  #227 (line in Coconut source)
    "unFix",  #228 (line in Coconut source)
    "foldFix",  #229 (line in Coconut source)
    "unfoldFix",  #230 (line in Coconut source)
    "hoistFix",  #231 (line in Coconut source)
    "hoistFix_",  #232 (line in Coconut source)
    "wrapFix",  #233 (line in Coconut source)
    "unwrapFix",  #234 (line in Coconut source)
    "refoldM",  #235 (line in Coconut source)
    "foldFixM",  #236 (line in Coconut source)
    "unfoldFixM",  #237 (line in Coconut source)
    "cataM",  #238 (line in Coconut source)
    "anaM",  #239 (line in Coconut source)
    "hyloM",  #240 (line in Coconut source)
    "Mu",  #241 (line in Coconut source)
    "foldMu",  #242 (line in Coconut source)
    "unfoldMu",  #243 (line in Coconut source)
    "hoistMu",  #244 (line in Coconut source)
    "wrapMu",  #245 (line in Coconut source)
    "unwrapMu",  #246 (line in Coconut source)
    "Nu",  #247 (line in Coconut source)
    "foldNu",  #248 (line in Coconut source)
    "unfoldNu",  #249 (line in Coconut source)
    "hoistNu",  #250 (line in Coconut source)
    "wrapNu",  #251 (line in Coconut source)
    "unwrapNu"]  #252 (line in Coconut source)
