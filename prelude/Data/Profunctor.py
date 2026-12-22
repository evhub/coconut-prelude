#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcf64266d

# Compiled with Coconut version 3.4.0-post_dev10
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
_coconut_header_info = ('3.4.0-post_dev10', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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

from prelude.base.instances import defines  #22 (line in Coconut source)
from prelude.base.instances import method  #22 (line in Coconut source)
from prelude.base.classes import fmap  #23 (line in Coconut source)
from prelude.base.classes import pure  #23 (line in Coconut source)
from prelude.base.classes import mempty  #23 (line in Coconut source)
from prelude.base.classes import asTypeOf  #23 (line in Coconut source)
from prelude.base.types import Either  #24 (line in Coconut source)
from prelude.base.types import Left  #24 (line in Coconut source)
from prelude.base.types import Right  #24 (line in Coconut source)
from prelude.base.types import either  #24 (line in Coconut source)
from prelude.base.foldable import traverse  #25 (line in Coconut source)
from prelude.base.newtype import Wrapper  #26 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #27 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #28 (line in Coconut source)


class Profunctor(T.Protocol):  #31 (line in Coconut source)
    """
    class Profunctor p where
        dimap :: (a -> b) -> (c -> d) -> p b c -> p a d
    """  #35 (line in Coconut source)
    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any], /) -> T.Any:  #36 (line in Coconut source)
        ...  #36 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #36 (line in Coconut source)

if TYPE_CHECKING:  #39 (line in Coconut source)
    @_coconut_tco  #39 (line in Coconut source)
    def dimap(f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> T.Any:  #39 (line in Coconut source)
        """
    dimap :: Profunctor p => (a -> b) -> (c -> d) -> p b c -> p a d
    -- maps the input with f and the output with g: for a function, f ..> p ..> g
    """  #39 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    @_coconut_tco  #39 (line in Coconut source)
    @_coconut_mark_as_match  #43 (line in Coconut source)
    def dimap(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #39 (line in Coconut source)
        """
    dimap :: Profunctor p => (a -> b) -> (c -> d) -> p b c -> p a d
    -- maps the input with f and the output with g: for a function, f ..> p ..> g
    """  #39 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #39 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #39 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #39 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #39 (line in Coconut source)
        if TYPE_CHECKING:  #39 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #39 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #39 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #39 (line in Coconut source)
        if not _coconut_match_check_0:  #45 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #45 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #45 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #45 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #45 (line in Coconut source)
            if TYPE_CHECKING:  #45 (line in Coconut source)
                f = _coconut_sentinel  #45 (line in Coconut source)
                g = _coconut_sentinel  #45 (line in Coconut source)
                p = _coconut_sentinel  #45 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #45 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #45 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #45 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_0  #45 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_1  #45 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_2  #45 (line in Coconut source)
                if not _coconut_match_kwargs:  #45 (line in Coconut source)
                    _coconut_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)
                if _coconut_match_set_name_f is not _coconut_sentinel:  #45 (line in Coconut source)
                    f = _coconut_match_set_name_f  #45 (line in Coconut source)
                if _coconut_match_set_name_g is not _coconut_sentinel:  #45 (line in Coconut source)
                    g = _coconut_match_set_name_g  #45 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #45 (line in Coconut source)
                    p = _coconut_match_set_name_p  #45 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(p, "__dimap__")):  #45 (line in Coconut source)
                _coconut_match_check_0 = False  #45 (line in Coconut source)

            if _coconut_match_check_0:  #45 (line in Coconut source)

                    if TYPE_CHECKING:  #45 (line in Coconut source)
                        assert (defines)(p, "__dimap__")  #45 (line in Coconut source)
                    return _coconut_tail_call_of(method(p, "__dimap__"))(f, g)  #45 (line in Coconut source)

        if not _coconut_match_check_0:  #46 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #46 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #46 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #46 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #46 (line in Coconut source)
            if TYPE_CHECKING:  #46 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #46 (line in Coconut source)
                f = _coconut_sentinel  #46 (line in Coconut source)
                g = _coconut_sentinel  #46 (line in Coconut source)
                p = _coconut_sentinel  #46 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #46 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #46 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #46 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #46 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_3  #46 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_4  #46 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_5  #46 (line in Coconut source)
                if not _coconut_match_kwargs:  #46 (line in Coconut source)
                    _coconut_match_check_0 = True  #46 (line in Coconut source)
            if _coconut_match_check_0:  #46 (line in Coconut source)
                if _coconut_match_set_name_f is not _coconut_sentinel:  #46 (line in Coconut source)
                    f = _coconut_match_set_name_f  #46 (line in Coconut source)
                if _coconut_match_set_name_g is not _coconut_sentinel:  #46 (line in Coconut source)
                    g = _coconut_match_set_name_g  #46 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #46 (line in Coconut source)
                    p = _coconut_match_set_name_p  #46 (line in Coconut source)
            if _coconut_match_check_0 and not (callable(p)):  #46 (line in Coconut source)
                _coconut_match_check_0 = False  #46 (line in Coconut source)

            if _coconut_match_check_0:  #46 (line in Coconut source)

                    if TYPE_CHECKING:  #46 (line in Coconut source)
                        assert callable(p)  #46 (line in Coconut source)
                    return _coconut_base_compose(f, (p, 0, False), (g, 0, False))  #46 (line in Coconut source)

        if not _coconut_match_check_0:  #47 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #47 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #47 (line in Coconut source)
            if TYPE_CHECKING:  #47 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #47 (line in Coconut source)
                p = _coconut_sentinel  #47 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #47 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_6  #47 (line in Coconut source)
                if not _coconut_match_kwargs:  #47 (line in Coconut source)
                    _coconut_match_check_0 = True  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #47 (line in Coconut source)
                    p = _coconut_match_set_name_p  #47 (line in Coconut source)

            if _coconut_match_check_0:  #47 (line in Coconut source)

                    raise TypeError("dimap: {_coconut_format_0} is not a Profunctor".format(_coconut_format_0=(type(p).__name__)))  #48 (line in Coconut source)



        if _coconut_match_check_0 is False:  #39 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def dimap:', _coconut_match_args)  #39 (line in Coconut source)




@_coconut_tco  #51 (line in Coconut source)
def lmap(f: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> T.Any:  #51 (line in Coconut source)
    """
    lmap :: Profunctor p => (a -> b) -> p b c -> p a c
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of(dimap)(f, ident, p)  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lmap)  #51 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def rmap(g: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> T.Any:  #58 (line in Coconut source)
    """
    rmap :: Profunctor p => (b -> c) -> p a b -> p a c
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(dimap)(ident, g, p)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rmap)  #58 (line in Coconut source)


def _swap(pair: (_coconut.typing.Tuple[T.Any, T.Any])) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #65 (line in Coconut source)
    return (pair[1], pair[0])  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_swap)  #65 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def _mirror(e: Either) -> Either:  #68 (line in Coconut source)
    return _coconut_tail_call_of(either)(Right, Left, e)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mirror)  #68 (line in Coconut source)


if TYPE_CHECKING:  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    def first_(p: T.Any) -> T.Any:  #71 (line in Coconut source)
        """
    first' :: Strong p => p a b -> p (a, c) (b, c)
    """  #71 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #71 (line in Coconut source)
else:  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    @_coconut_mark_as_match  #74 (line in Coconut source)
    def first_(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #71 (line in Coconut source)
        """
    first' :: Strong p => p a b -> p (a, c) (b, c)
    """  #71 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #71 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #71 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #71 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #71 (line in Coconut source)
        if TYPE_CHECKING:  #71 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #71 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #71 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #71 (line in Coconut source)
        if not _coconut_match_check_1:  #76 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #76 (line in Coconut source)
            if TYPE_CHECKING:  #76 (line in Coconut source)
                p = _coconut_sentinel  #76 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #76 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_7  #76 (line in Coconut source)
                if not _coconut_match_kwargs:  #76 (line in Coconut source)
                    _coconut_match_check_1 = True  #76 (line in Coconut source)
            if _coconut_match_check_1:  #76 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #76 (line in Coconut source)
                    p = _coconut_match_set_name_p  #76 (line in Coconut source)
            if _coconut_match_check_1 and not ((defines)(p, "__first__")):  #76 (line in Coconut source)
                _coconut_match_check_1 = False  #76 (line in Coconut source)

            if _coconut_match_check_1:  #76 (line in Coconut source)

                    if TYPE_CHECKING:  #76 (line in Coconut source)
                        assert (defines)(p, "__first__")  #76 (line in Coconut source)
                    return _coconut_tail_call_of(method(p, "__first__"))()  #76 (line in Coconut source)

        if not _coconut_match_check_1:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #77 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #77 (line in Coconut source)
                p = _coconut_sentinel  #77 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #77 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_8  #77 (line in Coconut source)
                if not _coconut_match_kwargs:  #77 (line in Coconut source)
                    _coconut_match_check_1 = True  #77 (line in Coconut source)
            if _coconut_match_check_1:  #77 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #77 (line in Coconut source)
                    p = _coconut_match_set_name_p  #77 (line in Coconut source)
            if _coconut_match_check_1 and not ((defines)(p, "__second__")):  #77 (line in Coconut source)
                _coconut_match_check_1 = False  #77 (line in Coconut source)

            if _coconut_match_check_1:  #77 (line in Coconut source)

                    if TYPE_CHECKING:  #77 (line in Coconut source)
                        assert (defines)(p, "__second__")  #77 (line in Coconut source)
                    return _coconut_tail_call_of(dimap)(_swap, _swap, method(p, "__second__")())  #77 (line in Coconut source)

        if not _coconut_match_check_1:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #78 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #78 (line in Coconut source)
            if TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #78 (line in Coconut source)
                p = _coconut_sentinel  #78 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #78 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_9  #78 (line in Coconut source)
                if not _coconut_match_kwargs:  #78 (line in Coconut source)
                    _coconut_match_check_1 = True  #78 (line in Coconut source)
            if _coconut_match_check_1:  #78 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #78 (line in Coconut source)
                    p = _coconut_match_set_name_p  #78 (line in Coconut source)
            if _coconut_match_check_1 and not (callable(p)):  #78 (line in Coconut source)
                _coconut_match_check_1 = False  #78 (line in Coconut source)

            if _coconut_match_check_1:  #78 (line in Coconut source)

                    if TYPE_CHECKING:  #78 (line in Coconut source)
                        assert callable(p)  #78 (line in Coconut source)
                    @_coconut_mark_as_match  #79 (line in Coconut source)
                    def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #79 (line in Coconut source)
                        _coconut_match_check_2 = False  #79 (line in Coconut source)
                        _coconut_match_temp_10 = False  #79 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #79 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #79 (line in Coconut source)
                        if TYPE_CHECKING:  #79 (line in Coconut source)
                            x = _coconut_sentinel  #79 (line in Coconut source)
                            y = _coconut_sentinel  #79 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #79 (line in Coconut source)
                        if _coconut_match_first_arg is not _coconut_sentinel:  #79 (line in Coconut source)
                            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #79 (line in Coconut source)
                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #79 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #79 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_args[0]  #79 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_11, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2):  #79 (line in Coconut source)
                                _coconut_match_temp_10 = _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)  #79 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_11[0]  #79 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_11[1]  #79 (line in Coconut source)
                                if not _coconut_match_kwargs:  #79 (line in Coconut source)
                                    _coconut_match_check_2 = True  #79 (line in Coconut source)
                        if _coconut_match_check_2:  #79 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #79 (line in Coconut source)
                                x = _coconut_match_set_name_x  #79 (line in Coconut source)
                            if _coconut_match_set_name_y is not _coconut_sentinel:  #79 (line in Coconut source)
                                y = _coconut_match_set_name_y  #79 (line in Coconut source)
                        if _coconut_match_check_2 and (_coconut_match_temp_10):  #79 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(p if callable(p)) = def ((x, y)) => (p(x), y)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #79 (line in Coconut source)
                        if _coconut_match_check_2 is False:  #79 (line in Coconut source)
                            raise _coconut_FunctionMatchError('case(p if callable(p)) = def ((x, y)) => (p(x), y)', _coconut_match_args)  #79 (line in Coconut source)
                        return (p(x), y)  #79 (line in Coconut source)

                    return _coconut_lambda_0  #78 (line in Coconut source)

        if not _coconut_match_check_1:  #79 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #79 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #79 (line in Coconut source)
            if TYPE_CHECKING:  #79 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #79 (line in Coconut source)
                p = _coconut_sentinel  #79 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #79 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_12  #79 (line in Coconut source)
                if not _coconut_match_kwargs:  #79 (line in Coconut source)
                    _coconut_match_check_1 = True  #79 (line in Coconut source)
            if _coconut_match_check_1:  #79 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #79 (line in Coconut source)
                    p = _coconut_match_set_name_p  #79 (line in Coconut source)

            if _coconut_match_check_1:  #79 (line in Coconut source)

                    raise TypeError("first': {_coconut_format_0} is not Strong".format(_coconut_format_0=(type(p).__name__)))  #80 (line in Coconut source)



        if _coconut_match_check_1 is False:  #71 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def first_:', _coconut_match_args)  #71 (line in Coconut source)




if TYPE_CHECKING:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    def second_(p: T.Any) -> T.Any:  #83 (line in Coconut source)
        """
    second' :: Strong p => p a b -> p (c, a) (c, b)
    """  #83 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #83 (line in Coconut source)
else:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    @_coconut_mark_as_match  #86 (line in Coconut source)
    def second_(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)
        """
    second' :: Strong p => p a b -> p (c, a) (c, b)
    """  #83 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #83 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #83 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #83 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #83 (line in Coconut source)
        if TYPE_CHECKING:  #83 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #83 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #83 (line in Coconut source)
        if not _coconut_match_check_3:  #88 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #88 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #88 (line in Coconut source)
            if TYPE_CHECKING:  #88 (line in Coconut source)
                p = _coconut_sentinel  #88 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #88 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_13  #88 (line in Coconut source)
                if not _coconut_match_kwargs:  #88 (line in Coconut source)
                    _coconut_match_check_3 = True  #88 (line in Coconut source)
            if _coconut_match_check_3:  #88 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #88 (line in Coconut source)
                    p = _coconut_match_set_name_p  #88 (line in Coconut source)
            if _coconut_match_check_3 and not ((defines)(p, "__second__")):  #88 (line in Coconut source)
                _coconut_match_check_3 = False  #88 (line in Coconut source)

            if _coconut_match_check_3:  #88 (line in Coconut source)

                    if TYPE_CHECKING:  #88 (line in Coconut source)
                        assert (defines)(p, "__second__")  #88 (line in Coconut source)
                    return _coconut_tail_call_of(method(p, "__second__"))()  #88 (line in Coconut source)

        if not _coconut_match_check_3:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #89 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #89 (line in Coconut source)
            if TYPE_CHECKING:  #89 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #89 (line in Coconut source)
                p = _coconut_sentinel  #89 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #89 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_14  #89 (line in Coconut source)
                if not _coconut_match_kwargs:  #89 (line in Coconut source)
                    _coconut_match_check_3 = True  #89 (line in Coconut source)
            if _coconut_match_check_3:  #89 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #89 (line in Coconut source)
                    p = _coconut_match_set_name_p  #89 (line in Coconut source)
            if _coconut_match_check_3 and not ((defines)(p, "__first__")):  #89 (line in Coconut source)
                _coconut_match_check_3 = False  #89 (line in Coconut source)

            if _coconut_match_check_3:  #89 (line in Coconut source)

                    if TYPE_CHECKING:  #89 (line in Coconut source)
                        assert (defines)(p, "__first__")  #89 (line in Coconut source)
                    return _coconut_tail_call_of(dimap)(_swap, _swap, method(p, "__first__")())  #89 (line in Coconut source)

        if not _coconut_match_check_3:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #90 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #90 (line in Coconut source)
            if TYPE_CHECKING:  #90 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #90 (line in Coconut source)
                p = _coconut_sentinel  #90 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #90 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_15  #90 (line in Coconut source)
                if not _coconut_match_kwargs:  #90 (line in Coconut source)
                    _coconut_match_check_3 = True  #90 (line in Coconut source)
            if _coconut_match_check_3:  #90 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #90 (line in Coconut source)
                    p = _coconut_match_set_name_p  #90 (line in Coconut source)
            if _coconut_match_check_3 and not (callable(p)):  #90 (line in Coconut source)
                _coconut_match_check_3 = False  #90 (line in Coconut source)

            if _coconut_match_check_3:  #90 (line in Coconut source)

                    if TYPE_CHECKING:  #90 (line in Coconut source)
                        assert callable(p)  #90 (line in Coconut source)
                    @_coconut_mark_as_match  #91 (line in Coconut source)
                    def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #91 (line in Coconut source)
                        _coconut_match_check_4 = False  #91 (line in Coconut source)
                        _coconut_match_temp_16 = False  #91 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #91 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #91 (line in Coconut source)
                        if TYPE_CHECKING:  #91 (line in Coconut source)
                            x = _coconut_sentinel  #91 (line in Coconut source)
                            y = _coconut_sentinel  #91 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #91 (line in Coconut source)
                        if _coconut_match_first_arg is not _coconut_sentinel:  #91 (line in Coconut source)
                            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #91 (line in Coconut source)
                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #91 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #91 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_args[0]  #91 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_17, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 2):  #91 (line in Coconut source)
                                _coconut_match_temp_16 = _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)  #91 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_17[0]  #91 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_17[1]  #91 (line in Coconut source)
                                if not _coconut_match_kwargs:  #91 (line in Coconut source)
                                    _coconut_match_check_4 = True  #91 (line in Coconut source)
                        if _coconut_match_check_4:  #91 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #91 (line in Coconut source)
                                x = _coconut_match_set_name_x  #91 (line in Coconut source)
                            if _coconut_match_set_name_y is not _coconut_sentinel:  #91 (line in Coconut source)
                                y = _coconut_match_set_name_y  #91 (line in Coconut source)
                        if _coconut_match_check_4 and (_coconut_match_temp_16):  #91 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(p if callable(p)) = def ((x, y)) => (x, p(y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #91 (line in Coconut source)
                        if _coconut_match_check_4 is False:  #91 (line in Coconut source)
                            raise _coconut_FunctionMatchError('case(p if callable(p)) = def ((x, y)) => (x, p(y))', _coconut_match_args)  #91 (line in Coconut source)
                        return (x, p(y))  #91 (line in Coconut source)

                    return _coconut_lambda_1  #90 (line in Coconut source)

        if not _coconut_match_check_3:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #91 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #91 (line in Coconut source)
            if TYPE_CHECKING:  #91 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #91 (line in Coconut source)
                p = _coconut_sentinel  #91 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #91 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_18  #91 (line in Coconut source)
                if not _coconut_match_kwargs:  #91 (line in Coconut source)
                    _coconut_match_check_3 = True  #91 (line in Coconut source)
            if _coconut_match_check_3:  #91 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #91 (line in Coconut source)
                    p = _coconut_match_set_name_p  #91 (line in Coconut source)

            if _coconut_match_check_3:  #91 (line in Coconut source)

                    raise TypeError("second': {_coconut_format_0} is not Strong".format(_coconut_format_0=(type(p).__name__)))  #92 (line in Coconut source)



        if _coconut_match_check_3 is False:  #83 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def second_:', _coconut_match_args)  #83 (line in Coconut source)




@_coconut_tco  #95 (line in Coconut source)
def uncurry_(p: T.Any) -> T.Any:  #95 (line in Coconut source)
    """
    uncurry' :: Strong p => p a (b -> c) -> p (a, b) c
    """  #98 (line in Coconut source)
    if TYPE_CHECKING:  #99 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #99 (line in Coconut source)
    else:  #99 (line in Coconut source)
        @_coconut_tco  #99 (line in Coconut source)
        @_coconut_mark_as_match  #99 (line in Coconut source)
        def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #99 (line in Coconut source)
            _coconut_match_check_5 = False  #99 (line in Coconut source)
            _coconut_match_temp_19 = False  #99 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #99 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #99 (line in Coconut source)
            if TYPE_CHECKING:  #99 (line in Coconut source)
                f = _coconut_sentinel  #99 (line in Coconut source)
                x = _coconut_sentinel  #99 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #99 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #99 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #99 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #99 (line in Coconut source)
            if _coconut_match_args_len == 1:  #99 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #99 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_20, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 2):  #99 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)  #99 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_20[0]  #99 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20[1]  #99 (line in Coconut source)
                    if not _coconut_match_kwargs:  #99 (line in Coconut source)
                        _coconut_match_check_5 = True  #99 (line in Coconut source)
            if _coconut_match_check_5:  #99 (line in Coconut source)
                if _coconut_match_set_name_f is not _coconut_sentinel:  #99 (line in Coconut source)
                    f = _coconut_match_set_name_f  #99 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #99 (line in Coconut source)
                    x = _coconut_match_set_name_x  #99 (line in Coconut source)
            if _coconut_match_check_5 and (_coconut_match_temp_19):  #99 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'rmap((def ((f, x)) => f(x)), first_(p))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #99 (line in Coconut source)
            if _coconut_match_check_5 is False:  #99 (line in Coconut source)
                raise _coconut_FunctionMatchError('rmap((def ((f, x)) => f(x)), first_(p))', _coconut_match_args)  #99 (line in Coconut source)
            return _coconut_tail_call_of(f)(x)  #99 (line in Coconut source)

    return _coconut_tail_call_of(rmap)((((lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)), first_(p))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncurry_)  #95 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def strong(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], p: T.Any) -> T.Any:  #102 (line in Coconut source)
    """
    strong :: Strong p => (a -> b -> c) -> p a b -> p a c
    -- the output combined with the input: for a function, x => func(x, p(x))
    """  #106 (line in Coconut source)
    if TYPE_CHECKING:  #107 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(func(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #107 (line in Coconut source)
    else:  #107 (line in Coconut source)
        @_coconut_tco  #107 (line in Coconut source)
        @_coconut_mark_as_match  #107 (line in Coconut source)
        def _coconut_lambda_3(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #107 (line in Coconut source)
            _coconut_match_check_6 = False  #107 (line in Coconut source)
            _coconut_match_temp_21 = False  #107 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #107 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #107 (line in Coconut source)
            if TYPE_CHECKING:  #107 (line in Coconut source)
                x = _coconut_sentinel  #107 (line in Coconut source)
                y = _coconut_sentinel  #107 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #107 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #107 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #107 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #107 (line in Coconut source)
            if _coconut_match_args_len == 1:  #107 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #107 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_22, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_22) == 2):  #107 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)  #107 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_22[0]  #107 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_22[1]  #107 (line in Coconut source)
                    if not _coconut_match_kwargs:  #107 (line in Coconut source)
                        _coconut_match_check_6 = True  #107 (line in Coconut source)
            if _coconut_match_check_6:  #107 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #107 (line in Coconut source)
                    x = _coconut_match_set_name_x  #107 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #107 (line in Coconut source)
                    y = _coconut_match_set_name_y  #107 (line in Coconut source)
            if _coconut_match_check_6 and (_coconut_match_temp_21):  #107 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'dimap(x => (x, x), (def ((x, y)) => func(x, y)), second_(p))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #107 (line in Coconut source)
            if _coconut_match_check_6 is False:  #107 (line in Coconut source)
                raise _coconut_FunctionMatchError('dimap(x => (x, x), (def ((x, y)) => func(x, y)), second_(p))', _coconut_match_args)  #107 (line in Coconut source)
            return _coconut_tail_call_of(func)(x, y)  #107 (line in Coconut source)

    return _coconut_tail_call_of(dimap)(lambda x: (x, x), (((lambda _coconut_lambda_arg_0: ([(func(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)), second_(p))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strong)  #102 (line in Coconut source)


if TYPE_CHECKING:  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    def left_(p: T.Any) -> T.Any:  #110 (line in Coconut source)
        """
    left' :: Choice p => p a b -> p (Either a c) (Either b c)
    """  #110 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #110 (line in Coconut source)
else:  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    @_coconut_mark_as_match  #113 (line in Coconut source)
    def left_(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #110 (line in Coconut source)
        """
    left' :: Choice p => p a b -> p (Either a c) (Either b c)
    """  #110 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #110 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #110 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #110 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #110 (line in Coconut source)
        if TYPE_CHECKING:  #110 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #110 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #110 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #110 (line in Coconut source)
        if not _coconut_match_check_7:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #115 (line in Coconut source)
            if TYPE_CHECKING:  #115 (line in Coconut source)
                p = _coconut_sentinel  #115 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #115 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_23  #115 (line in Coconut source)
                if not _coconut_match_kwargs:  #115 (line in Coconut source)
                    _coconut_match_check_7 = True  #115 (line in Coconut source)
            if _coconut_match_check_7:  #115 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #115 (line in Coconut source)
                    p = _coconut_match_set_name_p  #115 (line in Coconut source)
            if _coconut_match_check_7 and not ((defines)(p, "__left__")):  #115 (line in Coconut source)
                _coconut_match_check_7 = False  #115 (line in Coconut source)

            if _coconut_match_check_7:  #115 (line in Coconut source)

                    if TYPE_CHECKING:  #115 (line in Coconut source)
                        assert (defines)(p, "__left__")  #115 (line in Coconut source)
                    return _coconut_tail_call_of(method(p, "__left__"))()  #115 (line in Coconut source)

        if not _coconut_match_check_7:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #116 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #116 (line in Coconut source)
            if TYPE_CHECKING:  #116 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #116 (line in Coconut source)
                p = _coconut_sentinel  #116 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #116 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_24  #116 (line in Coconut source)
                if not _coconut_match_kwargs:  #116 (line in Coconut source)
                    _coconut_match_check_7 = True  #116 (line in Coconut source)
            if _coconut_match_check_7:  #116 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #116 (line in Coconut source)
                    p = _coconut_match_set_name_p  #116 (line in Coconut source)
            if _coconut_match_check_7 and not ((defines)(p, "__right__")):  #116 (line in Coconut source)
                _coconut_match_check_7 = False  #116 (line in Coconut source)

            if _coconut_match_check_7:  #116 (line in Coconut source)

                    if TYPE_CHECKING:  #116 (line in Coconut source)
                        assert (defines)(p, "__right__")  #116 (line in Coconut source)
                    return _coconut_tail_call_of(dimap)(_mirror, _mirror, method(p, "__right__")())  #116 (line in Coconut source)

        if not _coconut_match_check_7:  #117 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #117 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #117 (line in Coconut source)
            if TYPE_CHECKING:  #117 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #117 (line in Coconut source)
                p = _coconut_sentinel  #117 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #117 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_25  #117 (line in Coconut source)
                if not _coconut_match_kwargs:  #117 (line in Coconut source)
                    _coconut_match_check_7 = True  #117 (line in Coconut source)
            if _coconut_match_check_7:  #117 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #117 (line in Coconut source)
                    p = _coconut_match_set_name_p  #117 (line in Coconut source)
            if _coconut_match_check_7 and not (callable(p)):  #117 (line in Coconut source)
                _coconut_match_check_7 = False  #117 (line in Coconut source)

            if _coconut_match_check_7:  #117 (line in Coconut source)

                    if TYPE_CHECKING:  #117 (line in Coconut source)
                        assert callable(p)  #117 (line in Coconut source)
                    return lambda e: either(lambda x: Left(p(x)), Right, e)  #117 (line in Coconut source)

        if not _coconut_match_check_7:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #118 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #118 (line in Coconut source)
            if TYPE_CHECKING:  #118 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #118 (line in Coconut source)
                p = _coconut_sentinel  #118 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #118 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_26  #118 (line in Coconut source)
                if not _coconut_match_kwargs:  #118 (line in Coconut source)
                    _coconut_match_check_7 = True  #118 (line in Coconut source)
            if _coconut_match_check_7:  #118 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #118 (line in Coconut source)
                    p = _coconut_match_set_name_p  #118 (line in Coconut source)

            if _coconut_match_check_7:  #118 (line in Coconut source)

                    raise TypeError("left': {_coconut_format_0} is not a Choice".format(_coconut_format_0=(type(p).__name__)))  #119 (line in Coconut source)



        if _coconut_match_check_7 is False:  #110 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def left_:', _coconut_match_args)  #110 (line in Coconut source)




if TYPE_CHECKING:  #122 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    def right_(p: T.Any) -> T.Any:  #122 (line in Coconut source)
        """
    right' :: Choice p => p a b -> p (Either c a) (Either c b)
    """  #122 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #122 (line in Coconut source)
else:  #122 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    @_coconut_mark_as_match  #125 (line in Coconut source)
    def right_(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #122 (line in Coconut source)
        """
    right' :: Choice p => p a b -> p (Either c a) (Either c b)
    """  #122 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #122 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #122 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #122 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #122 (line in Coconut source)
        if TYPE_CHECKING:  #122 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #122 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #122 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #122 (line in Coconut source)
        if not _coconut_match_check_8:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #127 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #127 (line in Coconut source)
            if TYPE_CHECKING:  #127 (line in Coconut source)
                p = _coconut_sentinel  #127 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #127 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_27  #127 (line in Coconut source)
                if not _coconut_match_kwargs:  #127 (line in Coconut source)
                    _coconut_match_check_8 = True  #127 (line in Coconut source)
            if _coconut_match_check_8:  #127 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #127 (line in Coconut source)
                    p = _coconut_match_set_name_p  #127 (line in Coconut source)
            if _coconut_match_check_8 and not ((defines)(p, "__right__")):  #127 (line in Coconut source)
                _coconut_match_check_8 = False  #127 (line in Coconut source)

            if _coconut_match_check_8:  #127 (line in Coconut source)

                    if TYPE_CHECKING:  #127 (line in Coconut source)
                        assert (defines)(p, "__right__")  #127 (line in Coconut source)
                    return _coconut_tail_call_of(method(p, "__right__"))()  #127 (line in Coconut source)

        if not _coconut_match_check_8:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #128 (line in Coconut source)
            if TYPE_CHECKING:  #128 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #128 (line in Coconut source)
                p = _coconut_sentinel  #128 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #128 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_28  #128 (line in Coconut source)
                if not _coconut_match_kwargs:  #128 (line in Coconut source)
                    _coconut_match_check_8 = True  #128 (line in Coconut source)
            if _coconut_match_check_8:  #128 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #128 (line in Coconut source)
                    p = _coconut_match_set_name_p  #128 (line in Coconut source)
            if _coconut_match_check_8 and not ((defines)(p, "__left__")):  #128 (line in Coconut source)
                _coconut_match_check_8 = False  #128 (line in Coconut source)

            if _coconut_match_check_8:  #128 (line in Coconut source)

                    if TYPE_CHECKING:  #128 (line in Coconut source)
                        assert (defines)(p, "__left__")  #128 (line in Coconut source)
                    return _coconut_tail_call_of(dimap)(_mirror, _mirror, method(p, "__left__")())  #128 (line in Coconut source)

        if not _coconut_match_check_8:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #129 (line in Coconut source)
            if TYPE_CHECKING:  #129 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #129 (line in Coconut source)
                p = _coconut_sentinel  #129 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #129 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_29  #129 (line in Coconut source)
                if not _coconut_match_kwargs:  #129 (line in Coconut source)
                    _coconut_match_check_8 = True  #129 (line in Coconut source)
            if _coconut_match_check_8:  #129 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #129 (line in Coconut source)
                    p = _coconut_match_set_name_p  #129 (line in Coconut source)
            if _coconut_match_check_8 and not (callable(p)):  #129 (line in Coconut source)
                _coconut_match_check_8 = False  #129 (line in Coconut source)

            if _coconut_match_check_8:  #129 (line in Coconut source)

                    if TYPE_CHECKING:  #129 (line in Coconut source)
                        assert callable(p)  #129 (line in Coconut source)
                    return lambda e: either(Left, lambda x: Right(p(x)), e)  #129 (line in Coconut source)

        if not _coconut_match_check_8:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #130 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #130 (line in Coconut source)
                p = _coconut_sentinel  #130 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #130 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_30  #130 (line in Coconut source)
                if not _coconut_match_kwargs:  #130 (line in Coconut source)
                    _coconut_match_check_8 = True  #130 (line in Coconut source)
            if _coconut_match_check_8:  #130 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #130 (line in Coconut source)
                    p = _coconut_match_set_name_p  #130 (line in Coconut source)

            if _coconut_match_check_8:  #130 (line in Coconut source)

                    raise TypeError("right': {_coconut_format_0} is not a Choice".format(_coconut_format_0=(type(p).__name__)))  #131 (line in Coconut source)



        if _coconut_match_check_8 is False:  #122 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def right_:', _coconut_match_args)  #122 (line in Coconut source)




if TYPE_CHECKING:  #134 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    def closed(p: T.Any) -> T.Any:  #134 (line in Coconut source)
        """
    closed :: Closed p => p a b -> p (x -> a) (x -> b)
    -- for a function, composition after: g => g ..> p
    """  #134 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #134 (line in Coconut source)
else:  #134 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    @_coconut_mark_as_match  #138 (line in Coconut source)
    def closed(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #134 (line in Coconut source)
        """
    closed :: Closed p => p a b -> p (x -> a) (x -> b)
    -- for a function, composition after: g => g ..> p
    """  #134 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #134 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #134 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #134 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #134 (line in Coconut source)
        if TYPE_CHECKING:  #134 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #134 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #134 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #134 (line in Coconut source)
        if not _coconut_match_check_9:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #140 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #140 (line in Coconut source)
            if TYPE_CHECKING:  #140 (line in Coconut source)
                p = _coconut_sentinel  #140 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #140 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_31  #140 (line in Coconut source)
                if not _coconut_match_kwargs:  #140 (line in Coconut source)
                    _coconut_match_check_9 = True  #140 (line in Coconut source)
            if _coconut_match_check_9:  #140 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #140 (line in Coconut source)
                    p = _coconut_match_set_name_p  #140 (line in Coconut source)
            if _coconut_match_check_9 and not ((defines)(p, "__closed__")):  #140 (line in Coconut source)
                _coconut_match_check_9 = False  #140 (line in Coconut source)

            if _coconut_match_check_9:  #140 (line in Coconut source)

                    if TYPE_CHECKING:  #140 (line in Coconut source)
                        assert (defines)(p, "__closed__")  #140 (line in Coconut source)
                    return _coconut_tail_call_of(method(p, "__closed__"))()  #140 (line in Coconut source)

        if not _coconut_match_check_9:  #141 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #141 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #141 (line in Coconut source)
            if TYPE_CHECKING:  #141 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #141 (line in Coconut source)
                p = _coconut_sentinel  #141 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #141 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #141 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_32  #141 (line in Coconut source)
                if not _coconut_match_kwargs:  #141 (line in Coconut source)
                    _coconut_match_check_9 = True  #141 (line in Coconut source)
            if _coconut_match_check_9:  #141 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #141 (line in Coconut source)
                    p = _coconut_match_set_name_p  #141 (line in Coconut source)
            if _coconut_match_check_9 and not (callable(p)):  #141 (line in Coconut source)
                _coconut_match_check_9 = False  #141 (line in Coconut source)

            if _coconut_match_check_9:  #141 (line in Coconut source)

                    if TYPE_CHECKING:  #141 (line in Coconut source)
                        assert callable(p)  #141 (line in Coconut source)
                    return lambda g: _coconut_base_compose(g, (p, 0, False))  #141 (line in Coconut source)

        if not _coconut_match_check_9:  #142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #142 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #142 (line in Coconut source)
            if TYPE_CHECKING:  #142 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #142 (line in Coconut source)
                p = _coconut_sentinel  #142 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #142 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_33  #142 (line in Coconut source)
                if not _coconut_match_kwargs:  #142 (line in Coconut source)
                    _coconut_match_check_9 = True  #142 (line in Coconut source)
            if _coconut_match_check_9:  #142 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #142 (line in Coconut source)
                    p = _coconut_match_set_name_p  #142 (line in Coconut source)

            if _coconut_match_check_9:  #142 (line in Coconut source)

                    raise TypeError("closed: {_coconut_format_0} is not Closed".format(_coconut_format_0=(type(p).__name__)))  #143 (line in Coconut source)



        if _coconut_match_check_9 is False:  #134 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def closed:', _coconut_match_args)  #134 (line in Coconut source)




@_coconut_tco  #146 (line in Coconut source)
def curry_(p: T.Any) -> T.Any:  #146 (line in Coconut source)
    """
    curry' :: Closed p => p (a, b) c -> p a (b -> c)
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(dimap)(lambda x: lambda y: (x, y), ident, closed(p))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(curry_)  #146 (line in Coconut source)


if TYPE_CHECKING:  #153 (line in Coconut source)
    @_coconut_tco  #153 (line in Coconut source)
    def map_(p: T.Any) -> T.Any:  #153 (line in Coconut source)
        """
    map' :: Mapping p => p a b -> p (f a) (f b)
    -- p applied inside any Functor: for a function, fmap$(p)
    """  #153 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #153 (line in Coconut source)
else:  #153 (line in Coconut source)
    @_coconut_tco  #153 (line in Coconut source)
    @_coconut_mark_as_match  #157 (line in Coconut source)
    def map_(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #153 (line in Coconut source)
        """
    map' :: Mapping p => p a b -> p (f a) (f b)
    -- p applied inside any Functor: for a function, fmap$(p)
    """  #153 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #153 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #153 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #153 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #153 (line in Coconut source)
        if TYPE_CHECKING:  #153 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #153 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #153 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #153 (line in Coconut source)
        if not _coconut_match_check_10:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #159 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #159 (line in Coconut source)
            if TYPE_CHECKING:  #159 (line in Coconut source)
                p = _coconut_sentinel  #159 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #159 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_34  #159 (line in Coconut source)
                if not _coconut_match_kwargs:  #159 (line in Coconut source)
                    _coconut_match_check_10 = True  #159 (line in Coconut source)
            if _coconut_match_check_10:  #159 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #159 (line in Coconut source)
                    p = _coconut_match_set_name_p  #159 (line in Coconut source)
            if _coconut_match_check_10 and not ((defines)(p, "__map__")):  #159 (line in Coconut source)
                _coconut_match_check_10 = False  #159 (line in Coconut source)

            if _coconut_match_check_10:  #159 (line in Coconut source)

                    if TYPE_CHECKING:  #159 (line in Coconut source)
                        assert (defines)(p, "__map__")  #159 (line in Coconut source)
                    return _coconut_tail_call_of(method(p, "__map__"))()  #159 (line in Coconut source)

        if not _coconut_match_check_10:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #160 (line in Coconut source)
                p = _coconut_sentinel  #160 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #160 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_35  #160 (line in Coconut source)
                if not _coconut_match_kwargs:  #160 (line in Coconut source)
                    _coconut_match_check_10 = True  #160 (line in Coconut source)
            if _coconut_match_check_10:  #160 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #160 (line in Coconut source)
                    p = _coconut_match_set_name_p  #160 (line in Coconut source)
            if _coconut_match_check_10 and not (callable(p)):  #160 (line in Coconut source)
                _coconut_match_check_10 = False  #160 (line in Coconut source)

            if _coconut_match_check_10:  #160 (line in Coconut source)

                    if TYPE_CHECKING:  #160 (line in Coconut source)
                        assert callable(p)  #160 (line in Coconut source)
                    return _coconut_partial(fmap, p)  #160 (line in Coconut source)

        if not _coconut_match_check_10:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #161 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #161 (line in Coconut source)
            if TYPE_CHECKING:  #161 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #161 (line in Coconut source)
                p = _coconut_sentinel  #161 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #161 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_36  #161 (line in Coconut source)
                if not _coconut_match_kwargs:  #161 (line in Coconut source)
                    _coconut_match_check_10 = True  #161 (line in Coconut source)
            if _coconut_match_check_10:  #161 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #161 (line in Coconut source)
                    p = _coconut_match_set_name_p  #161 (line in Coconut source)

            if _coconut_match_check_10:  #161 (line in Coconut source)

                    raise TypeError("map': {_coconut_format_0} is not a Mapping".format(_coconut_format_0=(type(p).__name__)))  #162 (line in Coconut source)



        if _coconut_match_check_10 is False:  #153 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def map_:', _coconut_match_args)  #153 (line in Coconut source)




if TYPE_CHECKING:  #165 (line in Coconut source)
    _Traversal: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], _coconut.typing.Callable[[T.Any], T.Any]]'  #165 (line in Coconut source)
else:  #165 (line in Coconut source)
    _Traversal = _coconut_type_alias('_Traversal', '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], _coconut.typing.Callable[[T.Any], T.Any]]', _coconut.globals())  #165 (line in Coconut source)



@_coconut_tco  #168 (line in Coconut source)
def wander(trav: _Traversal, p: T.Any) -> T.Any:  #168 (line in Coconut source)
    """
    wander :: Traversing p => (forall f. Applicative f => (a -> f b) -> s -> f t) -> p a b -> p s t
    -- p applied at every target of a van Laarhoven traversal, such as
    --  Control.Lens's traversed, both, or _1 (for functions, Star, and Forget)
    """  #173 (line in Coconut source)
    if (defines)(p, "__wander__"):  #174 (line in Coconut source)
        return _coconut_tail_call_of(method(p, "__wander__"))(trav)  #174 (line in Coconut source)
    return (lambda s: ((asTypeOf)(trav(_coconut_base_compose(p, (Identity, 0, False)))(s), Identity(None))).runIdentity)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wander)  #168 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def traverseP(p: T.Any) -> T.Any:  #179 (line in Coconut source)
    """
    traverse' :: (Traversing p, Traversable f) => p a b -> p (f a) (f b)
    -- p applied at every element of a Traversable
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(wander)(lambda k: _coconut_partial(traverse, k), p)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseP)  #179 (line in Coconut source)


class Star(_coconut.typing.NamedTuple("Star", [("runStar", '_coconut.typing.Callable[[T.Any], T.Any]')]), Wrapper):  #187 (line in Coconut source)
    """
    newtype Star f d c = Star {runStar :: d -> f c}
    -- a Kleisli arrow as a profunctor: its outputs are in a Functor
    """  #191 (line in Coconut source)

    __slots__ = ()  #187 (line in Coconut source)
    _coconut_is_data = True  #187 (line in Coconut source)
    __match_args__ = ('runStar',)  #187 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #187 (line in Coconut source)
    def __eq__(self, other):  #187 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #187 (line in Coconut source)
    def __hash__(self):  #187 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #187 (line in Coconut source)
    if not TYPE_CHECKING:  #187 (line in Coconut source)
        runStar: _coconut.typing.Callable[[T.Any], T.Any]  #187 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #187 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #187 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #187 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #187 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #187 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runStar,) = _coconut.data_field_getters(1)  #187 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #187 (line in Coconut source)

    @_coconut_tco  #193 (line in Coconut source)
    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> Star:  #193 (line in Coconut source)
        return _coconut_tail_call_of(Star)(_coconut_base_compose(f, (self.runStar, 0, False), (_coconut_partial(fmap, g), 0, False)))  #193 (line in Coconut source)


    @_coconut_tco  #195 (line in Coconut source)
    def __fmap__(self, g: _coconut.typing.Callable[[T.Any], T.Any]) -> Star:  #195 (line in Coconut source)
        return _coconut_tail_call_of(Star)(_coconut_base_compose(self.runStar, (_coconut_partial(fmap, g), 0, False)))  #195 (line in Coconut source)


    @_coconut_tco  #197 (line in Coconut source)
    def __first__(self) -> Star:  #197 (line in Coconut source)
        if TYPE_CHECKING:  #197 (line in Coconut source)
            _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(fmap(lambda b: (b, y), self.runStar(x))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #197 (line in Coconut source)
        else:  #197 (line in Coconut source)
            @_coconut_tco  #197 (line in Coconut source)
            @_coconut_mark_as_match  #197 (line in Coconut source)
            def _coconut_lambda_4(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #197 (line in Coconut source)
                _coconut_match_check_11 = False  #197 (line in Coconut source)
                _coconut_match_temp_37 = False  #197 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #197 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #197 (line in Coconut source)
                if TYPE_CHECKING:  #197 (line in Coconut source)
                    x = _coconut_sentinel  #197 (line in Coconut source)
                    y = _coconut_sentinel  #197 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #197 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #197 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #197 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #197 (line in Coconut source)
                if _coconut_match_args_len == 1:  #197 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #197 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_38, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_38) == 2):  #197 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)  #197 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_38[0]  #197 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_38[1]  #197 (line in Coconut source)
                        if not _coconut_match_kwargs:  #197 (line in Coconut source)
                            _coconut_match_check_11 = True  #197 (line in Coconut source)
                if _coconut_match_check_11:  #197 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #197 (line in Coconut source)
                        x = _coconut_match_set_name_x  #197 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #197 (line in Coconut source)
                        y = _coconut_match_set_name_y  #197 (line in Coconut source)
                if _coconut_match_check_11 and (_coconut_match_temp_37):  #197 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def __first__(self) -> Star = Star(def ((x, y)) => fmap(b => (b, y), self.runStar(x)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #197 (line in Coconut source)
                if _coconut_match_check_11 is False:  #197 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def __first__(self) -> Star = Star(def ((x, y)) => fmap(b => (b, y), self.runStar(x)))', _coconut_match_args)  #197 (line in Coconut source)
                return _coconut_tail_call_of(fmap)(lambda b: (b, y), self.runStar(x))  #197 (line in Coconut source)

        return _coconut_tail_call_of(Star)(((lambda _coconut_lambda_arg_0: ([(fmap(lambda b: (b, y), self.runStar(x))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4))  #197 (line in Coconut source)


    @_coconut_tco  #199 (line in Coconut source)
    def __second__(self) -> Star:  #199 (line in Coconut source)
        if TYPE_CHECKING:  #199 (line in Coconut source)
            _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([(fmap(lambda b: (x, b), self.runStar(y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #199 (line in Coconut source)
        else:  #199 (line in Coconut source)
            @_coconut_tco  #199 (line in Coconut source)
            @_coconut_mark_as_match  #199 (line in Coconut source)
            def _coconut_lambda_5(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #199 (line in Coconut source)
                _coconut_match_check_12 = False  #199 (line in Coconut source)
                _coconut_match_temp_39 = False  #199 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #199 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #199 (line in Coconut source)
                if TYPE_CHECKING:  #199 (line in Coconut source)
                    x = _coconut_sentinel  #199 (line in Coconut source)
                    y = _coconut_sentinel  #199 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #199 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #199 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #199 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #199 (line in Coconut source)
                if _coconut_match_args_len == 1:  #199 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[0]  #199 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_40, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_40) == 2):  #199 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)  #199 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_40[0]  #199 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_40[1]  #199 (line in Coconut source)
                        if not _coconut_match_kwargs:  #199 (line in Coconut source)
                            _coconut_match_check_12 = True  #199 (line in Coconut source)
                if _coconut_match_check_12:  #199 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #199 (line in Coconut source)
                        x = _coconut_match_set_name_x  #199 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #199 (line in Coconut source)
                        y = _coconut_match_set_name_y  #199 (line in Coconut source)
                if _coconut_match_check_12 and (_coconut_match_temp_39):  #199 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def __second__(self) -> Star = Star(def ((x, y)) => fmap(b => (x, b), self.runStar(y)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #199 (line in Coconut source)
                if _coconut_match_check_12 is False:  #199 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def __second__(self) -> Star = Star(def ((x, y)) => fmap(b => (x, b), self.runStar(y)))', _coconut_match_args)  #199 (line in Coconut source)
                return _coconut_tail_call_of(fmap)(lambda b: (x, b), self.runStar(y))  #199 (line in Coconut source)

        return _coconut_tail_call_of(Star)(((lambda _coconut_lambda_arg_0: ([(fmap(lambda b: (x, b), self.runStar(y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5))  #199 (line in Coconut source)


    @_coconut_tco  #201 (line in Coconut source)
    def __left__(self) -> Star:  #201 (line in Coconut source)
        return _coconut_tail_call_of(Star)(lambda e: either(_coconut_base_compose(self.runStar, (_coconut_partial(fmap, Left), 0, False)), _coconut_base_compose(Right, (pure, 0, False)), e))  #201 (line in Coconut source)


    @_coconut_tco  #203 (line in Coconut source)
    def __right__(self) -> Star:  #203 (line in Coconut source)
        return _coconut_tail_call_of(Star)(lambda e: either(_coconut_base_compose(Left, (pure, 0, False)), _coconut_base_compose(self.runStar, (_coconut_partial(fmap, Right), 0, False)), e))  #203 (line in Coconut source)


    @_coconut_tco  #205 (line in Coconut source)
    def __wander__(self, trav: _Traversal) -> Star:  #205 (line in Coconut source)
        return _coconut_tail_call_of(Star)(trav(self.runStar))  #205 (line in Coconut source)


    @_coconut_tco  #207 (line in Coconut source)
    def __call__(self, x: T.Any) -> T.Any:  #207 (line in Coconut source)
        return _coconut_tail_call_of(self.runStar)(x)  #207 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runStar',))  #207 (line in Coconut source)

class Costar(_coconut.typing.NamedTuple("Costar", [("runCostar", '_coconut.typing.Callable[[T.Any], T.Any]')]), Wrapper):  #210 (line in Coconut source)
    """
    newtype Costar f d c = Costar {runCostar :: f d -> c}
    -- a co-Kleisli arrow as a profunctor: its inputs are in a Functor
    """  #214 (line in Coconut source)

    __slots__ = ()  #210 (line in Coconut source)
    _coconut_is_data = True  #210 (line in Coconut source)
    __match_args__ = ('runCostar',)  #210 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #210 (line in Coconut source)
    def __eq__(self, other):  #210 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #210 (line in Coconut source)
    def __hash__(self):  #210 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #210 (line in Coconut source)
    if not TYPE_CHECKING:  #210 (line in Coconut source)
        runCostar: _coconut.typing.Callable[[T.Any], T.Any]  #210 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #210 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #210 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #210 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #210 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #210 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runCostar,) = _coconut.data_field_getters(1)  #210 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #210 (line in Coconut source)

    @_coconut_tco  #216 (line in Coconut source)
    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> Costar:  #216 (line in Coconut source)
        return _coconut_tail_call_of(Costar)(_coconut_base_compose(_coconut_partial(fmap, f), (self.runCostar, 0, False), (g, 0, False)))  #216 (line in Coconut source)


    @_coconut_tco  #218 (line in Coconut source)
    def __fmap__(self, g: _coconut.typing.Callable[[T.Any], T.Any]) -> Costar:  #218 (line in Coconut source)
        return _coconut_tail_call_of(Costar)(_coconut_base_compose(self.runCostar, (g, 0, False)))  #218 (line in Coconut source)


    @_coconut_tco  #220 (line in Coconut source)
    def __closed__(self) -> Costar:  #220 (line in Coconut source)
        return _coconut_tail_call_of(Costar)(lambda fs: lambda x: self.runCostar(fmap(lambda f: f(x), fs)))  #220 (line in Coconut source)


    @_coconut_tco  #222 (line in Coconut source)
    def __call__(self, x: T.Any) -> T.Any:  #222 (line in Coconut source)
        return _coconut_tail_call_of(self.runCostar)(x)  #222 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runCostar',))  #222 (line in Coconut source)

class Forget(_coconut.typing.NamedTuple("Forget", [("runForget", '_coconut.typing.Callable[[T.Any], T.Any]')]), Wrapper):  #225 (line in Coconut source)
    """
    newtype Forget r a b = Forget {runForget :: a -> r}
    -- a getter as a profunctor: it never produces a b, so mapping the
    --  output does nothing (and left' needs r to be a Monoid)
    """  #230 (line in Coconut source)

    __slots__ = ()  #225 (line in Coconut source)
    _coconut_is_data = True  #225 (line in Coconut source)
    __match_args__ = ('runForget',)  #225 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #225 (line in Coconut source)
    def __eq__(self, other):  #225 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #225 (line in Coconut source)
    def __hash__(self):  #225 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #225 (line in Coconut source)
    if not TYPE_CHECKING:  #225 (line in Coconut source)
        runForget: _coconut.typing.Callable[[T.Any], T.Any]  #225 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #225 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #225 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #225 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #225 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #225 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runForget,) = _coconut.data_field_getters(1)  #225 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #225 (line in Coconut source)

    @_coconut_tco  #232 (line in Coconut source)
    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> Forget:  #232 (line in Coconut source)
        return _coconut_tail_call_of(Forget)(_coconut_base_compose(f, (self.runForget, 0, False)))  #232 (line in Coconut source)


    def __fmap__(self, g: _coconut.typing.Callable[[T.Any], T.Any]) -> Forget:  #234 (line in Coconut source)
        return self  #234 (line in Coconut source)


    @_coconut_tco  #236 (line in Coconut source)
    def __first__(self) -> Forget:  #236 (line in Coconut source)
        return _coconut_tail_call_of(Forget)(_coconut_base_compose(_coconut.operator.itemgetter((0)), (self.runForget, 0, False)))  #236 (line in Coconut source)


    @_coconut_tco  #238 (line in Coconut source)
    def __second__(self) -> Forget:  #238 (line in Coconut source)
        return _coconut_tail_call_of(Forget)(_coconut_base_compose(_coconut.operator.itemgetter((1)), (self.runForget, 0, False)))  #238 (line in Coconut source)


    @_coconut_tco  #240 (line in Coconut source)
    def __left__(self) -> Forget:  #240 (line in Coconut source)
        return _coconut_tail_call_of(Forget)(lambda e: either(self.runForget, lambda _: mempty, e))  #240 (line in Coconut source)


    @_coconut_tco  #242 (line in Coconut source)
    def __right__(self) -> Forget:  #242 (line in Coconut source)
        return _coconut_tail_call_of(Forget)(lambda e: either(lambda _: mempty, self.runForget, e))  #242 (line in Coconut source)


    @_coconut_tco  #244 (line in Coconut source)
    def __wander__(self, trav: _Traversal) -> Forget:  #244 (line in Coconut source)
        return _coconut_tail_call_of(Forget)(lambda s: ((asTypeOf)(trav(_coconut_base_compose(self.runForget, (Const, 0, False)))(s), Const(mempty))).getConst)  #245 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runForget',))  #245 (line in Coconut source)

__all__ = ["Profunctor", "dimap", "lmap", "rmap", "first_", "second_", "uncurry_", "strong", "left_", "right_", "closed", "curry_", "map_", "wander", "traverseP", "Star", "Costar", "Forget"]  #248 (line in Coconut source)
