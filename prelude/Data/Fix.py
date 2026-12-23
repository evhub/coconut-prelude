#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8b4a1011

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/Data/Fix.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Fix (the data-fix package): the types that recursive data types are the fixed
points of functors as, and folds and unfolds between them.

    # expressions, whose subexpressions are an A:
    data Lit[A](n: int)
    data Add[A](x: A, y: A)
    deriving("Functor", "Foldable", "Traversable")(Lit, Add)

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
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #22 (line in Coconut source)

from prelude.base.classes import bind  #24 (line in Coconut source)
from prelude.base.classes import fmap  #24 (line in Coconut source)
from prelude.base.foldable import traverse  #25 (line in Coconut source)
from prelude.Data.Functor.Foldable import Fix  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Functor.Foldable import ana  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Functor.Foldable import cata  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Functor.Foldable import hylo  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Functor.Foldable import refold  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.Functor.Foldable import unFix  # NOQA (re-exported)  #26 (line in Coconut source)


if TYPE_CHECKING:  #29 (line in Coconut source)
    _Algebra = _coconut.TypeAliasType("_Algebra", '_coconut.typing.Callable[[T.Any], T.Any]')  # type: _coconut.typing.TypeAlias  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    _Algebra = _coconut_type_alias('_Algebra', '_coconut.typing.Callable[[T.Any], T.Any]', _coconut.globals())  #29 (line in Coconut source)



@_coconut_tco  #32 (line in Coconut source)
def foldFix(alg: _Algebra, t: Fix) -> T.Any:  #32 (line in Coconut source)
    """
    foldFix :: Functor f => (f a -> a) -> Fix f -> a
    -- replaces every layer, starting from the innermost
    """  #36 (line in Coconut source)
    return _coconut_tail_call_of(hylo)(alg, unFix, t)  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldFix)  #32 (line in Coconut source)


@_coconut_tco  #40 (line in Coconut source)
def unfoldFix(coalg: _Algebra, seed: T.Any) -> Fix:  #40 (line in Coconut source)
    """
    unfoldFix :: Functor f => (a -> f a) -> a -> Fix f
    -- makes a layer from the seed, and then from each seed in it
    """  #44 (line in Coconut source)
    return _coconut_tail_call_of(hylo)(Fix, coalg, seed)  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldFix)  #40 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def hoistFix(nat: _coconut.typing.Callable[[T.Any], T.Any], t: Fix) -> Fix:  #48 (line in Coconut source)
    """
    hoistFix :: Functor f => (forall a. f a -> g a) -> Fix f -> Fix g
    -- applies nat to every layer
    """  #52 (line in Coconut source)
    return _coconut_tail_call_of(hylo)(_coconut_base_compose(nat, (Fix, 0, False)), unFix, t)  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistFix)  #48 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def hoistFix_(nat: _coconut.typing.Callable[[T.Any], T.Any], t: Fix) -> Fix:  #56 (line in Coconut source)
    """
    hoistFix' :: Functor g => (forall a. f a -> g a) -> Fix f -> Fix g
    -- hoistFix, which maps over the layers that nat makes, rather than the ones it's given
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(hylo)(Fix, _coconut_base_compose(unFix, (nat, 0, False)), t)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistFix_)  #56 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def wrapFix(layer: T.Any) -> Fix:  #64 (line in Coconut source)
    """
    wrapFix :: f (Fix f) -> Fix f
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(Fix)(layer)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrapFix)  #64 (line in Coconut source)


def unwrapFix(t: Fix) -> T.Any:  #71 (line in Coconut source)
    """
    unwrapFix :: Fix f -> f (Fix f)
    """  #74 (line in Coconut source)
    return t.unFix  #75 (line in Coconut source)


# With effects:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unwrapFix)  #71 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def refoldM(alg: _Algebra, coalg: _Algebra, seed: T.Any) -> T.Any:  #81 (line in Coconut source)
    """
    refoldM :: (Monad m, Traversable t) => (t b -> m b) -> (a -> m (t a)) -> a -> m b
    -- unfolds and folds at once, with the effects of both
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(bind)(coalg(seed), lambda layer: bind(traverse(_coconut_partial(refoldM, alg, coalg), layer), alg))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(refoldM)  #81 (line in Coconut source)


if TYPE_CHECKING:  #89 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    def foldFixM(alg: _Algebra, t: Fix) -> T.Any:  #89 (line in Coconut source)
        """
    foldFixM :: (Monad m, Traversable t) => (t a -> m a) -> Fix t -> m a
    -- foldFix, with effects
    """  #89 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Fix, 'Fix', 1)  # type: _coconut_matched_fields  #95 (line in Coconut source)
        if _coconut.isinstance(t, Fix):  #95 (line in Coconut source)
            layer = _coconut.fields_of(Fix)(t)[0]  #95 (line in Coconut source)
            return bind(traverse(_coconut_partial(foldFixM, alg), layer), alg)  #95 (line in Coconut source)


        raise _coconut.NotImplementedError  #89 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(alg: _Algebra, t: Fix) -> None:  #89 (line in Coconut source)
        if _coconut.isinstance(t, _coconut.unhandled_data_type(Fix, 1)[0] or Fix):  #89 (line in Coconut source)
            pass  #89 (line in Coconut source)
        else:  #89 (line in Coconut source)
            _coconut.match_must_be_total(t)  #89 (line in Coconut source)

else:  #89 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    @_coconut_match_params('2 alg, t', {"alg": '_Algebra', "t": 'Fix', "return": 'T.Any'})  #93 (line in Coconut source)
    def foldFixM(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #89 (line in Coconut source)
        """
    foldFixM :: (Monad m, Traversable t) => (t a -> m a) -> Fix t -> m a
    -- foldFix, with effects
    """  #89 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #89 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #89 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #89 (line in Coconut source)
        if not _coconut_match_check_0:  #95 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("alg" not in _coconut_match_kwargs):  #95 (line in Coconut source)
                _coconut_match_set_name_alg = _coconut_match_args[0]  #95 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #95 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Fix):  #95 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Fix, 'Fix', 1)  # type: _coconut_matched_fields  #95 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #95 (line in Coconut source)
                        _coconut_match_set_name_layer = _coconut_match_temp_1[0]  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_0 = True  #95 (line in Coconut source)
            if _coconut_match_check_0:  #95 (line in Coconut source)
                alg = _coconut_match_set_name_alg  #95 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #95 (line in Coconut source)

                return _coconut_tail_call_of(bind)(traverse(_coconut_partial(foldFixM, alg), layer), alg)  #95 (line in Coconut source)



        if _coconut_match_check_0 is False:  #89 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def foldFixM:', _coconut_match_args, _coconut_match_kwargs)  #89 (line in Coconut source)




@_coconut_tco  #98 (line in Coconut source)
def unfoldFixM(coalg: _Algebra, seed: T.Any) -> T.Any:  #98 (line in Coconut source)
    """
    unfoldFixM :: (Monad m, Traversable t) => (a -> m (t a)) -> a -> m (Fix t)
    -- unfoldFix, with effects
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(bind)(coalg(seed), lambda layer: fmap(Fix, traverse(_coconut_partial(unfoldFixM, coalg), layer)))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldFixM)  #98 (line in Coconut source)


cataM = foldFixM  #106 (line in Coconut source)

anaM = unfoldFixM  #108 (line in Coconut source)

hyloM = refoldM  #110 (line in Coconut source)


# Mu:


class Mu(_coconut.typing.NamedTuple("Mu", [("unMu", '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]')])):  #116 (line in Coconut source)
    """
    newtype Mu f = Mu {unMu :: forall a. (f a -> a) -> a}
    -- a structure, as what folds it
    """  #120 (line in Coconut source)

    __slots__ = ()  #116 (line in Coconut source)
    _coconut_is_data = True  #116 (line in Coconut source)
    __match_args__ = ('unMu',)  #116 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #116 (line in Coconut source)
    if not TYPE_CHECKING:  #116 (line in Coconut source)
        unMu: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]  #116 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #116 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #116 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #116 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #116 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unMu,) = _coconut.data_field_getters(1)  #116 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #116 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #122 (line in Coconut source)
        return (isinstance)(other, Mu) and foldMu(Fix, self) == foldMu(Fix, other)  #122 (line in Coconut source)


    def __hash__(self) -> int:  #124 (line in Coconut source)
        return hash((Mu, foldMu(Fix, self)))  #124 (line in Coconut source)


    def __repr__(self) -> str:  #126 (line in Coconut source)
        return f"unfoldMu(unFix, {foldMu(Fix, self)!r})"  #126 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unMu',))  #126 (line in Coconut source)

@_coconut_tco  #129 (line in Coconut source)
def foldMu(alg: _Algebra, t: Mu) -> T.Any:  #129 (line in Coconut source)
    """
    foldMu :: (f a -> a) -> Mu f -> a
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(t.unMu)(alg)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMu)  #129 (line in Coconut source)


def unfoldMu(coalg: _Algebra, seed: T.Any) -> Mu:  #136 (line in Coconut source)
    """
    unfoldMu :: Functor f => (a -> f a) -> a -> Mu f
    """  #139 (line in Coconut source)
    return Mu(lambda alg: hylo(alg, coalg, seed))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldMu)  #136 (line in Coconut source)


def hoistMu(nat: _coconut.typing.Callable[[T.Any], T.Any], t: Mu) -> Mu:  #143 (line in Coconut source)
    """
    hoistMu :: (forall a. f a -> g a) -> Mu f -> Mu g
    """  #146 (line in Coconut source)
    return Mu(lambda alg: t.unMu(_coconut_base_compose(nat, (alg, 0, False))))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistMu)  #143 (line in Coconut source)


def wrapMu(layer: T.Any) -> Mu:  #150 (line in Coconut source)
    """
    wrapMu :: Functor f => f (Mu f) -> Mu f
    """  #153 (line in Coconut source)
    return Mu(lambda alg: alg(fmap(_coconut_partial(foldMu, alg), layer)))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrapMu)  #150 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def unwrapMu(t: Mu) -> T.Any:  #157 (line in Coconut source)
    """
    unwrapMu :: Functor f => Mu f -> f (Mu f)
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(foldMu)(_coconut_partial(fmap, wrapMu), t)  #161 (line in Coconut source)


# Nu:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unwrapMu)  #157 (line in Coconut source)


class Nu(_coconut.typing.NamedTuple("Nu", [("step", '_coconut.typing.Callable[[T.Any], T.Any]'), ("seed", 'T.Any')])):  #167 (line in Coconut source)
    """
    data Nu f = forall a. Nu (a -> f a) a
    -- a structure, as what unfolds it
    """  #171 (line in Coconut source)

    __slots__ = ()  #167 (line in Coconut source)
    _coconut_is_data = True  #167 (line in Coconut source)
    __match_args__ = ('step', 'seed')  #167 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #167 (line in Coconut source)
    if not TYPE_CHECKING:  #167 (line in Coconut source)
        step: _coconut.typing.Callable[[T.Any], T.Any]  #167 (line in Coconut source)
        seed: T.Any  #167 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #167 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #167 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #167 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #167 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (step, seed,) = _coconut.data_field_getters(2)  #167 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #167 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #173 (line in Coconut source)
        return (isinstance)(other, Nu) and foldNu(Fix, self) == foldNu(Fix, other)  #173 (line in Coconut source)


    def __hash__(self) -> int:  #175 (line in Coconut source)
        return hash((Nu, foldNu(Fix, self)))  #175 (line in Coconut source)


    def __repr__(self) -> str:  #177 (line in Coconut source)
        return "<Nu>"  #177 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('step', 'seed'))  #177 (line in Coconut source)

@_coconut_tco  #180 (line in Coconut source)
def foldNu(alg: _Algebra, t: Nu) -> T.Any:  #180 (line in Coconut source)
    """
    foldNu :: Functor f => (f a -> a) -> Nu f -> a
    -- which only ends if the structure does
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(hylo)(alg, t.step, t.seed)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldNu)  #180 (line in Coconut source)


def unfoldNu(coalg: _Algebra, seed: T.Any) -> Nu:  #188 (line in Coconut source)
    """
    unfoldNu :: (a -> f a) -> a -> Nu f
    """  #191 (line in Coconut source)
    return Nu(coalg, seed)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldNu)  #188 (line in Coconut source)


def hoistNu(nat: _coconut.typing.Callable[[T.Any], T.Any], t: Nu) -> Nu:  #195 (line in Coconut source)
    """
    hoistNu :: (forall a. f a -> g a) -> Nu f -> Nu g
    """  #198 (line in Coconut source)
    return Nu(_coconut_base_compose(t.step, (nat, 0, False)), t.seed)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistNu)  #195 (line in Coconut source)


def wrapNu(layer: T.Any) -> Nu:  #202 (line in Coconut source)
    """
    wrapNu :: Functor f => f (Nu f) -> Nu f
    """  #205 (line in Coconut source)
    return Nu(_coconut_partial(fmap, unwrapNu), layer)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrapNu)  #202 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def unwrapNu(t: Nu) -> T.Any:  #209 (line in Coconut source)
    """
    unwrapNu :: Functor f => Nu f -> f (Nu f)
    -- the first layer, with what's below it still to be unfolded
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_partial(Nu, t.step), t.step(t.seed))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unwrapNu)  #209 (line in Coconut source)


__all__ = [  #217 (line in Coconut source)
    "Fix",  #218 (line in Coconut source)
    "ana",  #219 (line in Coconut source)
    "cata",  #220 (line in Coconut source)
    "hylo",  #221 (line in Coconut source)
    "refold",  #222 (line in Coconut source)
    "unFix",  #223 (line in Coconut source)
    "foldFix",  #224 (line in Coconut source)
    "unfoldFix",  #225 (line in Coconut source)
    "hoistFix",  #226 (line in Coconut source)
    "hoistFix_",  #227 (line in Coconut source)
    "wrapFix",  #228 (line in Coconut source)
    "unwrapFix",  #229 (line in Coconut source)
    "refoldM",  #230 (line in Coconut source)
    "foldFixM",  #231 (line in Coconut source)
    "unfoldFixM",  #232 (line in Coconut source)
    "cataM",  #233 (line in Coconut source)
    "anaM",  #234 (line in Coconut source)
    "hyloM",  #235 (line in Coconut source)
    "Mu",  #236 (line in Coconut source)
    "foldMu",  #237 (line in Coconut source)
    "unfoldMu",  #238 (line in Coconut source)
    "hoistMu",  #239 (line in Coconut source)
    "wrapMu",  #240 (line in Coconut source)
    "unwrapMu",  #241 (line in Coconut source)
    "Nu",  #242 (line in Coconut source)
    "foldNu",  #243 (line in Coconut source)
    "unfoldNu",  #244 (line in Coconut source)
    "hoistNu",  #245 (line in Coconut source)
    "wrapNu",  #246 (line in Coconut source)
    "unwrapNu"]  #247 (line in Coconut source)
