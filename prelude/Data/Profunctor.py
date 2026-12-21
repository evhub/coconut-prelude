#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x192d7e2a

# Compiled with Coconut version 3.4.0-post_dev3
# This file was compiled from ../../prelude-source/Data/Profunctor.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Profunctor: functors that are contravariant in their first argument
and covariant in their second, like functions (the profunctors package).

    dimap(f, g, h) == f ..> h ..> g          # for functions
    lmap(len, rmap(str, h))                  # map the input, then the output
    first_(h)((x, y)) == (h(x), y)           # Strong
    left_(h)(Left(x)) == Left(h(x))          # Choice

Instances: functions, Star (Kleisli arrows a -> f b), Costar (f a -> b),
Forget (a -> r, ignoring the output), and any type with the methods
__dimap__(self, f, g) (Profunctor), __first__/__second__ (Strong),
__left__/__right__ (Choice), __closed__ (Closed), and __map__ (Mapping).

Haskell's first', second', left', right', map', uncurry', and curry' are
first_, second_, left_, right_, map_, uncurry_, and curry_; traverse' is
traverseP (traverse_ is Data.Foldable's).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev3', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #20 (line in Coconut source)

from prelude.base.classes import fmap  #22 (line in Coconut source)
from prelude.base.classes import pure  #22 (line in Coconut source)
from prelude.base.classes import mempty  #22 (line in Coconut source)
from prelude.base.classes import asTypeOf  #22 (line in Coconut source)
from prelude.base.types import Either  #23 (line in Coconut source)
from prelude.base.types import Left  #23 (line in Coconut source)
from prelude.base.types import Right  #23 (line in Coconut source)
from prelude.base.types import either  #23 (line in Coconut source)
from prelude.base.foldable import traverse  #24 (line in Coconut source)
from prelude.base.newtype import Wrapper  #25 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #26 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #27 (line in Coconut source)


class Profunctor(T.Protocol):  #30 (line in Coconut source)
    """
    class Profunctor p where
        dimap :: (a -> b) -> (c -> d) -> p b c -> p a d
    """  #34 (line in Coconut source)
    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any], /) -> T.Any:  #35 (line in Coconut source)
        ...  #35 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #35 (line in Coconut source)

if TYPE_CHECKING:  #38 (line in Coconut source)
    @_coconut_tco  #38 (line in Coconut source)
    def dimap(f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> T.Any:  #38 (line in Coconut source)
        """
    dimap :: Profunctor p => (a -> b) -> (c -> d) -> p b c -> p a d
    -- maps the input with f and the output with g: for a function, f ..> p ..> g
    """  #38 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    @_coconut_tco  #38 (line in Coconut source)
    @_coconut_mark_as_match  #42 (line in Coconut source)
    def dimap(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #38 (line in Coconut source)
        """
    dimap :: Profunctor p => (a -> b) -> (c -> d) -> p b c -> p a d
    -- maps the input with f and the output with g: for a function, f ..> p ..> g
    """  #38 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #38 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #38 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #38 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #38 (line in Coconut source)
        if TYPE_CHECKING:  #38 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #38 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #38 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #38 (line in Coconut source)
        if not _coconut_match_check_0:  #44 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #44 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #44 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #44 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #44 (line in Coconut source)
            if TYPE_CHECKING:  #44 (line in Coconut source)
                f = _coconut_sentinel  #44 (line in Coconut source)
                g = _coconut_sentinel  #44 (line in Coconut source)
                p = _coconut_sentinel  #44 (line in Coconut source)
            if (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #44 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #44 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #44 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_0  #44 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_1  #44 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_2  #44 (line in Coconut source)
                if not _coconut_match_kwargs:  #44 (line in Coconut source)
                    _coconut_match_check_0 = True  #44 (line in Coconut source)
            if _coconut_match_check_0:  #44 (line in Coconut source)
                if _coconut_match_set_name_f is not _coconut_sentinel:  #44 (line in Coconut source)
                    f = _coconut_match_set_name_f  #44 (line in Coconut source)
                if _coconut_match_set_name_g is not _coconut_sentinel:  #44 (line in Coconut source)
                    g = _coconut_match_set_name_g  #44 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #44 (line in Coconut source)
                    p = _coconut_match_set_name_p  #44 (line in Coconut source)
            if _coconut_match_check_0 and not ((hasattr)(p, "__dimap__")):  #44 (line in Coconut source)
                _coconut_match_check_0 = False  #44 (line in Coconut source)

            if _coconut_match_check_0:  #44 (line in Coconut source)

                    if TYPE_CHECKING:  #44 (line in Coconut source)
                        assert (hasattr)(p, "__dimap__")  #44 (line in Coconut source)
                    return _coconut_tail_call_of(p.__dimap__)(f, g)  #44 (line in Coconut source)

        if not _coconut_match_check_0:  #45 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #45 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #45 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #45 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #45 (line in Coconut source)
            if TYPE_CHECKING:  #45 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #45 (line in Coconut source)
                f = _coconut_sentinel  #45 (line in Coconut source)
                g = _coconut_sentinel  #45 (line in Coconut source)
                p = _coconut_sentinel  #45 (line in Coconut source)
            if (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #45 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #45 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #45 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_3  #45 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_4  #45 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_5  #45 (line in Coconut source)
                if not _coconut_match_kwargs:  #45 (line in Coconut source)
                    _coconut_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)
                if _coconut_match_set_name_f is not _coconut_sentinel:  #45 (line in Coconut source)
                    f = _coconut_match_set_name_f  #45 (line in Coconut source)
                if _coconut_match_set_name_g is not _coconut_sentinel:  #45 (line in Coconut source)
                    g = _coconut_match_set_name_g  #45 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #45 (line in Coconut source)
                    p = _coconut_match_set_name_p  #45 (line in Coconut source)
            if _coconut_match_check_0 and not (callable(p)):  #45 (line in Coconut source)
                _coconut_match_check_0 = False  #45 (line in Coconut source)

            if _coconut_match_check_0:  #45 (line in Coconut source)

                    if TYPE_CHECKING:  #45 (line in Coconut source)
                        assert callable(p)  #45 (line in Coconut source)
                    return _coconut_base_compose(f, (p, 0, False), (g, 0, False))  #45 (line in Coconut source)

        if not _coconut_match_check_0:  #46 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #46 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #46 (line in Coconut source)
            if TYPE_CHECKING:  #46 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #46 (line in Coconut source)
                p = _coconut_sentinel  #46 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #46 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #46 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_6  #46 (line in Coconut source)
                if not _coconut_match_kwargs:  #46 (line in Coconut source)
                    _coconut_match_check_0 = True  #46 (line in Coconut source)
            if _coconut_match_check_0:  #46 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #46 (line in Coconut source)
                    p = _coconut_match_set_name_p  #46 (line in Coconut source)

            if _coconut_match_check_0:  #46 (line in Coconut source)

                    raise TypeError("dimap: {_coconut_format_0} is not a Profunctor".format(_coconut_format_0=(type(p).__name__)))  #47 (line in Coconut source)



        if _coconut_match_check_0 is False:  #38 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def dimap:', _coconut_match_args)  #38 (line in Coconut source)




@_coconut_tco  #50 (line in Coconut source)
def lmap(f: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> T.Any:  #50 (line in Coconut source)
    """
    lmap :: Profunctor p => (a -> b) -> p b c -> p a c
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(dimap)(f, ident, p)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lmap)  #50 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def rmap(g: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> T.Any:  #57 (line in Coconut source)
    """
    rmap :: Profunctor p => (b -> c) -> p a b -> p a c
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(dimap)(ident, g, p)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rmap)  #57 (line in Coconut source)


def _swap(pair: (_coconut.typing.Tuple[T.Any, T.Any])) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #64 (line in Coconut source)
    return (pair[1], pair[0])  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_swap)  #64 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def _mirror(e: Either) -> Either:  #67 (line in Coconut source)
    return _coconut_tail_call_of(either)(Right, Left, e)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mirror)  #67 (line in Coconut source)


if TYPE_CHECKING:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def first_(p: T.Any) -> T.Any:  #70 (line in Coconut source)
        """
    first' :: Strong p => p a b -> p (a, c) (b, c)
    """  #70 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    @_coconut_mark_as_match  #73 (line in Coconut source)
    def first_(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #70 (line in Coconut source)
        """
    first' :: Strong p => p a b -> p (a, c) (b, c)
    """  #70 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #70 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #70 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #70 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #70 (line in Coconut source)
        if TYPE_CHECKING:  #70 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #70 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #70 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #70 (line in Coconut source)
        if not _coconut_match_check_1:  #75 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #75 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #75 (line in Coconut source)
            if TYPE_CHECKING:  #75 (line in Coconut source)
                p = _coconut_sentinel  #75 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #75 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_7  #75 (line in Coconut source)
                if not _coconut_match_kwargs:  #75 (line in Coconut source)
                    _coconut_match_check_1 = True  #75 (line in Coconut source)
            if _coconut_match_check_1:  #75 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #75 (line in Coconut source)
                    p = _coconut_match_set_name_p  #75 (line in Coconut source)
            if _coconut_match_check_1 and not ((hasattr)(p, "__first__")):  #75 (line in Coconut source)
                _coconut_match_check_1 = False  #75 (line in Coconut source)

            if _coconut_match_check_1:  #75 (line in Coconut source)

                    if TYPE_CHECKING:  #75 (line in Coconut source)
                        assert (hasattr)(p, "__first__")  #75 (line in Coconut source)
                    return _coconut_tail_call_of(p.__first__)()  #75 (line in Coconut source)

        if not _coconut_match_check_1:  #76 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #76 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #76 (line in Coconut source)
            if TYPE_CHECKING:  #76 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #76 (line in Coconut source)
                p = _coconut_sentinel  #76 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #76 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_8  #76 (line in Coconut source)
                if not _coconut_match_kwargs:  #76 (line in Coconut source)
                    _coconut_match_check_1 = True  #76 (line in Coconut source)
            if _coconut_match_check_1:  #76 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #76 (line in Coconut source)
                    p = _coconut_match_set_name_p  #76 (line in Coconut source)
            if _coconut_match_check_1 and not ((hasattr)(p, "__second__")):  #76 (line in Coconut source)
                _coconut_match_check_1 = False  #76 (line in Coconut source)

            if _coconut_match_check_1:  #76 (line in Coconut source)

                    if TYPE_CHECKING:  #76 (line in Coconut source)
                        assert (hasattr)(p, "__second__")  #76 (line in Coconut source)
                    return _coconut_tail_call_of(dimap)(_swap, _swap, p.__second__())  #76 (line in Coconut source)

        if not _coconut_match_check_1:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #77 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #77 (line in Coconut source)
                p = _coconut_sentinel  #77 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #77 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_9  #77 (line in Coconut source)
                if not _coconut_match_kwargs:  #77 (line in Coconut source)
                    _coconut_match_check_1 = True  #77 (line in Coconut source)
            if _coconut_match_check_1:  #77 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #77 (line in Coconut source)
                    p = _coconut_match_set_name_p  #77 (line in Coconut source)
            if _coconut_match_check_1 and not (callable(p)):  #77 (line in Coconut source)
                _coconut_match_check_1 = False  #77 (line in Coconut source)

            if _coconut_match_check_1:  #77 (line in Coconut source)

                    if TYPE_CHECKING:  #77 (line in Coconut source)
                        assert callable(p)  #77 (line in Coconut source)
                    @_coconut_mark_as_match  #78 (line in Coconut source)
                    def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)
                        _coconut_match_check_2 = False  #78 (line in Coconut source)
                        _coconut_match_temp_10 = False  #78 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #78 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #78 (line in Coconut source)
                        if TYPE_CHECKING:  #78 (line in Coconut source)
                            x = _coconut_sentinel  #78 (line in Coconut source)
                            y = _coconut_sentinel  #78 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #78 (line in Coconut source)
                        if _coconut_match_first_arg is not _coconut_sentinel:  #78 (line in Coconut source)
                            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #78 (line in Coconut source)
                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #78 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_args[0]  #78 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_11, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2):  #78 (line in Coconut source)
                                _coconut_match_temp_10 = _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)  #78 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_11[0]  #78 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_11[1]  #78 (line in Coconut source)
                                if not _coconut_match_kwargs:  #78 (line in Coconut source)
                                    _coconut_match_check_2 = True  #78 (line in Coconut source)
                        if _coconut_match_check_2:  #78 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #78 (line in Coconut source)
                                x = _coconut_match_set_name_x  #78 (line in Coconut source)
                            if _coconut_match_set_name_y is not _coconut_sentinel:  #78 (line in Coconut source)
                                y = _coconut_match_set_name_y  #78 (line in Coconut source)
                        if _coconut_match_check_2 and (_coconut_match_temp_10):  #78 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(p if callable(p)) = def ((x, y)) => (p(x), y)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #78 (line in Coconut source)
                        if _coconut_match_check_2 is False:  #78 (line in Coconut source)
                            raise _coconut_FunctionMatchError('case(p if callable(p)) = def ((x, y)) => (p(x), y)', _coconut_match_args)  #78 (line in Coconut source)
                        return (p(x), y)  #78 (line in Coconut source)

                    return _coconut_lambda_0  #77 (line in Coconut source)

        if not _coconut_match_check_1:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #78 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #78 (line in Coconut source)
            if TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #78 (line in Coconut source)
                p = _coconut_sentinel  #78 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #78 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_12  #78 (line in Coconut source)
                if not _coconut_match_kwargs:  #78 (line in Coconut source)
                    _coconut_match_check_1 = True  #78 (line in Coconut source)
            if _coconut_match_check_1:  #78 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #78 (line in Coconut source)
                    p = _coconut_match_set_name_p  #78 (line in Coconut source)

            if _coconut_match_check_1:  #78 (line in Coconut source)

                    raise TypeError("first': {_coconut_format_0} is not Strong".format(_coconut_format_0=(type(p).__name__)))  #79 (line in Coconut source)



        if _coconut_match_check_1 is False:  #70 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def first_:', _coconut_match_args)  #70 (line in Coconut source)




if TYPE_CHECKING:  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    def second_(p: T.Any) -> T.Any:  #82 (line in Coconut source)
        """
    second' :: Strong p => p a b -> p (c, a) (c, b)
    """  #82 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    @_coconut_mark_as_match  #85 (line in Coconut source)
    def second_(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #82 (line in Coconut source)
        """
    second' :: Strong p => p a b -> p (c, a) (c, b)
    """  #82 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #82 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #82 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #82 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #82 (line in Coconut source)
        if TYPE_CHECKING:  #82 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #82 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #82 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #82 (line in Coconut source)
        if not _coconut_match_check_3:  #87 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #87 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #87 (line in Coconut source)
            if TYPE_CHECKING:  #87 (line in Coconut source)
                p = _coconut_sentinel  #87 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #87 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_13  #87 (line in Coconut source)
                if not _coconut_match_kwargs:  #87 (line in Coconut source)
                    _coconut_match_check_3 = True  #87 (line in Coconut source)
            if _coconut_match_check_3:  #87 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #87 (line in Coconut source)
                    p = _coconut_match_set_name_p  #87 (line in Coconut source)
            if _coconut_match_check_3 and not ((hasattr)(p, "__second__")):  #87 (line in Coconut source)
                _coconut_match_check_3 = False  #87 (line in Coconut source)

            if _coconut_match_check_3:  #87 (line in Coconut source)

                    if TYPE_CHECKING:  #87 (line in Coconut source)
                        assert (hasattr)(p, "__second__")  #87 (line in Coconut source)
                    return _coconut_tail_call_of(p.__second__)()  #87 (line in Coconut source)

        if not _coconut_match_check_3:  #88 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #88 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #88 (line in Coconut source)
            if TYPE_CHECKING:  #88 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #88 (line in Coconut source)
                p = _coconut_sentinel  #88 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #88 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_14  #88 (line in Coconut source)
                if not _coconut_match_kwargs:  #88 (line in Coconut source)
                    _coconut_match_check_3 = True  #88 (line in Coconut source)
            if _coconut_match_check_3:  #88 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #88 (line in Coconut source)
                    p = _coconut_match_set_name_p  #88 (line in Coconut source)
            if _coconut_match_check_3 and not ((hasattr)(p, "__first__")):  #88 (line in Coconut source)
                _coconut_match_check_3 = False  #88 (line in Coconut source)

            if _coconut_match_check_3:  #88 (line in Coconut source)

                    if TYPE_CHECKING:  #88 (line in Coconut source)
                        assert (hasattr)(p, "__first__")  #88 (line in Coconut source)
                    return _coconut_tail_call_of(dimap)(_swap, _swap, p.__first__())  #88 (line in Coconut source)

        if not _coconut_match_check_3:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #89 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #89 (line in Coconut source)
            if TYPE_CHECKING:  #89 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #89 (line in Coconut source)
                p = _coconut_sentinel  #89 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #89 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_15  #89 (line in Coconut source)
                if not _coconut_match_kwargs:  #89 (line in Coconut source)
                    _coconut_match_check_3 = True  #89 (line in Coconut source)
            if _coconut_match_check_3:  #89 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #89 (line in Coconut source)
                    p = _coconut_match_set_name_p  #89 (line in Coconut source)
            if _coconut_match_check_3 and not (callable(p)):  #89 (line in Coconut source)
                _coconut_match_check_3 = False  #89 (line in Coconut source)

            if _coconut_match_check_3:  #89 (line in Coconut source)

                    if TYPE_CHECKING:  #89 (line in Coconut source)
                        assert callable(p)  #89 (line in Coconut source)
                    @_coconut_mark_as_match  #90 (line in Coconut source)
                    def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #90 (line in Coconut source)
                        _coconut_match_check_4 = False  #90 (line in Coconut source)
                        _coconut_match_temp_16 = False  #90 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #90 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #90 (line in Coconut source)
                        if TYPE_CHECKING:  #90 (line in Coconut source)
                            x = _coconut_sentinel  #90 (line in Coconut source)
                            y = _coconut_sentinel  #90 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #90 (line in Coconut source)
                        if _coconut_match_first_arg is not _coconut_sentinel:  #90 (line in Coconut source)
                            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #90 (line in Coconut source)
                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #90 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #90 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_args[0]  #90 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_17, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 2):  #90 (line in Coconut source)
                                _coconut_match_temp_16 = _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)  #90 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_17[0]  #90 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_17[1]  #90 (line in Coconut source)
                                if not _coconut_match_kwargs:  #90 (line in Coconut source)
                                    _coconut_match_check_4 = True  #90 (line in Coconut source)
                        if _coconut_match_check_4:  #90 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #90 (line in Coconut source)
                                x = _coconut_match_set_name_x  #90 (line in Coconut source)
                            if _coconut_match_set_name_y is not _coconut_sentinel:  #90 (line in Coconut source)
                                y = _coconut_match_set_name_y  #90 (line in Coconut source)
                        if _coconut_match_check_4 and (_coconut_match_temp_16):  #90 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(p if callable(p)) = def ((x, y)) => (x, p(y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #90 (line in Coconut source)
                        if _coconut_match_check_4 is False:  #90 (line in Coconut source)
                            raise _coconut_FunctionMatchError('case(p if callable(p)) = def ((x, y)) => (x, p(y))', _coconut_match_args)  #90 (line in Coconut source)
                        return (x, p(y))  #90 (line in Coconut source)

                    return _coconut_lambda_1  #89 (line in Coconut source)

        if not _coconut_match_check_3:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #90 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #90 (line in Coconut source)
            if TYPE_CHECKING:  #90 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #90 (line in Coconut source)
                p = _coconut_sentinel  #90 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #90 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_18  #90 (line in Coconut source)
                if not _coconut_match_kwargs:  #90 (line in Coconut source)
                    _coconut_match_check_3 = True  #90 (line in Coconut source)
            if _coconut_match_check_3:  #90 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #90 (line in Coconut source)
                    p = _coconut_match_set_name_p  #90 (line in Coconut source)

            if _coconut_match_check_3:  #90 (line in Coconut source)

                    raise TypeError("second': {_coconut_format_0} is not Strong".format(_coconut_format_0=(type(p).__name__)))  #91 (line in Coconut source)



        if _coconut_match_check_3 is False:  #82 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def second_:', _coconut_match_args)  #82 (line in Coconut source)




@_coconut_tco  #94 (line in Coconut source)
def uncurry_(p: T.Any) -> T.Any:  #94 (line in Coconut source)
    """
    uncurry' :: Strong p => p a (b -> c) -> p (a, b) c
    """  #97 (line in Coconut source)
    if TYPE_CHECKING:  #98 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #98 (line in Coconut source)
    else:  #98 (line in Coconut source)
        @_coconut_tco  #98 (line in Coconut source)
        @_coconut_mark_as_match  #98 (line in Coconut source)
        def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)
            _coconut_match_check_5 = False  #98 (line in Coconut source)
            _coconut_match_temp_19 = False  #98 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #98 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #98 (line in Coconut source)
            if TYPE_CHECKING:  #98 (line in Coconut source)
                f = _coconut_sentinel  #98 (line in Coconut source)
                x = _coconut_sentinel  #98 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #98 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #98 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #98 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
            if _coconut_match_args_len == 1:  #98 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #98 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_20, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 2):  #98 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)  #98 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_20[0]  #98 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20[1]  #98 (line in Coconut source)
                    if not _coconut_match_kwargs:  #98 (line in Coconut source)
                        _coconut_match_check_5 = True  #98 (line in Coconut source)
            if _coconut_match_check_5:  #98 (line in Coconut source)
                if _coconut_match_set_name_f is not _coconut_sentinel:  #98 (line in Coconut source)
                    f = _coconut_match_set_name_f  #98 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #98 (line in Coconut source)
                    x = _coconut_match_set_name_x  #98 (line in Coconut source)
            if _coconut_match_check_5 and (_coconut_match_temp_19):  #98 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'rmap((def ((f, x)) => f(x)), first_(p))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #98 (line in Coconut source)
            if _coconut_match_check_5 is False:  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('rmap((def ((f, x)) => f(x)), first_(p))', _coconut_match_args)  #98 (line in Coconut source)
            return _coconut_tail_call_of(f)(x)  #98 (line in Coconut source)

    return _coconut_tail_call_of(rmap)((((lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)), first_(p))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncurry_)  #94 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def strong(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], p: T.Any) -> T.Any:  #101 (line in Coconut source)
    """
    strong :: Strong p => (a -> b -> c) -> p a b -> p a c
    -- the output combined with the input: for a function, x => func(x, p(x))
    """  #105 (line in Coconut source)
    if TYPE_CHECKING:  #106 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(func(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #106 (line in Coconut source)
    else:  #106 (line in Coconut source)
        @_coconut_tco  #106 (line in Coconut source)
        @_coconut_mark_as_match  #106 (line in Coconut source)
        def _coconut_lambda_3(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #106 (line in Coconut source)
            _coconut_match_check_6 = False  #106 (line in Coconut source)
            _coconut_match_temp_21 = False  #106 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #106 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #106 (line in Coconut source)
            if TYPE_CHECKING:  #106 (line in Coconut source)
                x = _coconut_sentinel  #106 (line in Coconut source)
                y = _coconut_sentinel  #106 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #106 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #106 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #106 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #106 (line in Coconut source)
            if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #106 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_22, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_22) == 2):  #106 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)  #106 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_22[0]  #106 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_22[1]  #106 (line in Coconut source)
                    if not _coconut_match_kwargs:  #106 (line in Coconut source)
                        _coconut_match_check_6 = True  #106 (line in Coconut source)
            if _coconut_match_check_6:  #106 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #106 (line in Coconut source)
                    x = _coconut_match_set_name_x  #106 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #106 (line in Coconut source)
                    y = _coconut_match_set_name_y  #106 (line in Coconut source)
            if _coconut_match_check_6 and (_coconut_match_temp_21):  #106 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'dimap(x => (x, x), (def ((x, y)) => func(x, y)), second_(p))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #106 (line in Coconut source)
            if _coconut_match_check_6 is False:  #106 (line in Coconut source)
                raise _coconut_FunctionMatchError('dimap(x => (x, x), (def ((x, y)) => func(x, y)), second_(p))', _coconut_match_args)  #106 (line in Coconut source)
            return _coconut_tail_call_of(func)(x, y)  #106 (line in Coconut source)

    return _coconut_tail_call_of(dimap)(lambda x: (x, x), (((lambda _coconut_lambda_arg_0: ([(func(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)), second_(p))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strong)  #101 (line in Coconut source)


if TYPE_CHECKING:  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    def left_(p: T.Any) -> T.Any:  #109 (line in Coconut source)
        """
    left' :: Choice p => p a b -> p (Either a c) (Either b c)
    """  #109 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #109 (line in Coconut source)
else:  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    @_coconut_mark_as_match  #112 (line in Coconut source)
    def left_(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
        """
    left' :: Choice p => p a b -> p (Either a c) (Either b c)
    """  #109 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #109 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #109 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #109 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #109 (line in Coconut source)
        if TYPE_CHECKING:  #109 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #109 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #109 (line in Coconut source)
        if not _coconut_match_check_7:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #114 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #114 (line in Coconut source)
            if TYPE_CHECKING:  #114 (line in Coconut source)
                p = _coconut_sentinel  #114 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #114 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_23  #114 (line in Coconut source)
                if not _coconut_match_kwargs:  #114 (line in Coconut source)
                    _coconut_match_check_7 = True  #114 (line in Coconut source)
            if _coconut_match_check_7:  #114 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #114 (line in Coconut source)
                    p = _coconut_match_set_name_p  #114 (line in Coconut source)
            if _coconut_match_check_7 and not ((hasattr)(p, "__left__")):  #114 (line in Coconut source)
                _coconut_match_check_7 = False  #114 (line in Coconut source)

            if _coconut_match_check_7:  #114 (line in Coconut source)

                    if TYPE_CHECKING:  #114 (line in Coconut source)
                        assert (hasattr)(p, "__left__")  #114 (line in Coconut source)
                    return _coconut_tail_call_of(p.__left__)()  #114 (line in Coconut source)

        if not _coconut_match_check_7:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #115 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #115 (line in Coconut source)
            if TYPE_CHECKING:  #115 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #115 (line in Coconut source)
                p = _coconut_sentinel  #115 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #115 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_24  #115 (line in Coconut source)
                if not _coconut_match_kwargs:  #115 (line in Coconut source)
                    _coconut_match_check_7 = True  #115 (line in Coconut source)
            if _coconut_match_check_7:  #115 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #115 (line in Coconut source)
                    p = _coconut_match_set_name_p  #115 (line in Coconut source)
            if _coconut_match_check_7 and not ((hasattr)(p, "__right__")):  #115 (line in Coconut source)
                _coconut_match_check_7 = False  #115 (line in Coconut source)

            if _coconut_match_check_7:  #115 (line in Coconut source)

                    if TYPE_CHECKING:  #115 (line in Coconut source)
                        assert (hasattr)(p, "__right__")  #115 (line in Coconut source)
                    return _coconut_tail_call_of(dimap)(_mirror, _mirror, p.__right__())  #115 (line in Coconut source)

        if not _coconut_match_check_7:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #116 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #116 (line in Coconut source)
            if TYPE_CHECKING:  #116 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #116 (line in Coconut source)
                p = _coconut_sentinel  #116 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #116 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_25  #116 (line in Coconut source)
                if not _coconut_match_kwargs:  #116 (line in Coconut source)
                    _coconut_match_check_7 = True  #116 (line in Coconut source)
            if _coconut_match_check_7:  #116 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #116 (line in Coconut source)
                    p = _coconut_match_set_name_p  #116 (line in Coconut source)
            if _coconut_match_check_7 and not (callable(p)):  #116 (line in Coconut source)
                _coconut_match_check_7 = False  #116 (line in Coconut source)

            if _coconut_match_check_7:  #116 (line in Coconut source)

                    if TYPE_CHECKING:  #116 (line in Coconut source)
                        assert callable(p)  #116 (line in Coconut source)
                    return lambda e: either(lambda x: Left(p(x)), Right, e)  #116 (line in Coconut source)

        if not _coconut_match_check_7:  #117 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #117 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #117 (line in Coconut source)
            if TYPE_CHECKING:  #117 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #117 (line in Coconut source)
                p = _coconut_sentinel  #117 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #117 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_26  #117 (line in Coconut source)
                if not _coconut_match_kwargs:  #117 (line in Coconut source)
                    _coconut_match_check_7 = True  #117 (line in Coconut source)
            if _coconut_match_check_7:  #117 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #117 (line in Coconut source)
                    p = _coconut_match_set_name_p  #117 (line in Coconut source)

            if _coconut_match_check_7:  #117 (line in Coconut source)

                    raise TypeError("left': {_coconut_format_0} is not a Choice".format(_coconut_format_0=(type(p).__name__)))  #118 (line in Coconut source)



        if _coconut_match_check_7 is False:  #109 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def left_:', _coconut_match_args)  #109 (line in Coconut source)




if TYPE_CHECKING:  #121 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    def right_(p: T.Any) -> T.Any:  #121 (line in Coconut source)
        """
    right' :: Choice p => p a b -> p (Either c a) (Either c b)
    """  #121 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #121 (line in Coconut source)
else:  #121 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    @_coconut_mark_as_match  #124 (line in Coconut source)
    def right_(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #121 (line in Coconut source)
        """
    right' :: Choice p => p a b -> p (Either c a) (Either c b)
    """  #121 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #121 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #121 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #121 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #121 (line in Coconut source)
        if TYPE_CHECKING:  #121 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #121 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #121 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #121 (line in Coconut source)
        if not _coconut_match_check_8:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #126 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #126 (line in Coconut source)
            if TYPE_CHECKING:  #126 (line in Coconut source)
                p = _coconut_sentinel  #126 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #126 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_27  #126 (line in Coconut source)
                if not _coconut_match_kwargs:  #126 (line in Coconut source)
                    _coconut_match_check_8 = True  #126 (line in Coconut source)
            if _coconut_match_check_8:  #126 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #126 (line in Coconut source)
                    p = _coconut_match_set_name_p  #126 (line in Coconut source)
            if _coconut_match_check_8 and not ((hasattr)(p, "__right__")):  #126 (line in Coconut source)
                _coconut_match_check_8 = False  #126 (line in Coconut source)

            if _coconut_match_check_8:  #126 (line in Coconut source)

                    if TYPE_CHECKING:  #126 (line in Coconut source)
                        assert (hasattr)(p, "__right__")  #126 (line in Coconut source)
                    return _coconut_tail_call_of(p.__right__)()  #126 (line in Coconut source)

        if not _coconut_match_check_8:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #127 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #127 (line in Coconut source)
            if TYPE_CHECKING:  #127 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #127 (line in Coconut source)
                p = _coconut_sentinel  #127 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #127 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_28  #127 (line in Coconut source)
                if not _coconut_match_kwargs:  #127 (line in Coconut source)
                    _coconut_match_check_8 = True  #127 (line in Coconut source)
            if _coconut_match_check_8:  #127 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #127 (line in Coconut source)
                    p = _coconut_match_set_name_p  #127 (line in Coconut source)
            if _coconut_match_check_8 and not ((hasattr)(p, "__left__")):  #127 (line in Coconut source)
                _coconut_match_check_8 = False  #127 (line in Coconut source)

            if _coconut_match_check_8:  #127 (line in Coconut source)

                    if TYPE_CHECKING:  #127 (line in Coconut source)
                        assert (hasattr)(p, "__left__")  #127 (line in Coconut source)
                    return _coconut_tail_call_of(dimap)(_mirror, _mirror, p.__left__())  #127 (line in Coconut source)

        if not _coconut_match_check_8:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #128 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #128 (line in Coconut source)
            if TYPE_CHECKING:  #128 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #128 (line in Coconut source)
                p = _coconut_sentinel  #128 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #128 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_29  #128 (line in Coconut source)
                if not _coconut_match_kwargs:  #128 (line in Coconut source)
                    _coconut_match_check_8 = True  #128 (line in Coconut source)
            if _coconut_match_check_8:  #128 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #128 (line in Coconut source)
                    p = _coconut_match_set_name_p  #128 (line in Coconut source)
            if _coconut_match_check_8 and not (callable(p)):  #128 (line in Coconut source)
                _coconut_match_check_8 = False  #128 (line in Coconut source)

            if _coconut_match_check_8:  #128 (line in Coconut source)

                    if TYPE_CHECKING:  #128 (line in Coconut source)
                        assert callable(p)  #128 (line in Coconut source)
                    return lambda e: either(Left, lambda x: Right(p(x)), e)  #128 (line in Coconut source)

        if not _coconut_match_check_8:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #129 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #129 (line in Coconut source)
            if TYPE_CHECKING:  #129 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #129 (line in Coconut source)
                p = _coconut_sentinel  #129 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #129 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_30  #129 (line in Coconut source)
                if not _coconut_match_kwargs:  #129 (line in Coconut source)
                    _coconut_match_check_8 = True  #129 (line in Coconut source)
            if _coconut_match_check_8:  #129 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #129 (line in Coconut source)
                    p = _coconut_match_set_name_p  #129 (line in Coconut source)

            if _coconut_match_check_8:  #129 (line in Coconut source)

                    raise TypeError("right': {_coconut_format_0} is not a Choice".format(_coconut_format_0=(type(p).__name__)))  #130 (line in Coconut source)



        if _coconut_match_check_8 is False:  #121 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def right_:', _coconut_match_args)  #121 (line in Coconut source)




if TYPE_CHECKING:  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    def closed(p: T.Any) -> T.Any:  #133 (line in Coconut source)
        """
    closed :: Closed p => p a b -> p (x -> a) (x -> b)
    -- for a function, composition after: g => g ..> p
    """  #133 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #133 (line in Coconut source)
else:  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    @_coconut_mark_as_match  #137 (line in Coconut source)
    def closed(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #133 (line in Coconut source)
        """
    closed :: Closed p => p a b -> p (x -> a) (x -> b)
    -- for a function, composition after: g => g ..> p
    """  #133 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #133 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #133 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #133 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #133 (line in Coconut source)
        if TYPE_CHECKING:  #133 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #133 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #133 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #133 (line in Coconut source)
        if not _coconut_match_check_9:  #139 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #139 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #139 (line in Coconut source)
            if TYPE_CHECKING:  #139 (line in Coconut source)
                p = _coconut_sentinel  #139 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #139 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #139 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_31  #139 (line in Coconut source)
                if not _coconut_match_kwargs:  #139 (line in Coconut source)
                    _coconut_match_check_9 = True  #139 (line in Coconut source)
            if _coconut_match_check_9:  #139 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #139 (line in Coconut source)
                    p = _coconut_match_set_name_p  #139 (line in Coconut source)
            if _coconut_match_check_9 and not ((hasattr)(p, "__closed__")):  #139 (line in Coconut source)
                _coconut_match_check_9 = False  #139 (line in Coconut source)

            if _coconut_match_check_9:  #139 (line in Coconut source)

                    if TYPE_CHECKING:  #139 (line in Coconut source)
                        assert (hasattr)(p, "__closed__")  #139 (line in Coconut source)
                    return _coconut_tail_call_of(p.__closed__)()  #139 (line in Coconut source)

        if not _coconut_match_check_9:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #140 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #140 (line in Coconut source)
            if TYPE_CHECKING:  #140 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #140 (line in Coconut source)
                p = _coconut_sentinel  #140 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #140 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_32  #140 (line in Coconut source)
                if not _coconut_match_kwargs:  #140 (line in Coconut source)
                    _coconut_match_check_9 = True  #140 (line in Coconut source)
            if _coconut_match_check_9:  #140 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #140 (line in Coconut source)
                    p = _coconut_match_set_name_p  #140 (line in Coconut source)
            if _coconut_match_check_9 and not (callable(p)):  #140 (line in Coconut source)
                _coconut_match_check_9 = False  #140 (line in Coconut source)

            if _coconut_match_check_9:  #140 (line in Coconut source)

                    if TYPE_CHECKING:  #140 (line in Coconut source)
                        assert callable(p)  #140 (line in Coconut source)
                    return lambda g: _coconut_base_compose(g, (p, 0, False))  #140 (line in Coconut source)

        if not _coconut_match_check_9:  #141 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #141 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #141 (line in Coconut source)
            if TYPE_CHECKING:  #141 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #141 (line in Coconut source)
                p = _coconut_sentinel  #141 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #141 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #141 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_33  #141 (line in Coconut source)
                if not _coconut_match_kwargs:  #141 (line in Coconut source)
                    _coconut_match_check_9 = True  #141 (line in Coconut source)
            if _coconut_match_check_9:  #141 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #141 (line in Coconut source)
                    p = _coconut_match_set_name_p  #141 (line in Coconut source)

            if _coconut_match_check_9:  #141 (line in Coconut source)

                    raise TypeError("closed: {_coconut_format_0} is not Closed".format(_coconut_format_0=(type(p).__name__)))  #142 (line in Coconut source)



        if _coconut_match_check_9 is False:  #133 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def closed:', _coconut_match_args)  #133 (line in Coconut source)




@_coconut_tco  #145 (line in Coconut source)
def curry_(p: T.Any) -> T.Any:  #145 (line in Coconut source)
    """
    curry' :: Closed p => p (a, b) c -> p a (b -> c)
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(dimap)(lambda x: lambda y: (x, y), ident, closed(p))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(curry_)  #145 (line in Coconut source)


if TYPE_CHECKING:  #152 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    def map_(p: T.Any) -> T.Any:  #152 (line in Coconut source)
        """
    map' :: Mapping p => p a b -> p (f a) (f b)
    -- p applied inside any Functor: for a function, fmap$(p)
    """  #152 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #152 (line in Coconut source)
else:  #152 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    @_coconut_mark_as_match  #156 (line in Coconut source)
    def map_(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #152 (line in Coconut source)
        """
    map' :: Mapping p => p a b -> p (f a) (f b)
    -- p applied inside any Functor: for a function, fmap$(p)
    """  #152 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #152 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #152 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #152 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #152 (line in Coconut source)
        if TYPE_CHECKING:  #152 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #152 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #152 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #152 (line in Coconut source)
        if not _coconut_match_check_10:  #158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #158 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #158 (line in Coconut source)
            if TYPE_CHECKING:  #158 (line in Coconut source)
                p = _coconut_sentinel  #158 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #158 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_34  #158 (line in Coconut source)
                if not _coconut_match_kwargs:  #158 (line in Coconut source)
                    _coconut_match_check_10 = True  #158 (line in Coconut source)
            if _coconut_match_check_10:  #158 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #158 (line in Coconut source)
                    p = _coconut_match_set_name_p  #158 (line in Coconut source)
            if _coconut_match_check_10 and not ((hasattr)(p, "__map__")):  #158 (line in Coconut source)
                _coconut_match_check_10 = False  #158 (line in Coconut source)

            if _coconut_match_check_10:  #158 (line in Coconut source)

                    if TYPE_CHECKING:  #158 (line in Coconut source)
                        assert (hasattr)(p, "__map__")  #158 (line in Coconut source)
                    return _coconut_tail_call_of(p.__map__)()  #158 (line in Coconut source)

        if not _coconut_match_check_10:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #159 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #159 (line in Coconut source)
            if TYPE_CHECKING:  #159 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #159 (line in Coconut source)
                p = _coconut_sentinel  #159 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #159 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_35  #159 (line in Coconut source)
                if not _coconut_match_kwargs:  #159 (line in Coconut source)
                    _coconut_match_check_10 = True  #159 (line in Coconut source)
            if _coconut_match_check_10:  #159 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #159 (line in Coconut source)
                    p = _coconut_match_set_name_p  #159 (line in Coconut source)
            if _coconut_match_check_10 and not (callable(p)):  #159 (line in Coconut source)
                _coconut_match_check_10 = False  #159 (line in Coconut source)

            if _coconut_match_check_10:  #159 (line in Coconut source)

                    if TYPE_CHECKING:  #159 (line in Coconut source)
                        assert callable(p)  #159 (line in Coconut source)
                    return _coconut_partial(fmap, p)  #159 (line in Coconut source)

        if not _coconut_match_check_10:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #160 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #160 (line in Coconut source)
                p = _coconut_sentinel  #160 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #160 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_36  #160 (line in Coconut source)
                if not _coconut_match_kwargs:  #160 (line in Coconut source)
                    _coconut_match_check_10 = True  #160 (line in Coconut source)
            if _coconut_match_check_10:  #160 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #160 (line in Coconut source)
                    p = _coconut_match_set_name_p  #160 (line in Coconut source)

            if _coconut_match_check_10:  #160 (line in Coconut source)

                    raise TypeError("map': {_coconut_format_0} is not a Mapping".format(_coconut_format_0=(type(p).__name__)))  #161 (line in Coconut source)



        if _coconut_match_check_10 is False:  #152 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def map_:', _coconut_match_args)  #152 (line in Coconut source)




if TYPE_CHECKING:  #164 (line in Coconut source)
    _Traversal: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], _coconut.typing.Callable[[T.Any], T.Any]]'  #164 (line in Coconut source)
else:  #164 (line in Coconut source)
    _Traversal = _coconut_type_alias('_Traversal', '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], _coconut.typing.Callable[[T.Any], T.Any]]', _coconut.globals())  #164 (line in Coconut source)



@_coconut_tco  #167 (line in Coconut source)
def wander(trav: _Traversal, p: T.Any) -> T.Any:  #167 (line in Coconut source)
    """
    wander :: Traversing p => (forall f. Applicative f => (a -> f b) -> s -> f t) -> p a b -> p s t
    -- p applied at every target of a van Laarhoven traversal, such as
    --  Control.Lens's traversed, both, or _1 (for functions, Star, and Forget)
    """  #172 (line in Coconut source)
    if (hasattr)(p, "__wander__"):  #173 (line in Coconut source)
        return _coconut_tail_call_of(p.__wander__)(trav)  #173 (line in Coconut source)
    return (lambda s: ((asTypeOf)(trav(_coconut_base_compose(p, (Identity, 0, False)))(s), Identity(None))).runIdentity)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wander)  #167 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def traverseP(p: T.Any) -> T.Any:  #178 (line in Coconut source)
    """
    traverse' :: (Traversing p, Traversable f) => p a b -> p (f a) (f b)
    -- p applied at every element of a Traversable
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(wander)(lambda k: _coconut_partial(traverse, k), p)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseP)  #178 (line in Coconut source)


class Star(_coconut.typing.NamedTuple("Star", [("runStar", '_coconut.typing.Callable[[T.Any], T.Any]')]), Wrapper):  #186 (line in Coconut source)
    """
    newtype Star f d c = Star {runStar :: d -> f c}
    -- a Kleisli arrow as a profunctor: its outputs are in a Functor
    """  #190 (line in Coconut source)

    __slots__ = ()  #186 (line in Coconut source)
    _coconut_is_data = True  #186 (line in Coconut source)
    __match_args__ = ('runStar',)  #186 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #186 (line in Coconut source)
    def __eq__(self, other):  #186 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #186 (line in Coconut source)
    def __hash__(self):  #186 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #186 (line in Coconut source)
    if not TYPE_CHECKING:  #186 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #186 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #186 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #186 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #186 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runStar,) = _coconut.data_field_getters(1)  #186 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #186 (line in Coconut source)

    @_coconut_tco  #192 (line in Coconut source)
    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> Star:  #192 (line in Coconut source)
        return _coconut_tail_call_of(Star)(_coconut_base_compose(f, (self.runStar, 0, False), (_coconut_partial(fmap, g), 0, False)))  #192 (line in Coconut source)


    @_coconut_tco  #194 (line in Coconut source)
    def __fmap__(self, g: _coconut.typing.Callable[[T.Any], T.Any]) -> Star:  #194 (line in Coconut source)
        return _coconut_tail_call_of(Star)(_coconut_base_compose(self.runStar, (_coconut_partial(fmap, g), 0, False)))  #194 (line in Coconut source)


    @_coconut_tco  #196 (line in Coconut source)
    def __first__(self) -> Star:  #196 (line in Coconut source)
        if TYPE_CHECKING:  #196 (line in Coconut source)
            _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(fmap(lambda b: (b, y), self.runStar(x))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #196 (line in Coconut source)
        else:  #196 (line in Coconut source)
            @_coconut_mark_as_match  #196 (line in Coconut source)
            def _coconut_lambda_4(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #196 (line in Coconut source)
                _coconut_match_check_11 = False  #196 (line in Coconut source)
                _coconut_match_temp_37 = False  #196 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #196 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #196 (line in Coconut source)
                if TYPE_CHECKING:  #196 (line in Coconut source)
                    x = _coconut_sentinel  #196 (line in Coconut source)
                    y = _coconut_sentinel  #196 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #196 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #196 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #196 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #196 (line in Coconut source)
                if _coconut_match_args_len == 1:  #196 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #196 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_38, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_38) == 2):  #196 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)  #196 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_38[0]  #196 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_38[1]  #196 (line in Coconut source)
                        if not _coconut_match_kwargs:  #196 (line in Coconut source)
                            _coconut_match_check_11 = True  #196 (line in Coconut source)
                if _coconut_match_check_11:  #196 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #196 (line in Coconut source)
                        x = _coconut_match_set_name_x  #196 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #196 (line in Coconut source)
                        y = _coconut_match_set_name_y  #196 (line in Coconut source)
                if _coconut_match_check_11 and (_coconut_match_temp_37):  #196 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def __first__(self) -> Star = Star(def ((x, y)) => fmap(b => (b, y), self.runStar(x)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #196 (line in Coconut source)
                if _coconut_match_check_11 is False:  #196 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def __first__(self) -> Star = Star(def ((x, y)) => fmap(b => (b, y), self.runStar(x)))', _coconut_match_args)  #196 (line in Coconut source)
                return fmap(lambda b: (b, y), self.runStar(x))  #196 (line in Coconut source)

        return _coconut_tail_call_of(Star)(((lambda _coconut_lambda_arg_0: ([(fmap(lambda b: (b, y), self.runStar(x))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4))  #196 (line in Coconut source)


    @_coconut_tco  #198 (line in Coconut source)
    def __second__(self) -> Star:  #198 (line in Coconut source)
        if TYPE_CHECKING:  #198 (line in Coconut source)
            _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([(fmap(lambda b: (x, b), self.runStar(y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #198 (line in Coconut source)
        else:  #198 (line in Coconut source)
            @_coconut_mark_as_match  #198 (line in Coconut source)
            def _coconut_lambda_5(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #198 (line in Coconut source)
                _coconut_match_check_12 = False  #198 (line in Coconut source)
                _coconut_match_temp_39 = False  #198 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #198 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #198 (line in Coconut source)
                if TYPE_CHECKING:  #198 (line in Coconut source)
                    x = _coconut_sentinel  #198 (line in Coconut source)
                    y = _coconut_sentinel  #198 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #198 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #198 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #198 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #198 (line in Coconut source)
                if _coconut_match_args_len == 1:  #198 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[0]  #198 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_40, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_40) == 2):  #198 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)  #198 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_40[0]  #198 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_40[1]  #198 (line in Coconut source)
                        if not _coconut_match_kwargs:  #198 (line in Coconut source)
                            _coconut_match_check_12 = True  #198 (line in Coconut source)
                if _coconut_match_check_12:  #198 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #198 (line in Coconut source)
                        x = _coconut_match_set_name_x  #198 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #198 (line in Coconut source)
                        y = _coconut_match_set_name_y  #198 (line in Coconut source)
                if _coconut_match_check_12 and (_coconut_match_temp_39):  #198 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def __second__(self) -> Star = Star(def ((x, y)) => fmap(b => (x, b), self.runStar(y)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #198 (line in Coconut source)
                if _coconut_match_check_12 is False:  #198 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def __second__(self) -> Star = Star(def ((x, y)) => fmap(b => (x, b), self.runStar(y)))', _coconut_match_args)  #198 (line in Coconut source)
                return fmap(lambda b: (x, b), self.runStar(y))  #198 (line in Coconut source)

        return _coconut_tail_call_of(Star)(((lambda _coconut_lambda_arg_0: ([(fmap(lambda b: (x, b), self.runStar(y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5))  #198 (line in Coconut source)


    @_coconut_tco  #200 (line in Coconut source)
    def __left__(self) -> Star:  #200 (line in Coconut source)
        return _coconut_tail_call_of(Star)(lambda e: either(_coconut_base_compose(self.runStar, (_coconut_partial(fmap, Left), 0, False)), _coconut_base_compose(Right, (pure, 0, False)), e))  #200 (line in Coconut source)


    @_coconut_tco  #202 (line in Coconut source)
    def __right__(self) -> Star:  #202 (line in Coconut source)
        return _coconut_tail_call_of(Star)(lambda e: either(_coconut_base_compose(Left, (pure, 0, False)), _coconut_base_compose(self.runStar, (_coconut_partial(fmap, Right), 0, False)), e))  #202 (line in Coconut source)


    @_coconut_tco  #204 (line in Coconut source)
    def __wander__(self, trav: _Traversal) -> Star:  #204 (line in Coconut source)
        return _coconut_tail_call_of(Star)(trav(self.runStar))  #204 (line in Coconut source)


    @_coconut_tco  #206 (line in Coconut source)
    def __call__(self, x: T.Any) -> T.Any:  #206 (line in Coconut source)
        return _coconut_tail_call_of(self.runStar)(x)  #206 (line in Coconut source)



class Costar(_coconut.typing.NamedTuple("Costar", [("runCostar", '_coconut.typing.Callable[[T.Any], T.Any]')]), Wrapper):  #209 (line in Coconut source)
    """
    newtype Costar f d c = Costar {runCostar :: f d -> c}
    -- a co-Kleisli arrow as a profunctor: its inputs are in a Functor
    """  #213 (line in Coconut source)

    __slots__ = ()  #209 (line in Coconut source)
    _coconut_is_data = True  #209 (line in Coconut source)
    __match_args__ = ('runCostar',)  #209 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #209 (line in Coconut source)
    def __eq__(self, other):  #209 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #209 (line in Coconut source)
    def __hash__(self):  #209 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #209 (line in Coconut source)
    if not TYPE_CHECKING:  #209 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #209 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #209 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #209 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #209 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runCostar,) = _coconut.data_field_getters(1)  #209 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #209 (line in Coconut source)

    @_coconut_tco  #215 (line in Coconut source)
    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> Costar:  #215 (line in Coconut source)
        return _coconut_tail_call_of(Costar)(_coconut_base_compose(_coconut_partial(fmap, f), (self.runCostar, 0, False), (g, 0, False)))  #215 (line in Coconut source)


    @_coconut_tco  #217 (line in Coconut source)
    def __fmap__(self, g: _coconut.typing.Callable[[T.Any], T.Any]) -> Costar:  #217 (line in Coconut source)
        return _coconut_tail_call_of(Costar)(_coconut_base_compose(self.runCostar, (g, 0, False)))  #217 (line in Coconut source)


    @_coconut_tco  #219 (line in Coconut source)
    def __closed__(self) -> Costar:  #219 (line in Coconut source)
        return _coconut_tail_call_of(Costar)(lambda fs: lambda x: self.runCostar(fmap(lambda f: f(x), fs)))  #219 (line in Coconut source)


    @_coconut_tco  #221 (line in Coconut source)
    def __call__(self, x: T.Any) -> T.Any:  #221 (line in Coconut source)
        return _coconut_tail_call_of(self.runCostar)(x)  #221 (line in Coconut source)



class Forget(_coconut.typing.NamedTuple("Forget", [("runForget", '_coconut.typing.Callable[[T.Any], T.Any]')]), Wrapper):  #224 (line in Coconut source)
    """
    newtype Forget r a b = Forget {runForget :: a -> r}
    -- a getter as a profunctor: it never produces a b, so mapping the
    --  output does nothing (and left' needs r to be a Monoid)
    """  #229 (line in Coconut source)

    __slots__ = ()  #224 (line in Coconut source)
    _coconut_is_data = True  #224 (line in Coconut source)
    __match_args__ = ('runForget',)  #224 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #224 (line in Coconut source)
    def __eq__(self, other):  #224 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #224 (line in Coconut source)
    def __hash__(self):  #224 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #224 (line in Coconut source)
    if not TYPE_CHECKING:  #224 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #224 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #224 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #224 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #224 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runForget,) = _coconut.data_field_getters(1)  #224 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #224 (line in Coconut source)

    @_coconut_tco  #231 (line in Coconut source)
    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> Forget:  #231 (line in Coconut source)
        return _coconut_tail_call_of(Forget)(_coconut_base_compose(f, (self.runForget, 0, False)))  #231 (line in Coconut source)


    def __fmap__(self, g: _coconut.typing.Callable[[T.Any], T.Any]) -> Forget:  #233 (line in Coconut source)
        return self  #233 (line in Coconut source)


    @_coconut_tco  #235 (line in Coconut source)
    def __first__(self) -> Forget:  #235 (line in Coconut source)
        return _coconut_tail_call_of(Forget)(_coconut_base_compose(_coconut.operator.itemgetter((0)), (self.runForget, 0, False)))  #235 (line in Coconut source)


    @_coconut_tco  #237 (line in Coconut source)
    def __second__(self) -> Forget:  #237 (line in Coconut source)
        return _coconut_tail_call_of(Forget)(_coconut_base_compose(_coconut.operator.itemgetter((1)), (self.runForget, 0, False)))  #237 (line in Coconut source)


    @_coconut_tco  #239 (line in Coconut source)
    def __left__(self) -> Forget:  #239 (line in Coconut source)
        return _coconut_tail_call_of(Forget)(lambda e: either(self.runForget, lambda _: mempty, e))  #239 (line in Coconut source)


    @_coconut_tco  #241 (line in Coconut source)
    def __right__(self) -> Forget:  #241 (line in Coconut source)
        return _coconut_tail_call_of(Forget)(lambda e: either(lambda _: mempty, self.runForget, e))  #241 (line in Coconut source)


    @_coconut_tco  #243 (line in Coconut source)
    def __wander__(self, trav: _Traversal) -> Forget:  #243 (line in Coconut source)
        return _coconut_tail_call_of(Forget)(lambda s: ((asTypeOf)(trav(_coconut_base_compose(self.runForget, (Const, 0, False)))(s), Const(mempty))).getConst)  #244 (line in Coconut source)



__all__ = ["Profunctor", "dimap", "lmap", "rmap", "first_", "second_", "uncurry_", "strong", "left_", "right_", "closed", "curry_", "map_", "wander", "traverseP", "Star", "Costar", "Forget"]  #247 (line in Coconut source)
