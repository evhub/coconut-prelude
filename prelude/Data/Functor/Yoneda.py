#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3f201050

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Data/Functor/Yoneda.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Functor.Yoneda (the kan-extensions package): a Functor whose fmaps are
put together, and done at once by lowerYoneda.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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

from prelude.base.classes import Monadic  #8 (line in Coconut source)
from prelude.base.classes import alt  #8 (line in Coconut source)
from prelude.base.classes import ap  #8 (line in Coconut source)
from prelude.base.classes import asTypeOf  #8 (line in Coconut source)
from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import empty  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.foldable import maximum  #9 (line in Coconut source)
from prelude.base.foldable import minimum  #9 (line in Coconut source)
from prelude.base.foldable import toList  #9 (line in Coconut source)
from prelude.base.foldable import traverse  #9 (line in Coconut source)
from prelude.base.newtype import Wrapper  #10 (line in Coconut source)
from prelude.base.show import showsPrec  #11 (line in Coconut source)
from prelude.Control.Comonad import extend  #12 (line in Coconut source)
from prelude.Control.Comonad import extract  #12 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #13 (line in Coconut source)
from prelude.Data.Functor.Kan.Ran import Ran  #14 (line in Coconut source)
from prelude.Data.Functor.Rep import index  #15 (line in Coconut source)
from prelude.Data.Functor.Rep import tabulate  #15 (line in Coconut source)


if TYPE_CHECKING:  #18 (line in Coconut source)
    class _coconut_data_fields_Yoneda(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.NamedTuple("Yoneda", [("runYoneda", '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]')])):  #18 (line in Coconut source)
        pass  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    _coconut_data_fields_Yoneda = _coconut.NamedTuple("Yoneda", [("runYoneda", '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]')])  #18 (line in Coconut source)
class Yoneda(_coconut_data_fields_Yoneda, Wrapper, Monadic[T.Any]):  #18 (line in Coconut source)
    """
    newtype Yoneda f a = Yoneda {runYoneda :: forall b. (a -> b) -> f b}
    -- everything that f is, Yoneda f is too
    """  #22 (line in Coconut source)

    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('runYoneda',)  #18 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #18 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #18 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        runYoneda: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runYoneda,) = _coconut.data_field_getters(1)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #18 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #18 (line in Coconut source)
        __iter_getitem__ = None  #18 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Yoneda:  #24 (line in Coconut source)
        return Yoneda(  #24 (line in Coconut source)
            lambda k: self.runYoneda(_coconut_base_compose(func, (k, 0, False))))  #25 (line in Coconut source)


    @staticmethod  #28 (line in Coconut source)
    def __pure__(x: T.Any) -> Yoneda:  #29 (line in Coconut source)
        return Yoneda(lambda k: pure(k(x)))  #29 (line in Coconut source)


    def __ap__(self, other: Yoneda) -> Yoneda:  #31 (line in Coconut source)
        return Yoneda(lambda k: ap(self.runYoneda(lambda f: _coconut_base_compose(f, (k, 0, False))), lowerYoneda(other)))  #32 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[T.Any], Yoneda]) -> Yoneda:  #34 (line in Coconut source)
        return Yoneda(lambda k: bind(lowerYoneda(self), lambda x: ((asTypeOf)(func(x), self)).runYoneda(k)))  #35 (line in Coconut source)


    @staticmethod  #37 (line in Coconut source)
    def __empty__() -> Yoneda:  #38 (line in Coconut source)
        return Yoneda(const(empty))  #38 (line in Coconut source)


    def __alt__(self, other: Yoneda) -> Yoneda:  #40 (line in Coconut source)
        return Yoneda(  #40 (line in Coconut source)
            lambda k: alt(self.runYoneda(k), other.runYoneda(k)))  #41 (line in Coconut source)


    @staticmethod  #44 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    def __lift__(m: T.Any) -> Yoneda:  #45 (line in Coconut source)
        return _coconut_tail_call_of(liftYoneda)(m)  #45 (line in Coconut source)


    @_coconut_tco  #47 (line in Coconut source)
    def __extract__(self) -> T.Any:  #47 (line in Coconut source)
        return _coconut_tail_call_of(extract)(lowerYoneda(self))  #47 (line in Coconut source)


    @_coconut_tco  #49 (line in Coconut source)
    def __extend__(self, func: _coconut.typing.Callable[[Yoneda], T.Any]) -> Yoneda:  #49 (line in Coconut source)
        return _coconut_tail_call_of(liftYoneda)(  #49 (line in Coconut source)
            extend(_coconut_base_compose(liftYoneda, (func, 0, False)), lowerYoneda(self)))  #50 (line in Coconut source)


    @_coconut_tco  #53 (line in Coconut source)
    def __lower__(self) -> T.Any:  #53 (line in Coconut source)
        return _coconut_tail_call_of(lowerYoneda)(self)  #53 (line in Coconut source)


    @_coconut_tco  #55 (line in Coconut source)
    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #55 (line in Coconut source)
        return _coconut_tail_call_of(toList)(lowerYoneda(self))  #55 (line in Coconut source)


    @_coconut_tco  #57 (line in Coconut source)
    def __traverse__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #57 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(  #57 (line in Coconut source)
            liftYoneda, traverse(func, lowerYoneda(self)))  #58 (line in Coconut source)


    @_coconut_tco  #61 (line in Coconut source)
    def __indexRep__(self, position: T.Any) -> T.Any:  #61 (line in Coconut source)
        return _coconut_tail_call_of(index)(lowerYoneda(self), position)  #61 (line in Coconut source)


    @_coconut_tco  #63 (line in Coconut source)
    def __tabulate__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Yoneda:  #63 (line in Coconut source)
        return _coconut_tail_call_of(liftYoneda)(  #63 (line in Coconut source)
            tabulate(lowerYoneda(self), func))  #64 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #67 (line in Coconut source)
        return ((_coconut.isinstance)(other, Yoneda) and lowerYoneda(self) == lowerYoneda(other))  #68 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #71 (line in Coconut source)
        return lowerYoneda(self) < lowerYoneda(other)  #71 (line in Coconut source)


    def __le__(self, other: T.Any) -> bool:  #73 (line in Coconut source)
        return lowerYoneda(self) <= lowerYoneda(other)  #73 (line in Coconut source)


    def __gt__(self, other: T.Any) -> bool:  #75 (line in Coconut source)
        return lowerYoneda(self) > lowerYoneda(other)  #75 (line in Coconut source)


    def __ge__(self, other: T.Any) -> bool:  #77 (line in Coconut source)
        return lowerYoneda(self) >= lowerYoneda(other)  #77 (line in Coconut source)


    def __hash__(self) -> int:  #79 (line in Coconut source)
        return hash((Yoneda, lowerYoneda(self)))  #79 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #81 (line in Coconut source)
        _coconut_where_shown_0 = "liftYoneda " + showsPrec(11, lowerYoneda(self))("")  #83 (line in Coconut source)

        return lambda s: (f"({_coconut_where_shown_0})" if d > 10 else _coconut_where_shown_0) + s  #82 (line in Coconut source)


    def __repr__(self) -> str:  #85 (line in Coconut source)
        return f"liftYoneda({lowerYoneda(self)!r})"  #85 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runYoneda',))  #85 (line in Coconut source)

@_coconut_tco  #88 (line in Coconut source)
def runYoneda(m: Yoneda, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #88 (line in Coconut source)
    """
    runYoneda :: Yoneda f a -> (a -> b) -> f b
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(m.runYoneda)(func)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runYoneda)  #88 (line in Coconut source)


def liftYoneda(xs: T.Any) -> Yoneda:  #95 (line in Coconut source)
    """
    liftYoneda :: Functor f => f a -> Yoneda f a
    """  #98 (line in Coconut source)
    return Yoneda(lambda k: fmap(k, xs))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftYoneda)  #95 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def lowerYoneda(m: Yoneda) -> T.Any:  #102 (line in Coconut source)
    """
    lowerYoneda :: Yoneda f a -> f a
    -- does the fmaps
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(m.runYoneda)(ident)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lowerYoneda)  #102 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def maxF(x: Yoneda, y: Yoneda) -> Yoneda:  #110 (line in Coconut source)
    """
    maxF :: (Functor f, Ord (f a)) => Yoneda f a -> Yoneda f a -> Yoneda f a
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(liftYoneda)(maximum([lowerYoneda(x), lowerYoneda(y)]))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxF)  #110 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def minF(x: Yoneda, y: Yoneda) -> Yoneda:  #117 (line in Coconut source)
    """
    minF :: (Functor f, Ord (f a)) => Yoneda f a -> Yoneda f a -> Yoneda f a
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(liftYoneda)(minimum([lowerYoneda(x), lowerYoneda(y)]))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minF)  #117 (line in Coconut source)


maxM = maxF  #124 (line in Coconut source)
minM = minF  #125 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def yonedaToRan(m: Yoneda) -> Ran:  #128 (line in Coconut source)
    """
    yonedaToRan :: Yoneda f a -> Ran Identity f a
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(Ran)(lambda k: m.runYoneda(_coconut_base_compose(k, (((lambda _coconut_obj: _coconut_obj.runIdentity) if TYPE_CHECKING else _coconut.operator.attrgetter("runIdentity")), 0, False))))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yonedaToRan)  #128 (line in Coconut source)


def ranToYoneda(m: Ran) -> Yoneda:  #135 (line in Coconut source)
    """
    ranToYoneda :: Ran Identity f a -> Yoneda f a
    """  #138 (line in Coconut source)
    return Yoneda(lambda k: m.runRan(_coconut_base_compose(k, (Identity, 0, False))))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ranToYoneda)  #135 (line in Coconut source)


__all__ = [  #142 (line in Coconut source)
    "Yoneda",  #143 (line in Coconut source)
    "runYoneda",  #144 (line in Coconut source)
    "liftYoneda",  #145 (line in Coconut source)
    "lowerYoneda",  #146 (line in Coconut source)
    "yonedaToRan",  #147 (line in Coconut source)
    "ranToYoneda",  #148 (line in Coconut source)
    "maxF",  #149 (line in Coconut source)
    "minF",  #150 (line in Coconut source)
    "maxM",  #151 (line in Coconut source)
    "minM"]  #152 (line in Coconut source)
