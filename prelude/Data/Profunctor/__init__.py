#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf93c9614

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Data/Profunctor/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Profunctor: functors that are contravariant in their first argument
and covariant in their second, like functions (the profunctors package).

    dimap(f, g, h) == f ..> h ..> g          # for functions
    lmap(len, rmap(str, h))                  # map the input, then the output
    first_(h)((x, y)) == (h(x), y)           # Strong
    left_(h)(Left(x)) == Left(h(x))          # Choice

Instances: functions, Star (Kleisli arrows a -> f b), Costar (f a -> b),
Forget (a -> r, ignoring the output), every Arrow (so there's no need for
Haskell's WrappedArrow), and any type with the methods __dimap__(self, f, g)
(Profunctor), __first__/__second__ (Strong), __left__/__right__ (Choice),
__closed__ (Closed), __wander__(self, trav) (Traversing), __map__ or
__roam__(self, func) (Mapping), __unfirst__/__unsecond__ (Costrong), and
__unleft__/__unright__ (Cochoice).

Haskell's first', second', left', right', map', uncurry', and curry' are
first_, second_, left_, right_, map_, uncurry_, and curry_; traverse' is
traverseP (traverse_ is Data.Foldable's). There's no Data.Profunctor.Unsafe,
since comments start with the # of its operators, (#.) and (.#).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #24 (line in Coconut source)
    import typing as T  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    try:  #24 (line in Coconut source)
        T = _coconut.typing  #24 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #24 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #24 (line in Coconut source)

from prelude.base.instances import defines  #26 (line in Coconut source)
from prelude.base.instances import method  #26 (line in Coconut source)
from prelude.base.classes import Monadic  #27 (line in Coconut source)
from prelude.base.classes import alt  #27 (line in Coconut source)
from prelude.base.classes import ap  #27 (line in Coconut source)
from prelude.base.classes import asTypeOf  #27 (line in Coconut source)
from prelude.base.classes import bind  #27 (line in Coconut source)
from prelude.base.classes import empty  #27 (line in Coconut source)
from prelude.base.classes import fmap  #27 (line in Coconut source)
from prelude.base.classes import mappend  #27 (line in Coconut source)
from prelude.base.classes import mempty  #27 (line in Coconut source)
from prelude.base.classes import pure  #27 (line in Coconut source)
from prelude.base.types import Either  #28 (line in Coconut source)
from prelude.base.types import Left  #28 (line in Coconut source)
from prelude.base.types import Right  #28 (line in Coconut source)
from prelude.base.types import either  #28 (line in Coconut source)
from prelude.base.foldable import sequenceA  #29 (line in Coconut source)
from prelude.base.foldable import traverse  #29 (line in Coconut source)
from prelude.base.newtype import Wrapper  #30 (line in Coconut source)
from prelude.Control.Arrow import loop  #31 (line in Coconut source)
from prelude.Control.Category import andThen  #32 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #33 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #34 (line in Coconut source)


class Profunctor(T.Protocol):  #37 (line in Coconut source)
    """
    class Profunctor p where
        dimap :: (a -> b) -> (c -> d) -> p b c -> p a d
    """  #41 (line in Coconut source)
    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any], /) -> T.Any:  #42 (line in Coconut source)
        ...  #42 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #42 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #42 (line in Coconut source)

if TYPE_CHECKING:  #45 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    def dimap(f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> T.Any:  #45 (line in Coconut source)
        """
    dimap :: Profunctor p => (a -> b) -> (c -> d) -> p b c -> p a d
    -- maps the input with f and the output with g: for a function, f ..> p ..> g
    """  #45 (line in Coconut source)

        _coconut_case_p_0 = p  #51 (line in Coconut source)
        if (defines)(_coconut_case_p_0, "__dimap__"):  #51 (line in Coconut source)
            return method(_coconut_case_p_0, "__dimap__")(f, g)  #51 (line in Coconut source)
        _coconut_case_p_1 = _coconut_sentinel  #52 (line in Coconut source)
        if (defines)(_coconut_case_p_1, "__andThen__"):  #52 (line in Coconut source)
            return (andThen)((andThen)(f, _coconut_case_p_1), g)  #52 (line in Coconut source)
        _coconut_case_p_2 = _coconut_sentinel  #53 (line in Coconut source)
        if callable(_coconut_case_p_2):  #53 (line in Coconut source)
            return _coconut_base_compose(f, (_coconut_case_p_2, 0, False), (g, 0, False))  #53 (line in Coconut source)
        _coconut_case_p_3 = _coconut_sentinel  #54 (line in Coconut source)
        raise TypeError(f"dimap: {type(_coconut_case_p_3).__name__} is not a Profunctor")  #55 (line in Coconut source)


else:  #45 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    @_coconut_match_params('0 f, g, p', {"f": '_coconut.typing.Callable[[T.Any], T.Any]', "g": '_coconut.typing.Callable[[T.Any], T.Any]', "p": 'T.Any', "return": 'T.Any'})  #49 (line in Coconut source)
    def dimap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #45 (line in Coconut source)
        """
    dimap :: Profunctor p => (a -> b) -> (c -> d) -> p b c -> p a d
    -- maps the input with f and the output with g: for a function, f ..> p ..> g
    """  #45 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #45 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #45 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #45 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #45 (line in Coconut source)
        if not _coconut_match_check_0:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #51 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #51 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #51 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #51 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_0  #51 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_1  #51 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_2  #51 (line in Coconut source)
                if not _coconut_match_kwargs:  #51 (line in Coconut source)
                    _coconut_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
                f = _coconut_match_set_name_f  #51 (line in Coconut source)
                g = _coconut_match_set_name_g  #51 (line in Coconut source)
                p = _coconut_match_set_name_p  #51 (line in Coconut source)
                if (defines)(p, "__dimap__"):  #51 (line in Coconut source)

                    return _coconut_tail_call_of(method(p, "__dimap__"))(f, g)  #51 (line in Coconut source)
                else:  #51 (line in Coconut source)
                    _coconut_match_check_0 = False  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #52 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #52 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #52 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #52 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #52 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_3  #52 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_4  #52 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_5  #52 (line in Coconut source)
                if not _coconut_match_kwargs:  #52 (line in Coconut source)
                    _coconut_match_check_0 = True  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                f = _coconut_match_set_name_f  #52 (line in Coconut source)
                g = _coconut_match_set_name_g  #52 (line in Coconut source)
                p = _coconut_match_set_name_p  #52 (line in Coconut source)
                if (defines)(p, "__andThen__"):  #52 (line in Coconut source)

                    return _coconut_tail_call_of((andThen))((andThen)(f, p), g)  #52 (line in Coconut source)
                else:  #52 (line in Coconut source)
                    _coconut_match_check_0 = False  #52 (line in Coconut source)

        if not _coconut_match_check_0:  #53 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #53 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #53 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #53 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #53 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_6  #53 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_7  #53 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_8  #53 (line in Coconut source)
                if not _coconut_match_kwargs:  #53 (line in Coconut source)
                    _coconut_match_check_0 = True  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                f = _coconut_match_set_name_f  #53 (line in Coconut source)
                g = _coconut_match_set_name_g  #53 (line in Coconut source)
                p = _coconut_match_set_name_p  #53 (line in Coconut source)
                if callable(p):  #53 (line in Coconut source)

                    return _coconut_base_compose(f, (p, 0, False), (g, 0, False))  #53 (line in Coconut source)
                else:  #53 (line in Coconut source)
                    _coconut_match_check_0 = False  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #54 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #54 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #54 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_9  #54 (line in Coconut source)
                if not _coconut_match_kwargs:  #54 (line in Coconut source)
                    _coconut_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)
                p = _coconut_match_set_name_p  #54 (line in Coconut source)

                raise TypeError(f"dimap: {type(p).__name__} is not a Profunctor")  #55 (line in Coconut source)



        if _coconut_match_check_0 is False:  #45 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def dimap:', _coconut_match_args, _coconut_match_kwargs)  #45 (line in Coconut source)




@_coconut_tco  #58 (line in Coconut source)
def lmap(f: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> T.Any:  #58 (line in Coconut source)
    """
    lmap :: Profunctor p => (a -> b) -> p b c -> p a c
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(dimap)(f, ident, p)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lmap)  #58 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def rmap(g: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> T.Any:  #65 (line in Coconut source)
    """
    rmap :: Profunctor p => (b -> c) -> p a b -> p a c
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(dimap)(ident, g, p)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rmap)  #65 (line in Coconut source)


def _swap(pair: (_coconut.typing.Tuple[T.Any, T.Any])) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #72 (line in Coconut source)
    return (pair[1], pair[0])  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_swap)  #72 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def _mirror(e: Either) -> Either:  #75 (line in Coconut source)
    return _coconut_tail_call_of(either)(Right, Left, e)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mirror)  #75 (line in Coconut source)


if TYPE_CHECKING:  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    def first_(p: T.Any) -> T.Any:  #78 (line in Coconut source)
        """
    first' :: Strong p => p a b -> p (a, c) (b, c)
    """  #78 (line in Coconut source)

        _coconut_case_p_4 = p  #83 (line in Coconut source)
        if (defines)(_coconut_case_p_4, "__first__"):  #83 (line in Coconut source)
            return method(_coconut_case_p_4, "__first__")()  #83 (line in Coconut source)
        _coconut_case_p_5 = _coconut_sentinel  #84 (line in Coconut source)
        if (defines)(_coconut_case_p_5, "__second__"):  #84 (line in Coconut source)
            return dimap(_swap, _swap, method(_coconut_case_p_5, "__second__")())  #84 (line in Coconut source)
        _coconut_case_p_6 = _coconut_sentinel  #85 (line in Coconut source)
        if callable(_coconut_case_p_6):  #85 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #86 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)
                _coconut_match_check_1 = False  #86 (line in Coconut source)
                if TYPE_CHECKING:  #86 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #86 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #86 (line in Coconut source)
                    x = _coconut_sentinel  #86 (line in Coconut source)
                    y = _coconut_sentinel  #86 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #86 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
                if _coconut_match_args_len == 1:  #86 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #86 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2):  #86 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10[0]  #86 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_10[1]  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_1 = True  #86 (line in Coconut source)
                if _coconut_match_check_1:  #86 (line in Coconut source)
                    x = _coconut_match_set_name_x  #86 (line in Coconut source)
                    y = _coconut_match_set_name_y  #86 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #86 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(p if callable(p)) = def ((x, y)) => (p(x), y)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #86 (line in Coconut source)
                if _coconut_match_check_1 is False:  #86 (line in Coconut source)
                    raise _coconut_FunctionMatchError('case(p if callable(p)) = def ((x, y)) => (p(x), y)', _coconut_match_args, _coconut_match_kwargs)  #86 (line in Coconut source)
                return (_coconut_case_p_6(x), y)  #86 (line in Coconut source)

            return _coconut_lambda_0  #85 (line in Coconut source)
        _coconut_case_p_7 = _coconut_sentinel  #86 (line in Coconut source)
        raise TypeError(f"first': {type(_coconut_case_p_7).__name__} is not Strong")  #87 (line in Coconut source)


else:  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'T.Any', "return": 'T.Any'})  #81 (line in Coconut source)
    def first_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)
        """
    first' :: Strong p => p a b -> p (a, c) (b, c)
    """  #78 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #78 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #78 (line in Coconut source)
        if not _coconut_match_check_2:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #83 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #83 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_11  #83 (line in Coconut source)
                if not _coconut_match_kwargs:  #83 (line in Coconut source)
                    _coconut_match_check_2 = True  #83 (line in Coconut source)
            if _coconut_match_check_2:  #83 (line in Coconut source)
                p = _coconut_match_set_name_p  #83 (line in Coconut source)
                if (defines)(p, "__first__"):  #83 (line in Coconut source)

                    return _coconut_tail_call_of(method(p, "__first__"))()  #83 (line in Coconut source)
                else:  #83 (line in Coconut source)
                    _coconut_match_check_2 = False  #83 (line in Coconut source)

        if not _coconut_match_check_2:  #84 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #84 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #84 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_12  #84 (line in Coconut source)
                if not _coconut_match_kwargs:  #84 (line in Coconut source)
                    _coconut_match_check_2 = True  #84 (line in Coconut source)
            if _coconut_match_check_2:  #84 (line in Coconut source)
                p = _coconut_match_set_name_p  #84 (line in Coconut source)
                if (defines)(p, "__second__"):  #84 (line in Coconut source)

                    return _coconut_tail_call_of(dimap)(_swap, _swap, method(p, "__second__")())  #84 (line in Coconut source)
                else:  #84 (line in Coconut source)
                    _coconut_match_check_2 = False  #84 (line in Coconut source)

        if not _coconut_match_check_2:  #85 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #85 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #85 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #85 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_13  #85 (line in Coconut source)
                if not _coconut_match_kwargs:  #85 (line in Coconut source)
                    _coconut_match_check_2 = True  #85 (line in Coconut source)
            if _coconut_match_check_2:  #85 (line in Coconut source)
                p = _coconut_match_set_name_p  #85 (line in Coconut source)
                if callable(p):  #85 (line in Coconut source)

                    @_coconut_match_params('1 _coconut_match_arg_0')  #86 (line in Coconut source)
                    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)
                        _coconut_match_check_1 = False  #86 (line in Coconut source)
                        if TYPE_CHECKING:  #86 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #86 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_sentinel  #86 (line in Coconut source)
                            x = _coconut_sentinel  #86 (line in Coconut source)
                            y = _coconut_sentinel  #86 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #86 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #86 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_args[0]  #86 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2):  #86 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_10[0]  #86 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_10[1]  #86 (line in Coconut source)
                                if not _coconut_match_kwargs:  #86 (line in Coconut source)
                                    _coconut_match_check_1 = True  #86 (line in Coconut source)
                        if _coconut_match_check_1:  #86 (line in Coconut source)
                            x = _coconut_match_set_name_x  #86 (line in Coconut source)
                            y = _coconut_match_set_name_y  #86 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #86 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(p if callable(p)) = def ((x, y)) => (p(x), y)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #86 (line in Coconut source)
                        if _coconut_match_check_1 is False:  #86 (line in Coconut source)
                            raise _coconut_FunctionMatchError('case(p if callable(p)) = def ((x, y)) => (p(x), y)', _coconut_match_args, _coconut_match_kwargs)  #86 (line in Coconut source)
                        return (p(x), y)  #86 (line in Coconut source)

                    return _coconut_lambda_0  #85 (line in Coconut source)
                else:  #85 (line in Coconut source)
                    _coconut_match_check_2 = False  #85 (line in Coconut source)

        if not _coconut_match_check_2:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #86 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #86 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_14  #86 (line in Coconut source)
                if not _coconut_match_kwargs:  #86 (line in Coconut source)
                    _coconut_match_check_2 = True  #86 (line in Coconut source)
            if _coconut_match_check_2:  #86 (line in Coconut source)
                p = _coconut_match_set_name_p  #86 (line in Coconut source)

                raise TypeError(f"first': {type(p).__name__} is not Strong")  #87 (line in Coconut source)



        if _coconut_match_check_2 is False:  #78 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def first_:', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)




if TYPE_CHECKING:  #90 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    def second_(p: T.Any) -> T.Any:  #90 (line in Coconut source)
        """
    second' :: Strong p => p a b -> p (c, a) (c, b)
    """  #90 (line in Coconut source)

        _coconut_case_p_8 = p  #95 (line in Coconut source)
        if (defines)(_coconut_case_p_8, "__second__"):  #95 (line in Coconut source)
            return method(_coconut_case_p_8, "__second__")()  #95 (line in Coconut source)
        _coconut_case_p_9 = _coconut_sentinel  #96 (line in Coconut source)
        if (defines)(_coconut_case_p_9, "__first__"):  #96 (line in Coconut source)
            return dimap(_swap, _swap, method(_coconut_case_p_9, "__first__")())  #96 (line in Coconut source)
        _coconut_case_p_10 = _coconut_sentinel  #97 (line in Coconut source)
        if callable(_coconut_case_p_10):  #97 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #98 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)
                _coconut_match_check_3 = False  #98 (line in Coconut source)
                if TYPE_CHECKING:  #98 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #98 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #98 (line in Coconut source)
                    x = _coconut_sentinel  #98 (line in Coconut source)
                    y = _coconut_sentinel  #98 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
                if _coconut_match_args_len == 1:  #98 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #98 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_15) == 2):  #98 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15[0]  #98 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_15[1]  #98 (line in Coconut source)
                        if not _coconut_match_kwargs:  #98 (line in Coconut source)
                            _coconut_match_check_3 = True  #98 (line in Coconut source)
                if _coconut_match_check_3:  #98 (line in Coconut source)
                    x = _coconut_match_set_name_x  #98 (line in Coconut source)
                    y = _coconut_match_set_name_y  #98 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #98 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(p if callable(p)) = def ((x, y)) => (x, p(y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #98 (line in Coconut source)
                if _coconut_match_check_3 is False:  #98 (line in Coconut source)
                    raise _coconut_FunctionMatchError('case(p if callable(p)) = def ((x, y)) => (x, p(y))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
                return (x, _coconut_case_p_10(y))  #98 (line in Coconut source)

            return _coconut_lambda_1  #97 (line in Coconut source)
        _coconut_case_p_11 = _coconut_sentinel  #98 (line in Coconut source)
        raise TypeError(f"second': {type(_coconut_case_p_11).__name__} is not Strong")  #99 (line in Coconut source)


else:  #90 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'T.Any', "return": 'T.Any'})  #93 (line in Coconut source)
    def second_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #90 (line in Coconut source)
        """
    second' :: Strong p => p a b -> p (c, a) (c, b)
    """  #90 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #90 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #90 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #90 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #90 (line in Coconut source)
        if not _coconut_match_check_4:  #95 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #95 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_16  #95 (line in Coconut source)
                if not _coconut_match_kwargs:  #95 (line in Coconut source)
                    _coconut_match_check_4 = True  #95 (line in Coconut source)
            if _coconut_match_check_4:  #95 (line in Coconut source)
                p = _coconut_match_set_name_p  #95 (line in Coconut source)
                if (defines)(p, "__second__"):  #95 (line in Coconut source)

                    return _coconut_tail_call_of(method(p, "__second__"))()  #95 (line in Coconut source)
                else:  #95 (line in Coconut source)
                    _coconut_match_check_4 = False  #95 (line in Coconut source)

        if not _coconut_match_check_4:  #96 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #96 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #96 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_17  #96 (line in Coconut source)
                if not _coconut_match_kwargs:  #96 (line in Coconut source)
                    _coconut_match_check_4 = True  #96 (line in Coconut source)
            if _coconut_match_check_4:  #96 (line in Coconut source)
                p = _coconut_match_set_name_p  #96 (line in Coconut source)
                if (defines)(p, "__first__"):  #96 (line in Coconut source)

                    return _coconut_tail_call_of(dimap)(_swap, _swap, method(p, "__first__")())  #96 (line in Coconut source)
                else:  #96 (line in Coconut source)
                    _coconut_match_check_4 = False  #96 (line in Coconut source)

        if not _coconut_match_check_4:  #97 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #97 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #97 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_18  #97 (line in Coconut source)
                if not _coconut_match_kwargs:  #97 (line in Coconut source)
                    _coconut_match_check_4 = True  #97 (line in Coconut source)
            if _coconut_match_check_4:  #97 (line in Coconut source)
                p = _coconut_match_set_name_p  #97 (line in Coconut source)
                if callable(p):  #97 (line in Coconut source)

                    @_coconut_match_params('1 _coconut_match_arg_0')  #98 (line in Coconut source)
                    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)
                        _coconut_match_check_3 = False  #98 (line in Coconut source)
                        if TYPE_CHECKING:  #98 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #98 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_sentinel  #98 (line in Coconut source)
                            x = _coconut_sentinel  #98 (line in Coconut source)
                            y = _coconut_sentinel  #98 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #98 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_args[0]  #98 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_15) == 2):  #98 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_15[0]  #98 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_15[1]  #98 (line in Coconut source)
                                if not _coconut_match_kwargs:  #98 (line in Coconut source)
                                    _coconut_match_check_3 = True  #98 (line in Coconut source)
                        if _coconut_match_check_3:  #98 (line in Coconut source)
                            x = _coconut_match_set_name_x  #98 (line in Coconut source)
                            y = _coconut_match_set_name_y  #98 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #98 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(p if callable(p)) = def ((x, y)) => (x, p(y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #98 (line in Coconut source)
                        if _coconut_match_check_3 is False:  #98 (line in Coconut source)
                            raise _coconut_FunctionMatchError('case(p if callable(p)) = def ((x, y)) => (x, p(y))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
                        return (x, p(y))  #98 (line in Coconut source)

                    return _coconut_lambda_1  #97 (line in Coconut source)
                else:  #97 (line in Coconut source)
                    _coconut_match_check_4 = False  #97 (line in Coconut source)

        if not _coconut_match_check_4:  #98 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #98 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #98 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_19  #98 (line in Coconut source)
                if not _coconut_match_kwargs:  #98 (line in Coconut source)
                    _coconut_match_check_4 = True  #98 (line in Coconut source)
            if _coconut_match_check_4:  #98 (line in Coconut source)
                p = _coconut_match_set_name_p  #98 (line in Coconut source)

                raise TypeError(f"second': {type(p).__name__} is not Strong")  #99 (line in Coconut source)



        if _coconut_match_check_4 is False:  #90 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def second_:', _coconut_match_args, _coconut_match_kwargs)  #90 (line in Coconut source)




@_coconut_tco  #102 (line in Coconut source)
def uncurry_(p: T.Any) -> T.Any:  #102 (line in Coconut source)
    """
    uncurry' :: Strong p => p a (b -> c) -> p (a, b) c
    """  #105 (line in Coconut source)
    if TYPE_CHECKING:  #106 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #106 (line in Coconut source)
    else:  #106 (line in Coconut source)
        @_coconut_tco  #106 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #106 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #106 (line in Coconut source)
            _coconut_match_check_5 = False  #106 (line in Coconut source)
            if TYPE_CHECKING:  #106 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #106 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #106 (line in Coconut source)
                f = _coconut_sentinel  #106 (line in Coconut source)
                x = _coconut_sentinel  #106 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #106 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #106 (line in Coconut source)
            if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #106 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 2):  #106 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_20[0]  #106 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20[1]  #106 (line in Coconut source)
                    if not _coconut_match_kwargs:  #106 (line in Coconut source)
                        _coconut_match_check_5 = True  #106 (line in Coconut source)
            if _coconut_match_check_5:  #106 (line in Coconut source)
                f = _coconut_match_set_name_f  #106 (line in Coconut source)
                x = _coconut_match_set_name_x  #106 (line in Coconut source)
            if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #106 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'rmap((def ((f, x)) => f(x)), first_(p))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #106 (line in Coconut source)
            if _coconut_match_check_5 is False:  #106 (line in Coconut source)
                raise _coconut_FunctionMatchError('rmap((def ((f, x)) => f(x)), first_(p))', _coconut_match_args, _coconut_match_kwargs)  #106 (line in Coconut source)
            return _coconut_tail_call_of(f)(x)  #106 (line in Coconut source)

    return _coconut_tail_call_of(rmap)((((lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)), first_(p))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncurry_)  #102 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def strong(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], p: T.Any) -> T.Any:  #109 (line in Coconut source)
    """
    strong :: Strong p => (a -> b -> c) -> p a b -> p a c
    -- the output combined with the input: for a function, x => func(x, p(x))
    """  #113 (line in Coconut source)
    if TYPE_CHECKING:  #114 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(func(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #114 (line in Coconut source)
    else:  #114 (line in Coconut source)
        @_coconut_tco  #114 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #114 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #114 (line in Coconut source)
            _coconut_match_check_6 = False  #114 (line in Coconut source)
            if TYPE_CHECKING:  #114 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #114 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #114 (line in Coconut source)
                x = _coconut_sentinel  #114 (line in Coconut source)
                y = _coconut_sentinel  #114 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #114 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #114 (line in Coconut source)
            if _coconut_match_args_len == 1:  #114 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #114 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 2):  #114 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_21[0]  #114 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_21[1]  #114 (line in Coconut source)
                    if not _coconut_match_kwargs:  #114 (line in Coconut source)
                        _coconut_match_check_6 = True  #114 (line in Coconut source)
            if _coconut_match_check_6:  #114 (line in Coconut source)
                x = _coconut_match_set_name_x  #114 (line in Coconut source)
                y = _coconut_match_set_name_y  #114 (line in Coconut source)
            if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #114 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'dimap(x => (x, x), (def ((x, y)) => func(x, y)), second_(p))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #114 (line in Coconut source)
            if _coconut_match_check_6 is False:  #114 (line in Coconut source)
                raise _coconut_FunctionMatchError('dimap(x => (x, x), (def ((x, y)) => func(x, y)), second_(p))', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)
            return _coconut_tail_call_of(func)(x, y)  #114 (line in Coconut source)

    return _coconut_tail_call_of(dimap)(lambda x: (x, x), (((lambda _coconut_lambda_arg_0: ([(func(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)), second_(p))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strong)  #109 (line in Coconut source)


if TYPE_CHECKING:  #117 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    def left_(p: T.Any) -> T.Any:  #117 (line in Coconut source)
        """
    left' :: Choice p => p a b -> p (Either a c) (Either b c)
    """  #117 (line in Coconut source)

        _coconut_case_p_12 = p  #122 (line in Coconut source)
        if (defines)(_coconut_case_p_12, "__left__"):  #122 (line in Coconut source)
            return method(_coconut_case_p_12, "__left__")()  #122 (line in Coconut source)
        _coconut_case_p_13 = _coconut_sentinel  #123 (line in Coconut source)
        if (defines)(_coconut_case_p_13, "__right__"):  #123 (line in Coconut source)
            return dimap(_mirror, _mirror, method(_coconut_case_p_13, "__right__")())  #123 (line in Coconut source)
        _coconut_case_p_14 = _coconut_sentinel  #124 (line in Coconut source)
        if callable(_coconut_case_p_14):  #124 (line in Coconut source)
            return lambda e: either(lambda x: Left(_coconut_case_p_14(x)), Right, e)  #124 (line in Coconut source)
        _coconut_case_p_15 = _coconut_sentinel  #125 (line in Coconut source)
        raise TypeError(f"left': {type(_coconut_case_p_15).__name__} is not a Choice")  #126 (line in Coconut source)


else:  #117 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'T.Any', "return": 'T.Any'})  #120 (line in Coconut source)
    def left_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #117 (line in Coconut source)
        """
    left' :: Choice p => p a b -> p (Either a c) (Either b c)
    """  #117 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #117 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #117 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #117 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #117 (line in Coconut source)
        if not _coconut_match_check_7:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #122 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #122 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_22  #122 (line in Coconut source)
                if not _coconut_match_kwargs:  #122 (line in Coconut source)
                    _coconut_match_check_7 = True  #122 (line in Coconut source)
            if _coconut_match_check_7:  #122 (line in Coconut source)
                p = _coconut_match_set_name_p  #122 (line in Coconut source)
                if (defines)(p, "__left__"):  #122 (line in Coconut source)

                    return _coconut_tail_call_of(method(p, "__left__"))()  #122 (line in Coconut source)
                else:  #122 (line in Coconut source)
                    _coconut_match_check_7 = False  #122 (line in Coconut source)

        if not _coconut_match_check_7:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #123 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_23  #123 (line in Coconut source)
                if not _coconut_match_kwargs:  #123 (line in Coconut source)
                    _coconut_match_check_7 = True  #123 (line in Coconut source)
            if _coconut_match_check_7:  #123 (line in Coconut source)
                p = _coconut_match_set_name_p  #123 (line in Coconut source)
                if (defines)(p, "__right__"):  #123 (line in Coconut source)

                    return _coconut_tail_call_of(dimap)(_mirror, _mirror, method(p, "__right__")())  #123 (line in Coconut source)
                else:  #123 (line in Coconut source)
                    _coconut_match_check_7 = False  #123 (line in Coconut source)

        if not _coconut_match_check_7:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #124 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #124 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_24  #124 (line in Coconut source)
                if not _coconut_match_kwargs:  #124 (line in Coconut source)
                    _coconut_match_check_7 = True  #124 (line in Coconut source)
            if _coconut_match_check_7:  #124 (line in Coconut source)
                p = _coconut_match_set_name_p  #124 (line in Coconut source)
                if callable(p):  #124 (line in Coconut source)

                    return lambda e: either(lambda x: Left(p(x)), Right, e)  #124 (line in Coconut source)
                else:  #124 (line in Coconut source)
                    _coconut_match_check_7 = False  #124 (line in Coconut source)

        if not _coconut_match_check_7:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #125 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #125 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_25  #125 (line in Coconut source)
                if not _coconut_match_kwargs:  #125 (line in Coconut source)
                    _coconut_match_check_7 = True  #125 (line in Coconut source)
            if _coconut_match_check_7:  #125 (line in Coconut source)
                p = _coconut_match_set_name_p  #125 (line in Coconut source)

                raise TypeError(f"left': {type(p).__name__} is not a Choice")  #126 (line in Coconut source)



        if _coconut_match_check_7 is False:  #117 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def left_:', _coconut_match_args, _coconut_match_kwargs)  #117 (line in Coconut source)




if TYPE_CHECKING:  #129 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    def right_(p: T.Any) -> T.Any:  #129 (line in Coconut source)
        """
    right' :: Choice p => p a b -> p (Either c a) (Either c b)
    """  #129 (line in Coconut source)

        _coconut_case_p_16 = p  #134 (line in Coconut source)
        if (defines)(_coconut_case_p_16, "__right__"):  #134 (line in Coconut source)
            return method(_coconut_case_p_16, "__right__")()  #134 (line in Coconut source)
        _coconut_case_p_17 = _coconut_sentinel  #135 (line in Coconut source)
        if (defines)(_coconut_case_p_17, "__left__"):  #135 (line in Coconut source)
            return dimap(_mirror, _mirror, method(_coconut_case_p_17, "__left__")())  #135 (line in Coconut source)
        _coconut_case_p_18 = _coconut_sentinel  #136 (line in Coconut source)
        if callable(_coconut_case_p_18):  #136 (line in Coconut source)
            return lambda e: either(Left, lambda x: Right(_coconut_case_p_18(x)), e)  #136 (line in Coconut source)
        _coconut_case_p_19 = _coconut_sentinel  #137 (line in Coconut source)
        raise TypeError(f"right': {type(_coconut_case_p_19).__name__} is not a Choice")  #138 (line in Coconut source)


else:  #129 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'T.Any', "return": 'T.Any'})  #132 (line in Coconut source)
    def right_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #129 (line in Coconut source)
        """
    right' :: Choice p => p a b -> p (Either c a) (Either c b)
    """  #129 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #129 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #129 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #129 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #129 (line in Coconut source)
        if not _coconut_match_check_8:  #134 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #134 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #134 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_26  #134 (line in Coconut source)
                if not _coconut_match_kwargs:  #134 (line in Coconut source)
                    _coconut_match_check_8 = True  #134 (line in Coconut source)
            if _coconut_match_check_8:  #134 (line in Coconut source)
                p = _coconut_match_set_name_p  #134 (line in Coconut source)
                if (defines)(p, "__right__"):  #134 (line in Coconut source)

                    return _coconut_tail_call_of(method(p, "__right__"))()  #134 (line in Coconut source)
                else:  #134 (line in Coconut source)
                    _coconut_match_check_8 = False  #134 (line in Coconut source)

        if not _coconut_match_check_8:  #135 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #135 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #135 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #135 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_27  #135 (line in Coconut source)
                if not _coconut_match_kwargs:  #135 (line in Coconut source)
                    _coconut_match_check_8 = True  #135 (line in Coconut source)
            if _coconut_match_check_8:  #135 (line in Coconut source)
                p = _coconut_match_set_name_p  #135 (line in Coconut source)
                if (defines)(p, "__left__"):  #135 (line in Coconut source)

                    return _coconut_tail_call_of(dimap)(_mirror, _mirror, method(p, "__left__")())  #135 (line in Coconut source)
                else:  #135 (line in Coconut source)
                    _coconut_match_check_8 = False  #135 (line in Coconut source)

        if not _coconut_match_check_8:  #136 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #136 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #136 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #136 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_28  #136 (line in Coconut source)
                if not _coconut_match_kwargs:  #136 (line in Coconut source)
                    _coconut_match_check_8 = True  #136 (line in Coconut source)
            if _coconut_match_check_8:  #136 (line in Coconut source)
                p = _coconut_match_set_name_p  #136 (line in Coconut source)
                if callable(p):  #136 (line in Coconut source)

                    return lambda e: either(Left, lambda x: Right(p(x)), e)  #136 (line in Coconut source)
                else:  #136 (line in Coconut source)
                    _coconut_match_check_8 = False  #136 (line in Coconut source)

        if not _coconut_match_check_8:  #137 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #137 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #137 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #137 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_29  #137 (line in Coconut source)
                if not _coconut_match_kwargs:  #137 (line in Coconut source)
                    _coconut_match_check_8 = True  #137 (line in Coconut source)
            if _coconut_match_check_8:  #137 (line in Coconut source)
                p = _coconut_match_set_name_p  #137 (line in Coconut source)

                raise TypeError(f"right': {type(p).__name__} is not a Choice")  #138 (line in Coconut source)



        if _coconut_match_check_8 is False:  #129 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def right_:', _coconut_match_args, _coconut_match_kwargs)  #129 (line in Coconut source)




if TYPE_CHECKING:  #141 (line in Coconut source)
    @_coconut_tco  #141 (line in Coconut source)
    def closed(p: T.Any) -> T.Any:  #141 (line in Coconut source)
        """
    closed :: Closed p => p a b -> p (x -> a) (x -> b)
    -- for a function, composition after: g => g ..> p
    """  #141 (line in Coconut source)

        _coconut_case_p_20 = p  #147 (line in Coconut source)
        if (defines)(_coconut_case_p_20, "__closed__"):  #147 (line in Coconut source)
            return method(_coconut_case_p_20, "__closed__")()  #147 (line in Coconut source)
        _coconut_case_p_21 = _coconut_sentinel  #148 (line in Coconut source)
        if callable(_coconut_case_p_21):  #148 (line in Coconut source)
            return lambda g: _coconut_base_compose(g, (_coconut_case_p_21, 0, False))  #148 (line in Coconut source)
        _coconut_case_p_22 = _coconut_sentinel  #149 (line in Coconut source)
        raise TypeError(f"closed: {type(_coconut_case_p_22).__name__} is not Closed")  #150 (line in Coconut source)


else:  #141 (line in Coconut source)
    @_coconut_tco  #141 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'T.Any', "return": 'T.Any'})  #145 (line in Coconut source)
    def closed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #141 (line in Coconut source)
        """
    closed :: Closed p => p a b -> p (x -> a) (x -> b)
    -- for a function, composition after: g => g ..> p
    """  #141 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #141 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #141 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #141 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #141 (line in Coconut source)
        if not _coconut_match_check_9:  #147 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #147 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #147 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_30  #147 (line in Coconut source)
                if not _coconut_match_kwargs:  #147 (line in Coconut source)
                    _coconut_match_check_9 = True  #147 (line in Coconut source)
            if _coconut_match_check_9:  #147 (line in Coconut source)
                p = _coconut_match_set_name_p  #147 (line in Coconut source)
                if (defines)(p, "__closed__"):  #147 (line in Coconut source)

                    return _coconut_tail_call_of(method(p, "__closed__"))()  #147 (line in Coconut source)
                else:  #147 (line in Coconut source)
                    _coconut_match_check_9 = False  #147 (line in Coconut source)

        if not _coconut_match_check_9:  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #148 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #148 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_31  #148 (line in Coconut source)
                if not _coconut_match_kwargs:  #148 (line in Coconut source)
                    _coconut_match_check_9 = True  #148 (line in Coconut source)
            if _coconut_match_check_9:  #148 (line in Coconut source)
                p = _coconut_match_set_name_p  #148 (line in Coconut source)
                if callable(p):  #148 (line in Coconut source)

                    return lambda g: _coconut_base_compose(g, (p, 0, False))  #148 (line in Coconut source)
                else:  #148 (line in Coconut source)
                    _coconut_match_check_9 = False  #148 (line in Coconut source)

        if not _coconut_match_check_9:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #149 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #149 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_32  #149 (line in Coconut source)
                if not _coconut_match_kwargs:  #149 (line in Coconut source)
                    _coconut_match_check_9 = True  #149 (line in Coconut source)
            if _coconut_match_check_9:  #149 (line in Coconut source)
                p = _coconut_match_set_name_p  #149 (line in Coconut source)

                raise TypeError(f"closed: {type(p).__name__} is not Closed")  #150 (line in Coconut source)



        if _coconut_match_check_9 is False:  #141 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def closed:', _coconut_match_args, _coconut_match_kwargs)  #141 (line in Coconut source)




@_coconut_tco  #153 (line in Coconut source)
def curry_(p: T.Any) -> T.Any:  #153 (line in Coconut source)
    """
    curry' :: Closed p => p (a, b) c -> p a (b -> c)
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(dimap)(lambda x: lambda y: (x, y), ident, closed(p))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(curry_)  #153 (line in Coconut source)


if TYPE_CHECKING:  #160 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    def map_(p: T.Any) -> T.Any:  #160 (line in Coconut source)
        """
    map' :: Mapping p => p a b -> p (f a) (f b)
    -- p applied inside any Functor: for a function, fmap$(p)
    """  #160 (line in Coconut source)

        _coconut_case_p_23 = p  #166 (line in Coconut source)
        if (defines)(_coconut_case_p_23, "__map__"):  #166 (line in Coconut source)
            return method(_coconut_case_p_23, "__map__")()  #166 (line in Coconut source)
        _coconut_case_p_24 = _coconut_sentinel  #167 (line in Coconut source)
        if (defines)(_coconut_case_p_24, "__roam__"):  #167 (line in Coconut source)
            return method(_coconut_case_p_24, "__roam__")(lambda func: _coconut_partial(fmap, func))  #167 (line in Coconut source)
        _coconut_case_p_25 = _coconut_sentinel  #168 (line in Coconut source)
        if callable(_coconut_case_p_25):  #168 (line in Coconut source)
            return _coconut_partial(fmap, _coconut_case_p_25)  #168 (line in Coconut source)
        _coconut_case_p_26 = _coconut_sentinel  #169 (line in Coconut source)
        raise TypeError(f"map': {type(_coconut_case_p_26).__name__} is not a Mapping")  #170 (line in Coconut source)


else:  #160 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'T.Any', "return": 'T.Any'})  #164 (line in Coconut source)
    def map_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #160 (line in Coconut source)
        """
    map' :: Mapping p => p a b -> p (f a) (f b)
    -- p applied inside any Functor: for a function, fmap$(p)
    """  #160 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #160 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #160 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #160 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #160 (line in Coconut source)
        if not _coconut_match_check_10:  #166 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #166 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #166 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_33  #166 (line in Coconut source)
                if not _coconut_match_kwargs:  #166 (line in Coconut source)
                    _coconut_match_check_10 = True  #166 (line in Coconut source)
            if _coconut_match_check_10:  #166 (line in Coconut source)
                p = _coconut_match_set_name_p  #166 (line in Coconut source)
                if (defines)(p, "__map__"):  #166 (line in Coconut source)

                    return _coconut_tail_call_of(method(p, "__map__"))()  #166 (line in Coconut source)
                else:  #166 (line in Coconut source)
                    _coconut_match_check_10 = False  #166 (line in Coconut source)

        if not _coconut_match_check_10:  #167 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #167 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #167 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_34  #167 (line in Coconut source)
                if not _coconut_match_kwargs:  #167 (line in Coconut source)
                    _coconut_match_check_10 = True  #167 (line in Coconut source)
            if _coconut_match_check_10:  #167 (line in Coconut source)
                p = _coconut_match_set_name_p  #167 (line in Coconut source)
                if (defines)(p, "__roam__"):  #167 (line in Coconut source)

                    return _coconut_tail_call_of(method(p, "__roam__"))(lambda func: _coconut_partial(fmap, func))  #167 (line in Coconut source)
                else:  #167 (line in Coconut source)
                    _coconut_match_check_10 = False  #167 (line in Coconut source)

        if not _coconut_match_check_10:  #168 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #168 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #168 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #168 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_35  #168 (line in Coconut source)
                if not _coconut_match_kwargs:  #168 (line in Coconut source)
                    _coconut_match_check_10 = True  #168 (line in Coconut source)
            if _coconut_match_check_10:  #168 (line in Coconut source)
                p = _coconut_match_set_name_p  #168 (line in Coconut source)
                if callable(p):  #168 (line in Coconut source)

                    return _coconut_partial(fmap, p)  #168 (line in Coconut source)
                else:  #168 (line in Coconut source)
                    _coconut_match_check_10 = False  #168 (line in Coconut source)

        if not _coconut_match_check_10:  #169 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #169 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #169 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #169 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_36  #169 (line in Coconut source)
                if not _coconut_match_kwargs:  #169 (line in Coconut source)
                    _coconut_match_check_10 = True  #169 (line in Coconut source)
            if _coconut_match_check_10:  #169 (line in Coconut source)
                p = _coconut_match_set_name_p  #169 (line in Coconut source)

                raise TypeError(f"map': {type(p).__name__} is not a Mapping")  #170 (line in Coconut source)



        if _coconut_match_check_10 is False:  #160 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def map_:', _coconut_match_args, _coconut_match_kwargs)  #160 (line in Coconut source)




if TYPE_CHECKING:  #173 (line in Coconut source)
    @_coconut_tco  #173 (line in Coconut source)
    def roam(setter: T.Any, p: T.Any) -> T.Any:  #173 (line in Coconut source)
        """
    roam :: Mapping p => ((a -> b) -> s -> t) -> p a b -> p s t
    -- p applied at every target of a setter, such as fmap or Control.Lens's over(l)
    """  #173 (line in Coconut source)

        _coconut_case_setter_0 = setter  #179 (line in Coconut source)
        _coconut_case_p_27 = p  #179 (line in Coconut source)
        if (defines)(_coconut_case_p_27, "__roam__"):  #179 (line in Coconut source)
            return method(_coconut_case_p_27, "__roam__")(_coconut_case_setter_0)  #179 (line in Coconut source)
        _coconut_case_p_28 = _coconut_sentinel  #180 (line in Coconut source)
        _coconut_case_setter_1 = setter  #180 (line in Coconut source)
        if (defines)(_coconut_case_p_28, "__map__"):  #180 (line in Coconut source)
            return dimap(lambda s: _Bar(lambda func: _coconut_case_setter_1(func)(s)), _lent, map_(_coconut_case_p_28))  #180 (line in Coconut source)
        _coconut_case_p_29 = _coconut_sentinel  #181 (line in Coconut source)
        _coconut_case_setter_2 = setter  #181 (line in Coconut source)
        if callable(_coconut_case_p_29):  #181 (line in Coconut source)
            return _coconut_case_setter_2(_coconut_case_p_29)  #181 (line in Coconut source)
        _coconut_case_p_30 = _coconut_sentinel  #182 (line in Coconut source)
        raise TypeError(f"roam: {type(_coconut_case_p_30).__name__} is not a Mapping")  #183 (line in Coconut source)


else:  #173 (line in Coconut source)
    @_coconut_tco  #173 (line in Coconut source)
    @_coconut_match_params('0 setter, p', {"setter": 'T.Any', "p": 'T.Any', "return": 'T.Any'})  #177 (line in Coconut source)
    def roam(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #173 (line in Coconut source)
        """
    roam :: Mapping p => ((a -> b) -> s -> t) -> p a b -> p s t
    -- p applied at every target of a setter, such as fmap or Control.Lens's over(l)
    """  #173 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #173 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #173 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #173 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #173 (line in Coconut source)
        if not _coconut_match_check_11:  #179 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #179 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("setter" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #179 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("setter")  #179 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #179 (line in Coconut source)
                _coconut_match_set_name_setter = _coconut_match_temp_37  #179 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_38  #179 (line in Coconut source)
                if not _coconut_match_kwargs:  #179 (line in Coconut source)
                    _coconut_match_check_11 = True  #179 (line in Coconut source)
            if _coconut_match_check_11:  #179 (line in Coconut source)
                setter = _coconut_match_set_name_setter  #179 (line in Coconut source)
                p = _coconut_match_set_name_p  #179 (line in Coconut source)
                if (defines)(p, "__roam__"):  #179 (line in Coconut source)

                    return _coconut_tail_call_of(method(p, "__roam__"))(setter)  #179 (line in Coconut source)
                else:  #179 (line in Coconut source)
                    _coconut_match_check_11 = False  #179 (line in Coconut source)

        if not _coconut_match_check_11:  #180 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #180 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("setter" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("setter")  #180 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #180 (line in Coconut source)
                _coconut_match_set_name_setter = _coconut_match_temp_39  #180 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_40  #180 (line in Coconut source)
                if not _coconut_match_kwargs:  #180 (line in Coconut source)
                    _coconut_match_check_11 = True  #180 (line in Coconut source)
            if _coconut_match_check_11:  #180 (line in Coconut source)
                setter = _coconut_match_set_name_setter  #180 (line in Coconut source)
                p = _coconut_match_set_name_p  #180 (line in Coconut source)
                if (defines)(p, "__map__"):  #180 (line in Coconut source)

                    return _coconut_tail_call_of(dimap)(lambda s: _Bar(lambda func: setter(func)(s)), _lent, map_(p))  #180 (line in Coconut source)
                else:  #180 (line in Coconut source)
                    _coconut_match_check_11 = False  #180 (line in Coconut source)

        if not _coconut_match_check_11:  #181 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #181 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("setter" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #181 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("setter")  #181 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #181 (line in Coconut source)
                _coconut_match_set_name_setter = _coconut_match_temp_41  #181 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_42  #181 (line in Coconut source)
                if not _coconut_match_kwargs:  #181 (line in Coconut source)
                    _coconut_match_check_11 = True  #181 (line in Coconut source)
            if _coconut_match_check_11:  #181 (line in Coconut source)
                setter = _coconut_match_set_name_setter  #181 (line in Coconut source)
                p = _coconut_match_set_name_p  #181 (line in Coconut source)
                if callable(p):  #181 (line in Coconut source)

                    return _coconut_tail_call_of(setter)(p)  #181 (line in Coconut source)
                else:  #181 (line in Coconut source)
                    _coconut_match_check_11 = False  #181 (line in Coconut source)

        if not _coconut_match_check_11:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #182 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #182 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_43  #182 (line in Coconut source)
                if not _coconut_match_kwargs:  #182 (line in Coconut source)
                    _coconut_match_check_11 = True  #182 (line in Coconut source)
            if _coconut_match_check_11:  #182 (line in Coconut source)
                p = _coconut_match_set_name_p  #182 (line in Coconut source)

                raise TypeError(f"roam: {type(p).__name__} is not a Mapping")  #183 (line in Coconut source)



        if _coconut_match_check_11 is False:  #173 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def roam:', _coconut_match_args, _coconut_match_kwargs)  #173 (line in Coconut source)




class _Bar(_coconut.typing.NamedTuple("_Bar", [("runBar", '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]')])):  #186 (line in Coconut source)
    """newtype Bar t b a = Bar {runBar :: (a -> b) -> t}, a Functor of what a setter sets"""  #187 (line in Coconut source)

    __slots__ = ()  #186 (line in Coconut source)
    _coconut_is_data = True  #186 (line in Coconut source)
    __match_args__ = ('runBar',)  #186 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #186 (line in Coconut source)
    def __eq__(self, other):  #186 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #186 (line in Coconut source)
    def __hash__(self):  #186 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #186 (line in Coconut source)
    if not TYPE_CHECKING:  #186 (line in Coconut source)
        runBar: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]  #186 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #186 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #186 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #186 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #186 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #186 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runBar,) = _coconut.data_field_getters(1)  #186 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #186 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> _Bar:  #189 (line in Coconut source)
        return _Bar(lambda k: self.runBar(_coconut_base_compose(func, (k, 0, False))))  #189 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runBar',))  #189 (line in Coconut source)

@_coconut_tco  #192 (line in Coconut source)
def _lent(bar: _Bar) -> T.Any:  #192 (line in Coconut source)
    return _coconut_tail_call_of(bar.runBar)(ident)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lent)  #192 (line in Coconut source)


if TYPE_CHECKING:  #195 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    def unfirst(p: T.Any) -> T.Any:  #195 (line in Coconut source)
        """
    unfirst :: Costrong p => p (a, d) (b, d) -> p a b
    -- feeds the second output back in as the second input, as a thunk (see
    --  Control.Arrow's loop, which this is for functions and arrows)
    """  #195 (line in Coconut source)

        _coconut_case_p_31 = p  #202 (line in Coconut source)
        if (defines)(_coconut_case_p_31, "__unfirst__"):  #202 (line in Coconut source)
            return method(_coconut_case_p_31, "__unfirst__")()  #202 (line in Coconut source)
        _coconut_case_p_32 = _coconut_sentinel  #203 (line in Coconut source)
        if (defines)(_coconut_case_p_32, "__unsecond__"):  #203 (line in Coconut source)
            return method(dimap(_swap, _swap, _coconut_case_p_32), "__unsecond__")()  #203 (line in Coconut source)
        _coconut_case_p_33 = _coconut_sentinel  #204 (line in Coconut source)
        if (defines)(_coconut_case_p_33, "__loop__") or not (defines)(_coconut_case_p_33, "__dimap__") and callable(_coconut_case_p_33):  #204 (line in Coconut source)
            return loop(_coconut_case_p_33)  #204 (line in Coconut source)
        _coconut_case_p_34 = _coconut_sentinel  #205 (line in Coconut source)
        raise TypeError(f"unfirst: {type(_coconut_case_p_34).__name__} is not Costrong")  #206 (line in Coconut source)


else:  #195 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'T.Any', "return": 'T.Any'})  #200 (line in Coconut source)
    def unfirst(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #195 (line in Coconut source)
        """
    unfirst :: Costrong p => p (a, d) (b, d) -> p a b
    -- feeds the second output back in as the second input, as a thunk (see
    --  Control.Arrow's loop, which this is for functions and arrows)
    """  #195 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #195 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #195 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #195 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #195 (line in Coconut source)
        if not _coconut_match_check_12:  #202 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #202 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #202 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #202 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_44  #202 (line in Coconut source)
                if not _coconut_match_kwargs:  #202 (line in Coconut source)
                    _coconut_match_check_12 = True  #202 (line in Coconut source)
            if _coconut_match_check_12:  #202 (line in Coconut source)
                p = _coconut_match_set_name_p  #202 (line in Coconut source)
                if (defines)(p, "__unfirst__"):  #202 (line in Coconut source)

                    return _coconut_tail_call_of(method(p, "__unfirst__"))()  #202 (line in Coconut source)
                else:  #202 (line in Coconut source)
                    _coconut_match_check_12 = False  #202 (line in Coconut source)

        if not _coconut_match_check_12:  #203 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #203 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #203 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #203 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_45  #203 (line in Coconut source)
                if not _coconut_match_kwargs:  #203 (line in Coconut source)
                    _coconut_match_check_12 = True  #203 (line in Coconut source)
            if _coconut_match_check_12:  #203 (line in Coconut source)
                p = _coconut_match_set_name_p  #203 (line in Coconut source)
                if (defines)(p, "__unsecond__"):  #203 (line in Coconut source)

                    return _coconut_tail_call_of(method(dimap(_swap, _swap, p), "__unsecond__"))()  #203 (line in Coconut source)
                else:  #203 (line in Coconut source)
                    _coconut_match_check_12 = False  #203 (line in Coconut source)

        if not _coconut_match_check_12:  #204 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #204 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #204 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #204 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_46  #204 (line in Coconut source)
                if not _coconut_match_kwargs:  #204 (line in Coconut source)
                    _coconut_match_check_12 = True  #204 (line in Coconut source)
            if _coconut_match_check_12:  #204 (line in Coconut source)
                p = _coconut_match_set_name_p  #204 (line in Coconut source)
                if (defines)(p, "__loop__") or not (defines)(p, "__dimap__") and callable(p):  #204 (line in Coconut source)

                    return _coconut_tail_call_of(loop)(p)  #204 (line in Coconut source)
                else:  #204 (line in Coconut source)
                    _coconut_match_check_12 = False  #204 (line in Coconut source)

        if not _coconut_match_check_12:  #205 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #205 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #205 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #205 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_47  #205 (line in Coconut source)
                if not _coconut_match_kwargs:  #205 (line in Coconut source)
                    _coconut_match_check_12 = True  #205 (line in Coconut source)
            if _coconut_match_check_12:  #205 (line in Coconut source)
                p = _coconut_match_set_name_p  #205 (line in Coconut source)

                raise TypeError(f"unfirst: {type(p).__name__} is not Costrong")  #206 (line in Coconut source)



        if _coconut_match_check_12 is False:  #195 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def unfirst:', _coconut_match_args, _coconut_match_kwargs)  #195 (line in Coconut source)




if TYPE_CHECKING:  #209 (line in Coconut source)
    @_coconut_tco  #209 (line in Coconut source)
    def unsecond(p: T.Any) -> T.Any:  #209 (line in Coconut source)
        """
    unsecond :: Costrong p => p (d, a) (d, b) -> p a b
    -- feeds the first output back in as the first input
    """  #209 (line in Coconut source)

        _coconut_case_p_35 = p  #215 (line in Coconut source)
        if (defines)(_coconut_case_p_35, "__unsecond__"):  #215 (line in Coconut source)
            return method(_coconut_case_p_35, "__unsecond__")()  #215 (line in Coconut source)
        _coconut_case_p_36 = _coconut_sentinel  #216 (line in Coconut source)
        return unfirst(dimap(_swap, _swap, _coconut_case_p_36))  #216 (line in Coconut source)


else:  #209 (line in Coconut source)
    @_coconut_tco  #209 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'T.Any', "return": 'T.Any'})  #213 (line in Coconut source)
    def unsecond(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #209 (line in Coconut source)
        """
    unsecond :: Costrong p => p (d, a) (d, b) -> p a b
    -- feeds the first output back in as the first input
    """  #209 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #209 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #209 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #209 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #209 (line in Coconut source)
        if not _coconut_match_check_13:  #215 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #215 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #215 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #215 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_48  #215 (line in Coconut source)
                if not _coconut_match_kwargs:  #215 (line in Coconut source)
                    _coconut_match_check_13 = True  #215 (line in Coconut source)
            if _coconut_match_check_13:  #215 (line in Coconut source)
                p = _coconut_match_set_name_p  #215 (line in Coconut source)
                if (defines)(p, "__unsecond__"):  #215 (line in Coconut source)

                    return _coconut_tail_call_of(method(p, "__unsecond__"))()  #215 (line in Coconut source)
                else:  #215 (line in Coconut source)
                    _coconut_match_check_13 = False  #215 (line in Coconut source)

        if not _coconut_match_check_13:  #216 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #216 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #216 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #216 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_49  #216 (line in Coconut source)
                if not _coconut_match_kwargs:  #216 (line in Coconut source)
                    _coconut_match_check_13 = True  #216 (line in Coconut source)
            if _coconut_match_check_13:  #216 (line in Coconut source)
                p = _coconut_match_set_name_p  #216 (line in Coconut source)

                return _coconut_tail_call_of(unfirst)(dimap(_swap, _swap, p))  #216 (line in Coconut source)



        if _coconut_match_check_13 is False:  #209 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def unsecond:', _coconut_match_args, _coconut_match_kwargs)  #209 (line in Coconut source)




if TYPE_CHECKING:  #219 (line in Coconut source)
    @_coconut_tco  #219 (line in Coconut source)
    def unleft(p: T.Any) -> T.Any:  #219 (line in Coconut source)
        """
    unleft :: Cochoice p => p (Either a d) (Either b d) -> p a b
    -- goes around again for as long as the output is a Right
    """  #219 (line in Coconut source)

        _coconut_case_p_37 = p  #225 (line in Coconut source)
        if (defines)(_coconut_case_p_37, "__unleft__"):  #225 (line in Coconut source)
            return method(_coconut_case_p_37, "__unleft__")()  #225 (line in Coconut source)
        _coconut_case_p_38 = _coconut_sentinel  #226 (line in Coconut source)
        if (defines)(_coconut_case_p_38, "__unright__"):  #226 (line in Coconut source)
            return method(dimap(_mirror, _mirror, _coconut_case_p_38), "__unright__")()  #226 (line in Coconut source)
        _coconut_case_p_39 = _coconut_sentinel  # type: ignore  #227 (line in Coconut source)
        if not (defines)(_coconut_case_p_39, "__dimap__") and callable(_coconut_case_p_39):  # type: ignore  #227 (line in Coconut source)
            return _coconut_base_compose(Left, (_coconut_partial(_until_left, _coconut_case_p_39), 0, False))  # type: ignore  #227 (line in Coconut source)
        _coconut_case_p_40 = _coconut_sentinel  #228 (line in Coconut source)
        raise TypeError(f"unleft: {type(_coconut_case_p_40).__name__} is not a Cochoice")  #229 (line in Coconut source)


else:  #219 (line in Coconut source)
    @_coconut_tco  #219 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'T.Any', "return": 'T.Any'})  #223 (line in Coconut source)
    def unleft(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #219 (line in Coconut source)
        """
    unleft :: Cochoice p => p (Either a d) (Either b d) -> p a b
    -- goes around again for as long as the output is a Right
    """  #219 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #219 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #219 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #219 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #219 (line in Coconut source)
        if not _coconut_match_check_14:  #225 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #225 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #225 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #225 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_50  #225 (line in Coconut source)
                if not _coconut_match_kwargs:  #225 (line in Coconut source)
                    _coconut_match_check_14 = True  #225 (line in Coconut source)
            if _coconut_match_check_14:  #225 (line in Coconut source)
                p = _coconut_match_set_name_p  #225 (line in Coconut source)
                if (defines)(p, "__unleft__"):  #225 (line in Coconut source)

                    return _coconut_tail_call_of(method(p, "__unleft__"))()  #225 (line in Coconut source)
                else:  #225 (line in Coconut source)
                    _coconut_match_check_14 = False  #225 (line in Coconut source)

        if not _coconut_match_check_14:  #226 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #226 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #226 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #226 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_51  #226 (line in Coconut source)
                if not _coconut_match_kwargs:  #226 (line in Coconut source)
                    _coconut_match_check_14 = True  #226 (line in Coconut source)
            if _coconut_match_check_14:  #226 (line in Coconut source)
                p = _coconut_match_set_name_p  #226 (line in Coconut source)
                if (defines)(p, "__unright__"):  #226 (line in Coconut source)

                    return _coconut_tail_call_of(method(dimap(_mirror, _mirror, p), "__unright__"))()  #226 (line in Coconut source)
                else:  #226 (line in Coconut source)
                    _coconut_match_check_14 = False  #226 (line in Coconut source)

        if not _coconut_match_check_14:  # type: ignore  #227 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #227 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  # type: ignore  #227 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  # type: ignore  #227 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_52  # type: ignore  #227 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #227 (line in Coconut source)
                    _coconut_match_check_14 = True  # type: ignore  #227 (line in Coconut source)
            if _coconut_match_check_14:  # type: ignore  #227 (line in Coconut source)
                p = _coconut_match_set_name_p  # type: ignore  #227 (line in Coconut source)
                if not (defines)(p, "__dimap__") and callable(p):  # type: ignore  #227 (line in Coconut source)

                    return _coconut_base_compose(Left, (_coconut_partial(_until_left, p), 0, False))  # type: ignore  #227 (line in Coconut source)
                else:  # type: ignore  #227 (line in Coconut source)
                    _coconut_match_check_14 = False  # type: ignore  #227 (line in Coconut source)

        if not _coconut_match_check_14:  #228 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #228 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #228 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #228 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_53  #228 (line in Coconut source)
                if not _coconut_match_kwargs:  #228 (line in Coconut source)
                    _coconut_match_check_14 = True  #228 (line in Coconut source)
            if _coconut_match_check_14:  #228 (line in Coconut source)
                p = _coconut_match_set_name_p  #228 (line in Coconut source)

                raise TypeError(f"unleft: {type(p).__name__} is not a Cochoice")  #229 (line in Coconut source)



        if _coconut_match_check_14 is False:  #219 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def unleft:', _coconut_match_args, _coconut_match_kwargs)  #219 (line in Coconut source)




@_coconut_tco  #232 (line in Coconut source)
def _until_left(p: _coconut.typing.Callable[[T.Any], Either], x: T.Any, wrap: _coconut.typing.Callable[[T.Any], T.Any]=ident) -> T.Any:  #232 (line in Coconut source)
    while True:  #232 (line in Coconut source)
        result = p(x)  #233 (line in Coconut source)
        if (isinstance)(result, Left):  #234 (line in Coconut source)
            return result.x  #235 (line in Coconut source)
        try:  #236 (line in Coconut source)
            _coconut_tre_check_0 = _until_left is _coconut_recursive_func_0  #236 (line in Coconut source)
        except _coconut.NameError:  #236 (line in Coconut source)
            _coconut_tre_check_0 = False  #236 (line in Coconut source)
        if _coconut_tre_check_0:  #236 (line in Coconut source)
            (p, x, wrap,) = (p, (asTypeOf)(wrap(result), x), wrap,)  #236 (line in Coconut source)
            continue  #236 (line in Coconut source)
        else:  #236 (line in Coconut source)
            return _coconut_tail_call_of(_until_left)(p, (asTypeOf)(wrap(result), x), wrap)  #236 (line in Coconut source)
        return None  #232 (line in Coconut source)


_coconut_recursive_func_0 = _until_left  #232 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_until_left)  #232 (line in Coconut source)


if TYPE_CHECKING:  #239 (line in Coconut source)
    @_coconut_tco  #239 (line in Coconut source)
    def unright(p: T.Any) -> T.Any:  #239 (line in Coconut source)
        """
    unright :: Cochoice p => p (Either d a) (Either d b) -> p a b
    -- goes around again for as long as the output is a Left
    """  #239 (line in Coconut source)

        _coconut_case_p_41 = p  #245 (line in Coconut source)
        if (defines)(_coconut_case_p_41, "__unright__"):  #245 (line in Coconut source)
            return method(_coconut_case_p_41, "__unright__")()  #245 (line in Coconut source)
        _coconut_case_p_42 = _coconut_sentinel  #246 (line in Coconut source)
        return unleft(dimap(_mirror, _mirror, _coconut_case_p_42))  #246 (line in Coconut source)


else:  #239 (line in Coconut source)
    @_coconut_tco  #239 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'T.Any', "return": 'T.Any'})  #243 (line in Coconut source)
    def unright(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #239 (line in Coconut source)
        """
    unright :: Cochoice p => p (Either d a) (Either d b) -> p a b
    -- goes around again for as long as the output is a Left
    """  #239 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #239 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #239 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #239 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #239 (line in Coconut source)
        if not _coconut_match_check_15:  #245 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #245 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #245 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #245 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_54  #245 (line in Coconut source)
                if not _coconut_match_kwargs:  #245 (line in Coconut source)
                    _coconut_match_check_15 = True  #245 (line in Coconut source)
            if _coconut_match_check_15:  #245 (line in Coconut source)
                p = _coconut_match_set_name_p  #245 (line in Coconut source)
                if (defines)(p, "__unright__"):  #245 (line in Coconut source)

                    return _coconut_tail_call_of(method(p, "__unright__"))()  #245 (line in Coconut source)
                else:  #245 (line in Coconut source)
                    _coconut_match_check_15 = False  #245 (line in Coconut source)

        if not _coconut_match_check_15:  #246 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #246 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #246 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #246 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_55  #246 (line in Coconut source)
                if not _coconut_match_kwargs:  #246 (line in Coconut source)
                    _coconut_match_check_15 = True  #246 (line in Coconut source)
            if _coconut_match_check_15:  #246 (line in Coconut source)
                p = _coconut_match_set_name_p  #246 (line in Coconut source)

                return _coconut_tail_call_of(unleft)(dimap(_mirror, _mirror, p))  #246 (line in Coconut source)



        if _coconut_match_check_15 is False:  #239 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def unright:', _coconut_match_args, _coconut_match_kwargs)  #239 (line in Coconut source)




if TYPE_CHECKING:  #249 (line in Coconut source)
    _Traversal = _coconut.TypeAliasType("_Traversal", '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], _coconut.typing.Callable[[T.Any], T.Any]]')  # type: _coconut.typing.TypeAlias  #249 (line in Coconut source)
else:  #249 (line in Coconut source)
    _Traversal = _coconut_type_alias('_Traversal', '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], _coconut.typing.Callable[[T.Any], T.Any]]', _coconut.globals())  #249 (line in Coconut source)



if TYPE_CHECKING:  #252 (line in Coconut source)
    @_coconut_tco  #252 (line in Coconut source)
    def wander(trav: _Traversal, p: T.Any) -> T.Any:  #252 (line in Coconut source)
        """
    wander :: Traversing p => (forall f. Applicative f => (a -> f b) -> s -> f t) -> p a b -> p s t
    -- p applied at every target of a van Laarhoven traversal, such as
    --  Control.Lens's traversed, both, or _1 (for functions, Star, and Forget)
    """  #252 (line in Coconut source)

        _coconut_case_p_43 = p  #259 (line in Coconut source)
        if (defines)(_coconut_case_p_43, "__wander__"):  #259 (line in Coconut source)
            return method(_coconut_case_p_43, "__wander__")(trav)  #259 (line in Coconut source)
        _coconut_case_p_44 = _coconut_sentinel  #260 (line in Coconut source)
        if callable(_coconut_case_p_44):  #260 (line in Coconut source)
            return lambda s: ((asTypeOf)(trav(_coconut_base_compose(_coconut_case_p_44, (Identity, 0, False)))(s), Identity(None))).runIdentity  #260 (line in Coconut source)
        _coconut_case_p_45 = _coconut_sentinel  #261 (line in Coconut source)
        raise TypeError(f"wander: {type(_coconut_case_p_45).__name__} is not Traversing")  #262 (line in Coconut source)


else:  #252 (line in Coconut source)
    @_coconut_tco  #252 (line in Coconut source)
    @_coconut_match_params('0 trav, p', {"trav": '_Traversal', "p": 'T.Any', "return": 'T.Any'})  #257 (line in Coconut source)
    def wander(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #252 (line in Coconut source)
        """
    wander :: Traversing p => (forall f. Applicative f => (a -> f b) -> s -> f t) -> p a b -> p s t
    -- p applied at every target of a van Laarhoven traversal, such as
    --  Control.Lens's traversed, both, or _1 (for functions, Star, and Forget)
    """  #252 (line in Coconut source)

        _coconut_match_check_16 = False  # type: _coconut.bool  #252 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #252 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #252 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #252 (line in Coconut source)
        if not _coconut_match_check_16:  #259 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #259 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("trav" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #259 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("trav")  #259 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #259 (line in Coconut source)
                _coconut_match_set_name_trav = _coconut_match_temp_56  #259 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_57  #259 (line in Coconut source)
                if not _coconut_match_kwargs:  #259 (line in Coconut source)
                    _coconut_match_check_16 = True  #259 (line in Coconut source)
            if _coconut_match_check_16:  #259 (line in Coconut source)
                trav = _coconut_match_set_name_trav  #259 (line in Coconut source)
                p = _coconut_match_set_name_p  #259 (line in Coconut source)
                if (defines)(p, "__wander__"):  #259 (line in Coconut source)

                    return _coconut_tail_call_of(method(p, "__wander__"))(trav)  #259 (line in Coconut source)
                else:  #259 (line in Coconut source)
                    _coconut_match_check_16 = False  #259 (line in Coconut source)

        if not _coconut_match_check_16:  #260 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #260 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("trav" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #260 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("trav")  #260 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #260 (line in Coconut source)
                _coconut_match_set_name_trav = _coconut_match_temp_58  #260 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_59  #260 (line in Coconut source)
                if not _coconut_match_kwargs:  #260 (line in Coconut source)
                    _coconut_match_check_16 = True  #260 (line in Coconut source)
            if _coconut_match_check_16:  #260 (line in Coconut source)
                trav = _coconut_match_set_name_trav  #260 (line in Coconut source)
                p = _coconut_match_set_name_p  #260 (line in Coconut source)
                if callable(p):  #260 (line in Coconut source)

                    return lambda s: ((asTypeOf)(trav(_coconut_base_compose(p, (Identity, 0, False)))(s), Identity(None))).runIdentity  #260 (line in Coconut source)
                else:  #260 (line in Coconut source)
                    _coconut_match_check_16 = False  #260 (line in Coconut source)

        if not _coconut_match_check_16:  #261 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #261 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #261 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #261 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_60  #261 (line in Coconut source)
                if not _coconut_match_kwargs:  #261 (line in Coconut source)
                    _coconut_match_check_16 = True  #261 (line in Coconut source)
            if _coconut_match_check_16:  #261 (line in Coconut source)
                p = _coconut_match_set_name_p  #261 (line in Coconut source)

                raise TypeError(f"wander: {type(p).__name__} is not Traversing")  #262 (line in Coconut source)



        if _coconut_match_check_16 is False:  #252 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def wander:', _coconut_match_args, _coconut_match_kwargs)  #252 (line in Coconut source)




@_coconut_tco  #265 (line in Coconut source)
def traverseP(p: T.Any) -> T.Any:  #265 (line in Coconut source)
    """
    traverse' :: (Traversing p, Traversable f) => p a b -> p (f a) (f b)
    -- p applied at every element of a Traversable
    """  #269 (line in Coconut source)
    return _coconut_tail_call_of(wander)(lambda k: _coconut_partial(traverse, k), p)  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseP)  #265 (line in Coconut source)


class Star(_coconut.typing.NamedTuple("Star", [("runStar", '_coconut.typing.Callable[[T.Any], T.Any]')]), Wrapper, Monadic[T.Any]):  #273 (line in Coconut source)
    """
    newtype Star f d c = Star {runStar :: d -> f c}
    -- a Kleisli arrow as a profunctor: its outputs are in a Functor, and it's
    --  an Applicative, an Alternative, or a Monad in c if f is, and a
    --  Category if f is a Monad
    """  #279 (line in Coconut source)

    __slots__ = ()  #273 (line in Coconut source)
    _coconut_is_data = True  #273 (line in Coconut source)
    __match_args__ = ('runStar',)  #273 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #273 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #273 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #273 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #273 (line in Coconut source)
    def __eq__(self, other):  #273 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #273 (line in Coconut source)
    def __hash__(self):  #273 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #273 (line in Coconut source)
    if not TYPE_CHECKING:  #273 (line in Coconut source)
        runStar: _coconut.typing.Callable[[T.Any], T.Any]  #273 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #273 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #273 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #273 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #273 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #273 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runStar,) = _coconut.data_field_getters(1)  #273 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #273 (line in Coconut source)

    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> Star:  #281 (line in Coconut source)
        return Star(_coconut_base_compose(f, (self.runStar, 0, False), (_coconut_partial(fmap, g), 0, False)))  #281 (line in Coconut source)


    def __fmap__(self, g: _coconut.typing.Callable[[T.Any], T.Any]) -> Star:  #283 (line in Coconut source)
        return Star(_coconut_base_compose(self.runStar, (_coconut_partial(fmap, g), 0, False)))  #283 (line in Coconut source)


    def __first__(self) -> Star:  #285 (line in Coconut source)
        if TYPE_CHECKING:  #285 (line in Coconut source)
            _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(fmap(lambda b: (b, y), self.runStar(x))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #285 (line in Coconut source)
        else:  #285 (line in Coconut source)
            @_coconut_tco  #285 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #285 (line in Coconut source)
            def _coconut_lambda_4(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #285 (line in Coconut source)
                _coconut_match_check_17 = False  #285 (line in Coconut source)
                if TYPE_CHECKING:  #285 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #285 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #285 (line in Coconut source)
                    x = _coconut_sentinel  #285 (line in Coconut source)
                    y = _coconut_sentinel  #285 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #285 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #285 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #285 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #285 (line in Coconut source)
                if _coconut_match_args_len == 1:  #285 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[0]  #285 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list) or _coconut.isinstance(_coconut_match_temp_61, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_61) == 2):  #285 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_61[0]  #285 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_61[1]  #285 (line in Coconut source)
                        if not _coconut_match_kwargs:  #285 (line in Coconut source)
                            _coconut_match_check_17 = True  #285 (line in Coconut source)
                if _coconut_match_check_17:  #285 (line in Coconut source)
                    x = _coconut_match_set_name_x  #285 (line in Coconut source)
                    y = _coconut_match_set_name_y  #285 (line in Coconut source)
                if _coconut_match_check_17 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_61, _coconut.str_like_types)):  #285 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def __first__(self) -> Star = Star(def ((x, y)) => fmap(b => (b, y), self.runStar(x)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #285 (line in Coconut source)
                if _coconut_match_check_17 is False:  #285 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def __first__(self) -> Star = Star(def ((x, y)) => fmap(b => (b, y), self.runStar(x)))', _coconut_match_args, _coconut_match_kwargs)  #285 (line in Coconut source)
                return _coconut_tail_call_of(fmap)(lambda b: (b, y), self.runStar(x))  #285 (line in Coconut source)

        return Star(((lambda _coconut_lambda_arg_0: ([(fmap(lambda b: (b, y), self.runStar(x))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4))  #285 (line in Coconut source)


    def __second__(self) -> Star:  #287 (line in Coconut source)
        if TYPE_CHECKING:  #287 (line in Coconut source)
            _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([(fmap(lambda b: (x, b), self.runStar(y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #287 (line in Coconut source)
        else:  #287 (line in Coconut source)
            @_coconut_tco  #287 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #287 (line in Coconut source)
            def _coconut_lambda_5(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #287 (line in Coconut source)
                _coconut_match_check_18 = False  #287 (line in Coconut source)
                if TYPE_CHECKING:  #287 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #287 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #287 (line in Coconut source)
                    x = _coconut_sentinel  #287 (line in Coconut source)
                    y = _coconut_sentinel  #287 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #287 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #287 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #287 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #287 (line in Coconut source)
                if _coconut_match_args_len == 1:  #287 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[0]  #287 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_62, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_62, _coconut.list) or _coconut.isinstance(_coconut_match_temp_62, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_62) == 2):  #287 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_62[0]  #287 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_62[1]  #287 (line in Coconut source)
                        if not _coconut_match_kwargs:  #287 (line in Coconut source)
                            _coconut_match_check_18 = True  #287 (line in Coconut source)
                if _coconut_match_check_18:  #287 (line in Coconut source)
                    x = _coconut_match_set_name_x  #287 (line in Coconut source)
                    y = _coconut_match_set_name_y  #287 (line in Coconut source)
                if _coconut_match_check_18 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_62, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_62, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_62, _coconut.str_like_types)):  #287 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def __second__(self) -> Star = Star(def ((x, y)) => fmap(b => (x, b), self.runStar(y)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #287 (line in Coconut source)
                if _coconut_match_check_18 is False:  #287 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def __second__(self) -> Star = Star(def ((x, y)) => fmap(b => (x, b), self.runStar(y)))', _coconut_match_args, _coconut_match_kwargs)  #287 (line in Coconut source)
                return _coconut_tail_call_of(fmap)(lambda b: (x, b), self.runStar(y))  #287 (line in Coconut source)

        return Star(((lambda _coconut_lambda_arg_0: ([(fmap(lambda b: (x, b), self.runStar(y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5))  #287 (line in Coconut source)


    def __left__(self) -> Star:  #289 (line in Coconut source)
        return Star(lambda e: either(_coconut_base_compose(self.runStar, (_coconut_partial(fmap, Left), 0, False)), _coconut_base_compose(Right, (pure, 0, False)), e))  #289 (line in Coconut source)


    def __right__(self) -> Star:  #291 (line in Coconut source)
        return Star(lambda e: either(_coconut_base_compose(Left, (pure, 0, False)), _coconut_base_compose(self.runStar, (_coconut_partial(fmap, Right), 0, False)), e))  #291 (line in Coconut source)


    def __wander__(self, trav: _Traversal) -> Star:  #293 (line in Coconut source)
        return Star(trav(self.runStar))  #293 (line in Coconut source)


    def __map__(self) -> Star:  #295 (line in Coconut source)
# (not at the top, since Data.Functor.Rep has instances for types that use this module)
        from prelude.Data.Distributive import collect  #297 (line in Coconut source)

        return Star(_coconut_partial(collect, self.runStar))  #299 (line in Coconut source)


    def __unright__(self) -> Star:  #301 (line in Coconut source)
        return Star(_coconut_base_compose(Right, (_coconut_partial(_until_right, self.runStar), 0, False)))  #301 (line in Coconut source)


    @staticmethod  #303 (line in Coconut source)
    def __arr__(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Star:  #304 (line in Coconut source)
        return Star(_coconut_base_compose(func, (pure, 0, False)))  #304 (line in Coconut source)


    def __andThen__(self, other: Star) -> Star:  #306 (line in Coconut source)
        return Star(lambda x: bind(self.runStar(x), other.runStar))  #306 (line in Coconut source)


    @staticmethod  #308 (line in Coconut source)
    def __pure__(x: T.Any) -> Star:  #309 (line in Coconut source)
        return Star(const(pure(x)))  #309 (line in Coconut source)


    def __ap__(self, other: Star) -> Star:  #311 (line in Coconut source)
        return Star(lambda x: ap(self.runStar(x), other.runStar(x)))  #311 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[T.Any], Star]) -> Star:  #313 (line in Coconut source)
        return Star(lambda x: bind(self.runStar(x), lambda y: ((asTypeOf)(func(y), self)).runStar(x)))  #314 (line in Coconut source)


    @staticmethod  #316 (line in Coconut source)
    def __empty__() -> Star:  #317 (line in Coconut source)
        return Star(const(empty))  #317 (line in Coconut source)


    def __alt__(self, other: Star) -> Star:  #319 (line in Coconut source)
        return Star(lambda x: alt(self.runStar(x), other.runStar(x)))  #319 (line in Coconut source)


    @_coconut_tco  #321 (line in Coconut source)
    def __call__(self, x: T.Any) -> T.Any:  #321 (line in Coconut source)
        return _coconut_tail_call_of(self.runStar)(x)  #321 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runStar',))  #321 (line in Coconut source)

@_coconut_tco  #324 (line in Coconut source)
def _until_right(func: _coconut.typing.Callable[[T.Any], T.Any], x: Either) -> T.Any:  #324 (line in Coconut source)
# (go around with a Left, once the functor's been turned inside out)
    while True:  #324 (line in Coconut source)
        result = sequenceA(func(x))  #326 (line in Coconut source)
        if (isinstance)(result, Right):  #327 (line in Coconut source)
            return result.x  #328 (line in Coconut source)
        try:  #329 (line in Coconut source)
            _coconut_tre_check_0 = _until_right is _coconut_recursive_func_1  #329 (line in Coconut source)
        except _coconut.NameError:  #329 (line in Coconut source)
            _coconut_tre_check_0 = False  #329 (line in Coconut source)
        if _coconut_tre_check_0:  #329 (line in Coconut source)
            (func, x,) = (func, result,)  #329 (line in Coconut source)
            continue  #329 (line in Coconut source)
        else:  #329 (line in Coconut source)
            return _coconut_tail_call_of(_until_right)(func, result)  #329 (line in Coconut source)
        return None  #324 (line in Coconut source)


_coconut_recursive_func_1 = _until_right  #324 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_until_right)  #324 (line in Coconut source)


class Costar(_coconut.typing.NamedTuple("Costar", [("runCostar", '_coconut.typing.Callable[[T.Any], T.Any]')]), Wrapper, Monadic[T.Any]):  #332 (line in Coconut source)
    """
    newtype Costar f d c = Costar {runCostar :: f d -> c}
    -- a co-Kleisli arrow as a profunctor: its inputs are in a Functor
    """  #336 (line in Coconut source)

    __slots__ = ()  #332 (line in Coconut source)
    _coconut_is_data = True  #332 (line in Coconut source)
    __match_args__ = ('runCostar',)  #332 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #332 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #332 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #332 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #332 (line in Coconut source)
    def __eq__(self, other):  #332 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #332 (line in Coconut source)
    def __hash__(self):  #332 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #332 (line in Coconut source)
    if not TYPE_CHECKING:  #332 (line in Coconut source)
        runCostar: _coconut.typing.Callable[[T.Any], T.Any]  #332 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #332 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #332 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #332 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #332 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #332 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runCostar,) = _coconut.data_field_getters(1)  #332 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #332 (line in Coconut source)

    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> Costar:  #338 (line in Coconut source)
        return Costar(_coconut_base_compose(_coconut_partial(fmap, f), (self.runCostar, 0, False), (g, 0, False)))  #338 (line in Coconut source)


    def __fmap__(self, g: _coconut.typing.Callable[[T.Any], T.Any]) -> Costar:  #340 (line in Coconut source)
        return Costar(_coconut_base_compose(self.runCostar, (g, 0, False)))  #340 (line in Coconut source)


    def __closed__(self) -> Costar:  #342 (line in Coconut source)
        return Costar(lambda fs: lambda x: self.runCostar(fmap(lambda f: f(x), fs)))  #342 (line in Coconut source)


    def __unfirst__(self) -> Costar:  #344 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #345 (line in Coconut source)
            if TYPE_CHECKING:  #345 (line in Coconut source)
                xs = _coconut.typing.cast(_coconut.typing.Any, None)  #345 (line in Coconut source)
            else:  #345 (line in Coconut source)
                try: xs = _coconut_lambda_locals_0['xs'] if 'xs' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #345 (line in Coconut source)
                except _coconut.NameError: pass  #345 (line in Coconut source)
            if TYPE_CHECKING:  #345 (line in Coconut source)
                _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([(self.runCostar(fmap(lambda y: (y, rec), ys))) for [ys, rec] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #345 (line in Coconut source)
            else:  #345 (line in Coconut source)
                @_coconut_tco  #345 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #345 (line in Coconut source)
                def _coconut_lambda_6(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #345 (line in Coconut source)
                    _coconut_match_check_19 = False  #345 (line in Coconut source)
                    if TYPE_CHECKING:  #345 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_sentinel  #345 (line in Coconut source)
                        _coconut_match_set_name_rec = _coconut_sentinel  #345 (line in Coconut source)
                        ys = _coconut_sentinel  #345 (line in Coconut source)
                        rec = _coconut_sentinel  #345 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #345 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #345 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #345 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #345 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #345 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_args[0]  #345 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_63, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_63, _coconut.list) or _coconut.isinstance(_coconut_match_temp_63, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_63) == 2):  #345 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_63[0]  #345 (line in Coconut source)
                            _coconut_match_set_name_rec = _coconut_match_temp_63[1]  #345 (line in Coconut source)
                            if not _coconut_match_kwargs:  #345 (line in Coconut source)
                                _coconut_match_check_19 = True  #345 (line in Coconut source)
                    if _coconut_match_check_19:  #345 (line in Coconut source)
                        ys = _coconut_match_set_name_ys  #345 (line in Coconut source)
                        rec = _coconut_match_set_name_rec  #345 (line in Coconut source)
                    if _coconut_match_check_19 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_63, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_63, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_63, _coconut.str_like_types)):  #345 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Costar(xs => loop(def ((ys, rec)) => self.runCostar(fmap(y => (y, rec), ys)))(xs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #345 (line in Coconut source)
                    if _coconut_match_check_19 is False:  #345 (line in Coconut source)
                        raise _coconut_FunctionMatchError('Costar(xs => loop(def ((ys, rec)) => self.runCostar(fmap(y => (y, rec), ys)))(xs))', _coconut_match_args, _coconut_match_kwargs)  #345 (line in Coconut source)
                    return _coconut_tail_call_of(self.runCostar)(fmap(lambda y: (y, rec), ys))  #345 (line in Coconut source)

            return _coconut_lambda_6  #345 (line in Coconut source)
        return Costar(lambda xs: loop(((lambda _coconut_lambda_arg_0: ([(self.runCostar(fmap(lambda y: (y, rec), ys))) for [ys, rec] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: xs, )))))(xs))  #345 (line in Coconut source)


    def __unleft__(self) -> Costar:  #347 (line in Coconut source)
        return Costar(lambda xs: _until_left(self.runCostar, fmap(Left, xs), pure))  #347 (line in Coconut source)


    @staticmethod  #349 (line in Coconut source)
    def __pure__(x: T.Any) -> Costar:  #350 (line in Coconut source)
        return Costar(const(x))  #350 (line in Coconut source)


    def __ap__(self, other: Costar) -> Costar:  #352 (line in Coconut source)
        return Costar(lambda xs: self.runCostar(xs)(other.runCostar(xs)))  #352 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[T.Any], Costar]) -> Costar:  #354 (line in Coconut source)
        return Costar(lambda xs: ((asTypeOf)(func(self.runCostar(xs)), self)).runCostar(xs))  #355 (line in Coconut source)


    @_coconut_tco  #357 (line in Coconut source)
    def __call__(self, x: T.Any) -> T.Any:  #357 (line in Coconut source)
        return _coconut_tail_call_of(self.runCostar)(x)  #357 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runCostar',))  #357 (line in Coconut source)

class Forget(_coconut.typing.NamedTuple("Forget", [("runForget", '_coconut.typing.Callable[[T.Any], T.Any]')]), Wrapper):  #360 (line in Coconut source)
    """
    newtype Forget r a b = Forget {runForget :: a -> r}
    -- a getter as a profunctor: it never produces a b, so mapping the
    --  output does nothing (and left' needs r to be a Monoid)
    """  #365 (line in Coconut source)

    __slots__ = ()  #360 (line in Coconut source)
    _coconut_is_data = True  #360 (line in Coconut source)
    __match_args__ = ('runForget',)  #360 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #360 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #360 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #360 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #360 (line in Coconut source)
    def __eq__(self, other):  #360 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #360 (line in Coconut source)
    def __hash__(self):  #360 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #360 (line in Coconut source)
    if not TYPE_CHECKING:  #360 (line in Coconut source)
        runForget: _coconut.typing.Callable[[T.Any], T.Any]  #360 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #360 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #360 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #360 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #360 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #360 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runForget,) = _coconut.data_field_getters(1)  #360 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #360 (line in Coconut source)

    def __contramap__(self, f: _coconut.typing.Callable[[T.Any], T.Any]) -> Forget:  #367 (line in Coconut source)
        return self  #367 (line in Coconut source)


    def __mappend__(self, other: Forget) -> Forget:  #369 (line in Coconut source)
        return Forget(lambda x: mappend(self.runForget(x), other.runForget(x)))  #370 (line in Coconut source)


    @staticmethod  #372 (line in Coconut source)
    def __mempty__() -> Forget:  #373 (line in Coconut source)
        return Forget(const(mempty))  #373 (line in Coconut source)


    def __unleft__(self) -> Forget:  #375 (line in Coconut source)
        return Forget(_coconut_base_compose(Left, (self.runForget, 0, False)))  #375 (line in Coconut source)


    def __unright__(self) -> Forget:  #377 (line in Coconut source)
        return Forget(_coconut_base_compose(Right, (self.runForget, 0, False)))  #377 (line in Coconut source)


    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> Forget:  #379 (line in Coconut source)
        return Forget(_coconut_base_compose(f, (self.runForget, 0, False)))  #379 (line in Coconut source)


    def __fmap__(self, g: _coconut.typing.Callable[[T.Any], T.Any]) -> Forget:  #381 (line in Coconut source)
        return self  #381 (line in Coconut source)


    def __first__(self) -> Forget:  #383 (line in Coconut source)
        return Forget(_coconut_base_compose(_coconut.operator.itemgetter((0)), (self.runForget, 0, False)))  #383 (line in Coconut source)


    def __second__(self) -> Forget:  #385 (line in Coconut source)
        return Forget(_coconut_base_compose(_coconut.operator.itemgetter((1)), (self.runForget, 0, False)))  #385 (line in Coconut source)


    def __left__(self) -> Forget:  #387 (line in Coconut source)
        return Forget(lambda e: either(self.runForget, lambda _: mempty, e))  #387 (line in Coconut source)


    def __right__(self) -> Forget:  #389 (line in Coconut source)
        return Forget(lambda e: either(lambda _: mempty, self.runForget, e))  #389 (line in Coconut source)


    def __wander__(self, trav: _Traversal) -> Forget:  #391 (line in Coconut source)
        return Forget(lambda s: ((asTypeOf)(trav(_coconut_base_compose(self.runForget, (Const, 0, False)))(s), Const(mempty))).getConst)  #392 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runForget',))  #392 (line in Coconut source)

runStar = ((lambda _coconut_obj: _coconut_obj.runStar) if TYPE_CHECKING else _coconut.operator.attrgetter("runStar"))  #395 (line in Coconut source)
runCostar = ((lambda _coconut_obj: _coconut_obj.runCostar) if TYPE_CHECKING else _coconut.operator.attrgetter("runCostar"))  #396 (line in Coconut source)
runForget = ((lambda _coconut_obj: _coconut_obj.runForget) if TYPE_CHECKING else _coconut.operator.attrgetter("runForget"))  #397 (line in Coconut source)


__all__ = [  #400 (line in Coconut source)
    "Profunctor",  #401 (line in Coconut source)
    "dimap",  #402 (line in Coconut source)
    "lmap",  #403 (line in Coconut source)
    "rmap",  #404 (line in Coconut source)
    "first_",  #405 (line in Coconut source)
    "second_",  #406 (line in Coconut source)
    "uncurry_",  #407 (line in Coconut source)
    "strong",  #408 (line in Coconut source)
    "left_",  #409 (line in Coconut source)
    "right_",  #410 (line in Coconut source)
    "closed",  #411 (line in Coconut source)
    "curry_",  #412 (line in Coconut source)
    "map_",  #413 (line in Coconut source)
    "roam",  #414 (line in Coconut source)
    "unfirst",  #415 (line in Coconut source)
    "unsecond",  #416 (line in Coconut source)
    "unleft",  #417 (line in Coconut source)
    "unright",  #418 (line in Coconut source)
    "wander",  #419 (line in Coconut source)
    "traverseP",  #420 (line in Coconut source)
    "Star",  #421 (line in Coconut source)
    "runStar",  #422 (line in Coconut source)
    "Costar",  #423 (line in Coconut source)
    "runCostar",  #424 (line in Coconut source)
    "Forget",  #425 (line in Coconut source)
    "runForget"]  #426 (line in Coconut source)
