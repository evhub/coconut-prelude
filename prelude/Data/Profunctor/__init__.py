#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6ba1972d

# Compiled with Coconut version 3.4.0-post_dev39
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
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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
from prelude.base.types import Either  #39 (line in Coconut source)
from prelude.base.types import Left  #39 (line in Coconut source)
from prelude.base.types import Right  #39 (line in Coconut source)
from prelude.base.types import either  #39 (line in Coconut source)
from prelude.base.foldable import sequenceA  #40 (line in Coconut source)
from prelude.base.foldable import traverse  #40 (line in Coconut source)
from prelude.base.newtype import Wrapper  #41 (line in Coconut source)
from prelude.Control.Arrow import loop  #42 (line in Coconut source)
from prelude.Control.Category import andThen  #43 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #44 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #45 (line in Coconut source)


class Profunctor(T.Protocol):  #48 (line in Coconut source)
    """
    class Profunctor p where
        dimap :: (a -> b) -> (c -> d) -> p b c -> p a d
    """  #52 (line in Coconut source)
    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any], /) -> T.Any:  #53 (line in Coconut source)
        ...  #53 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #53 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #53 (line in Coconut source)

if TYPE_CHECKING:  #56 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    def dimap(f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> T.Any:  #56 (line in Coconut source)
        """
    dimap :: Profunctor p => (a -> b) -> (c -> d) -> p b c -> p a d
    -- maps the input with f and the output with g: for a function, f ..> p ..> g
    """  #56 (line in Coconut source)

        _coconut_case_p_0 = p  #62 (line in Coconut source)
        if (defines)(_coconut_case_p_0, "__dimap__"):  #62 (line in Coconut source)
            return method(_coconut_case_p_0, "__dimap__")(f, g)  #62 (line in Coconut source)
        _coconut_case_p_1 = _coconut_sentinel  #63 (line in Coconut source)
        if (defines)(_coconut_case_p_1, "__andThen__"):  #63 (line in Coconut source)
            return (andThen)((andThen)(f, _coconut_case_p_1), g)  #63 (line in Coconut source)
        _coconut_case_p_2 = _coconut_sentinel  #64 (line in Coconut source)
        if callable(_coconut_case_p_2):  #64 (line in Coconut source)
            return _coconut_base_compose(f, (_coconut_case_p_2, 0, False), (g, 0, False))  #64 (line in Coconut source)
        _coconut_case_p_3 = _coconut_sentinel  #65 (line in Coconut source)
        raise TypeError(f"dimap: {type(_coconut_case_p_3).__name__} is not a Profunctor")  #66 (line in Coconut source)


else:  #56 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    @_coconut_match_params('0 f, g, p', {"f": '_coconut.typing.Callable[[T.Any], T.Any]', "g": '_coconut.typing.Callable[[T.Any], T.Any]', "p": 'T.Any', "return": 'T.Any'})  #60 (line in Coconut source)
    def dimap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #56 (line in Coconut source)
        """
    dimap :: Profunctor p => (a -> b) -> (c -> d) -> p b c -> p a d
    -- maps the input with f and the output with g: for a function, f ..> p ..> g
    """  #56 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #56 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #56 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #56 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #56 (line in Coconut source)
        if not _coconut_match_check_0:  #62 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #62 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #62 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #62 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #62 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #62 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_0  #62 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_1  #62 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_2  #62 (line in Coconut source)
                if not _coconut_match_kwargs:  #62 (line in Coconut source)
                    _coconut_match_check_0 = True  #62 (line in Coconut source)
            if _coconut_match_check_0:  #62 (line in Coconut source)
                f = _coconut_match_set_name_f  #62 (line in Coconut source)
                g = _coconut_match_set_name_g  #62 (line in Coconut source)
                p = _coconut_match_set_name_p  #62 (line in Coconut source)
                if (defines)(p, "__dimap__"):  #62 (line in Coconut source)

                    return _coconut_tail_call_of(method(p, "__dimap__"))(f, g)  #62 (line in Coconut source)
                else:  #62 (line in Coconut source)
                    _coconut_match_check_0 = False  #62 (line in Coconut source)

        if not _coconut_match_check_0:  #63 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #63 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #63 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #63 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #63 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #63 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_3  #63 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_4  #63 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_5  #63 (line in Coconut source)
                if not _coconut_match_kwargs:  #63 (line in Coconut source)
                    _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)
                f = _coconut_match_set_name_f  #63 (line in Coconut source)
                g = _coconut_match_set_name_g  #63 (line in Coconut source)
                p = _coconut_match_set_name_p  #63 (line in Coconut source)
                if (defines)(p, "__andThen__"):  #63 (line in Coconut source)

                    return _coconut_tail_call_of((andThen))((andThen)(f, p), g)  #63 (line in Coconut source)
                else:  #63 (line in Coconut source)
                    _coconut_match_check_0 = False  #63 (line in Coconut source)

        if not _coconut_match_check_0:  #64 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #64 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #64 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #64 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #64 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_6  #64 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_7  #64 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_8  #64 (line in Coconut source)
                if not _coconut_match_kwargs:  #64 (line in Coconut source)
                    _coconut_match_check_0 = True  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)
                f = _coconut_match_set_name_f  #64 (line in Coconut source)
                g = _coconut_match_set_name_g  #64 (line in Coconut source)
                p = _coconut_match_set_name_p  #64 (line in Coconut source)
                if callable(p):  #64 (line in Coconut source)

                    return _coconut_base_compose(f, (p, 0, False), (g, 0, False))  #64 (line in Coconut source)
                else:  #64 (line in Coconut source)
                    _coconut_match_check_0 = False  #64 (line in Coconut source)

        if not _coconut_match_check_0:  #65 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #65 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #65 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_9  #65 (line in Coconut source)
                if not _coconut_match_kwargs:  #65 (line in Coconut source)
                    _coconut_match_check_0 = True  #65 (line in Coconut source)
            if _coconut_match_check_0:  #65 (line in Coconut source)
                p = _coconut_match_set_name_p  #65 (line in Coconut source)

                raise TypeError(f"dimap: {type(p).__name__} is not a Profunctor")  #66 (line in Coconut source)



        if _coconut_match_check_0 is False:  #56 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def dimap:', _coconut_match_args, _coconut_match_kwargs)  #56 (line in Coconut source)




@_coconut_tco  #69 (line in Coconut source)
def lmap(f: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> T.Any:  #69 (line in Coconut source)
    """
    lmap :: Profunctor p => (a -> b) -> p b c -> p a c
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(dimap)(f, ident, p)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lmap)  #69 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def rmap(g: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> T.Any:  #76 (line in Coconut source)
    """
    rmap :: Profunctor p => (b -> c) -> p a b -> p a c
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(dimap)(ident, g, p)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rmap)  #76 (line in Coconut source)


def _swap(pair: (_coconut.typing.Tuple[T.Any, T.Any])) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #83 (line in Coconut source)
    return (pair[1], pair[0])  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_swap)  #83 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def _mirror(e: Either) -> Either:  #86 (line in Coconut source)
    return _coconut_tail_call_of(either)(Right, Left, e)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mirror)  #86 (line in Coconut source)


if TYPE_CHECKING:  #89 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    def first_(p: T.Any) -> T.Any:  #89 (line in Coconut source)
        """
    first' :: Strong p => p a b -> p (a, c) (b, c)
    """  #89 (line in Coconut source)

        _coconut_case_p_4 = p  #94 (line in Coconut source)
        if (defines)(_coconut_case_p_4, "__first__"):  #94 (line in Coconut source)
            return method(_coconut_case_p_4, "__first__")()  #94 (line in Coconut source)
        _coconut_case_p_5 = _coconut_sentinel  #95 (line in Coconut source)
        if (defines)(_coconut_case_p_5, "__second__"):  #95 (line in Coconut source)
            return dimap(_swap, _swap, method(_coconut_case_p_5, "__second__")())  #95 (line in Coconut source)
        _coconut_case_p_6 = _coconut_sentinel  #96 (line in Coconut source)
        if callable(_coconut_case_p_6):  #96 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #97 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)
                _coconut_match_check_1 = False  #97 (line in Coconut source)
                if TYPE_CHECKING:  #97 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #97 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #97 (line in Coconut source)
                    x = _coconut_sentinel  #97 (line in Coconut source)
                    y = _coconut_sentinel  #97 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #97 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
                if _coconut_match_args_len == 1:  #97 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #97 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2):  #97 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10[0]  #97 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_10[1]  #97 (line in Coconut source)
                        if not _coconut_match_kwargs:  #97 (line in Coconut source)
                            _coconut_match_check_1 = True  #97 (line in Coconut source)
                if _coconut_match_check_1:  #97 (line in Coconut source)
                    x = _coconut_match_set_name_x  #97 (line in Coconut source)
                    y = _coconut_match_set_name_y  #97 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #97 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(p if callable(p)) = def ((x, y)) => (p(x), y)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #97 (line in Coconut source)
                if _coconut_match_check_1 is False:  #97 (line in Coconut source)
                    raise _coconut_FunctionMatchError('case(p if callable(p)) = def ((x, y)) => (p(x), y)', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)
                return (_coconut_case_p_6(x), y)  #97 (line in Coconut source)

            return _coconut_lambda_0  #96 (line in Coconut source)
        _coconut_case_p_7 = _coconut_sentinel  #97 (line in Coconut source)
        raise TypeError(f"first': {type(_coconut_case_p_7).__name__} is not Strong")  #98 (line in Coconut source)


else:  #89 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'T.Any', "return": 'T.Any'})  #92 (line in Coconut source)
    def first_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #89 (line in Coconut source)
        """
    first' :: Strong p => p a b -> p (a, c) (b, c)
    """  #89 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #89 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #89 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #89 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #89 (line in Coconut source)
        if not _coconut_match_check_2:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #94 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #94 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_11  #94 (line in Coconut source)
                if not _coconut_match_kwargs:  #94 (line in Coconut source)
                    _coconut_match_check_2 = True  #94 (line in Coconut source)
            if _coconut_match_check_2:  #94 (line in Coconut source)
                p = _coconut_match_set_name_p  #94 (line in Coconut source)
                if (defines)(p, "__first__"):  #94 (line in Coconut source)

                    return _coconut_tail_call_of(method(p, "__first__"))()  #94 (line in Coconut source)
                else:  #94 (line in Coconut source)
                    _coconut_match_check_2 = False  #94 (line in Coconut source)

        if not _coconut_match_check_2:  #95 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #95 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_12  #95 (line in Coconut source)
                if not _coconut_match_kwargs:  #95 (line in Coconut source)
                    _coconut_match_check_2 = True  #95 (line in Coconut source)
            if _coconut_match_check_2:  #95 (line in Coconut source)
                p = _coconut_match_set_name_p  #95 (line in Coconut source)
                if (defines)(p, "__second__"):  #95 (line in Coconut source)

                    return _coconut_tail_call_of(dimap)(_swap, _swap, method(p, "__second__")())  #95 (line in Coconut source)
                else:  #95 (line in Coconut source)
                    _coconut_match_check_2 = False  #95 (line in Coconut source)

        if not _coconut_match_check_2:  #96 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #96 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #96 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_13  #96 (line in Coconut source)
                if not _coconut_match_kwargs:  #96 (line in Coconut source)
                    _coconut_match_check_2 = True  #96 (line in Coconut source)
            if _coconut_match_check_2:  #96 (line in Coconut source)
                p = _coconut_match_set_name_p  #96 (line in Coconut source)
                if callable(p):  #96 (line in Coconut source)

                    @_coconut_match_params('1 _coconut_match_arg_0')  #97 (line in Coconut source)
                    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)
                        _coconut_match_check_1 = False  #97 (line in Coconut source)
                        if TYPE_CHECKING:  #97 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #97 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_sentinel  #97 (line in Coconut source)
                            x = _coconut_sentinel  #97 (line in Coconut source)
                            y = _coconut_sentinel  #97 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #97 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #97 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_args[0]  #97 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2):  #97 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_10[0]  #97 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_10[1]  #97 (line in Coconut source)
                                if not _coconut_match_kwargs:  #97 (line in Coconut source)
                                    _coconut_match_check_1 = True  #97 (line in Coconut source)
                        if _coconut_match_check_1:  #97 (line in Coconut source)
                            x = _coconut_match_set_name_x  #97 (line in Coconut source)
                            y = _coconut_match_set_name_y  #97 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #97 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(p if callable(p)) = def ((x, y)) => (p(x), y)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #97 (line in Coconut source)
                        if _coconut_match_check_1 is False:  #97 (line in Coconut source)
                            raise _coconut_FunctionMatchError('case(p if callable(p)) = def ((x, y)) => (p(x), y)', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)
                        return (p(x), y)  #97 (line in Coconut source)

                    return _coconut_lambda_0  #96 (line in Coconut source)
                else:  #96 (line in Coconut source)
                    _coconut_match_check_2 = False  #96 (line in Coconut source)

        if not _coconut_match_check_2:  #97 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #97 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #97 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_14  #97 (line in Coconut source)
                if not _coconut_match_kwargs:  #97 (line in Coconut source)
                    _coconut_match_check_2 = True  #97 (line in Coconut source)
            if _coconut_match_check_2:  #97 (line in Coconut source)
                p = _coconut_match_set_name_p  #97 (line in Coconut source)

                raise TypeError(f"first': {type(p).__name__} is not Strong")  #98 (line in Coconut source)



        if _coconut_match_check_2 is False:  #89 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def first_:', _coconut_match_args, _coconut_match_kwargs)  #89 (line in Coconut source)




if TYPE_CHECKING:  #101 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    def second_(p: T.Any) -> T.Any:  #101 (line in Coconut source)
        """
    second' :: Strong p => p a b -> p (c, a) (c, b)
    """  #101 (line in Coconut source)

        _coconut_case_p_8 = p  #106 (line in Coconut source)
        if (defines)(_coconut_case_p_8, "__second__"):  #106 (line in Coconut source)
            return method(_coconut_case_p_8, "__second__")()  #106 (line in Coconut source)
        _coconut_case_p_9 = _coconut_sentinel  #107 (line in Coconut source)
        if (defines)(_coconut_case_p_9, "__first__"):  #107 (line in Coconut source)
            return dimap(_swap, _swap, method(_coconut_case_p_9, "__first__")())  #107 (line in Coconut source)
        _coconut_case_p_10 = _coconut_sentinel  #108 (line in Coconut source)
        if callable(_coconut_case_p_10):  #108 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #109 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
                _coconut_match_check_3 = False  #109 (line in Coconut source)
                if TYPE_CHECKING:  #109 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #109 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #109 (line in Coconut source)
                    x = _coconut_sentinel  #109 (line in Coconut source)
                    y = _coconut_sentinel  #109 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
                if _coconut_match_args_len == 1:  #109 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #109 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_15) == 2):  #109 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15[0]  #109 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_15[1]  #109 (line in Coconut source)
                        if not _coconut_match_kwargs:  #109 (line in Coconut source)
                            _coconut_match_check_3 = True  #109 (line in Coconut source)
                if _coconut_match_check_3:  #109 (line in Coconut source)
                    x = _coconut_match_set_name_x  #109 (line in Coconut source)
                    y = _coconut_match_set_name_y  #109 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #109 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(p if callable(p)) = def ((x, y)) => (x, p(y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #109 (line in Coconut source)
                if _coconut_match_check_3 is False:  #109 (line in Coconut source)
                    raise _coconut_FunctionMatchError('case(p if callable(p)) = def ((x, y)) => (x, p(y))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
                return (x, _coconut_case_p_10(y))  #109 (line in Coconut source)

            return _coconut_lambda_1  #108 (line in Coconut source)
        _coconut_case_p_11 = _coconut_sentinel  #109 (line in Coconut source)
        raise TypeError(f"second': {type(_coconut_case_p_11).__name__} is not Strong")  #110 (line in Coconut source)


else:  #101 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'T.Any', "return": 'T.Any'})  #104 (line in Coconut source)
    def second_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #101 (line in Coconut source)
        """
    second' :: Strong p => p a b -> p (c, a) (c, b)
    """  #101 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #101 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #101 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #101 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #101 (line in Coconut source)
        if not _coconut_match_check_4:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #106 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #106 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_16  #106 (line in Coconut source)
                if not _coconut_match_kwargs:  #106 (line in Coconut source)
                    _coconut_match_check_4 = True  #106 (line in Coconut source)
            if _coconut_match_check_4:  #106 (line in Coconut source)
                p = _coconut_match_set_name_p  #106 (line in Coconut source)
                if (defines)(p, "__second__"):  #106 (line in Coconut source)

                    return _coconut_tail_call_of(method(p, "__second__"))()  #106 (line in Coconut source)
                else:  #106 (line in Coconut source)
                    _coconut_match_check_4 = False  #106 (line in Coconut source)

        if not _coconut_match_check_4:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #107 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #107 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_17  #107 (line in Coconut source)
                if not _coconut_match_kwargs:  #107 (line in Coconut source)
                    _coconut_match_check_4 = True  #107 (line in Coconut source)
            if _coconut_match_check_4:  #107 (line in Coconut source)
                p = _coconut_match_set_name_p  #107 (line in Coconut source)
                if (defines)(p, "__first__"):  #107 (line in Coconut source)

                    return _coconut_tail_call_of(dimap)(_swap, _swap, method(p, "__first__")())  #107 (line in Coconut source)
                else:  #107 (line in Coconut source)
                    _coconut_match_check_4 = False  #107 (line in Coconut source)

        if not _coconut_match_check_4:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #108 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_18  #108 (line in Coconut source)
                if not _coconut_match_kwargs:  #108 (line in Coconut source)
                    _coconut_match_check_4 = True  #108 (line in Coconut source)
            if _coconut_match_check_4:  #108 (line in Coconut source)
                p = _coconut_match_set_name_p  #108 (line in Coconut source)
                if callable(p):  #108 (line in Coconut source)

                    @_coconut_match_params('1 _coconut_match_arg_0')  #109 (line in Coconut source)
                    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
                        _coconut_match_check_3 = False  #109 (line in Coconut source)
                        if TYPE_CHECKING:  #109 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #109 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_sentinel  #109 (line in Coconut source)
                            x = _coconut_sentinel  #109 (line in Coconut source)
                            y = _coconut_sentinel  #109 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #109 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_args[0]  #109 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_15) == 2):  #109 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_15[0]  #109 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_15[1]  #109 (line in Coconut source)
                                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                                    _coconut_match_check_3 = True  #109 (line in Coconut source)
                        if _coconut_match_check_3:  #109 (line in Coconut source)
                            x = _coconut_match_set_name_x  #109 (line in Coconut source)
                            y = _coconut_match_set_name_y  #109 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #109 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(p if callable(p)) = def ((x, y)) => (x, p(y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #109 (line in Coconut source)
                        if _coconut_match_check_3 is False:  #109 (line in Coconut source)
                            raise _coconut_FunctionMatchError('case(p if callable(p)) = def ((x, y)) => (x, p(y))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
                        return (x, p(y))  #109 (line in Coconut source)

                    return _coconut_lambda_1  #108 (line in Coconut source)
                else:  #108 (line in Coconut source)
                    _coconut_match_check_4 = False  #108 (line in Coconut source)

        if not _coconut_match_check_4:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #109 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #109 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_19  #109 (line in Coconut source)
                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                    _coconut_match_check_4 = True  #109 (line in Coconut source)
            if _coconut_match_check_4:  #109 (line in Coconut source)
                p = _coconut_match_set_name_p  #109 (line in Coconut source)

                raise TypeError(f"second': {type(p).__name__} is not Strong")  #110 (line in Coconut source)



        if _coconut_match_check_4 is False:  #101 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def second_:', _coconut_match_args, _coconut_match_kwargs)  #101 (line in Coconut source)




@_coconut_tco  #113 (line in Coconut source)
def uncurry_(p: T.Any) -> T.Any:  #113 (line in Coconut source)
    """
    uncurry' :: Strong p => p a (b -> c) -> p (a, b) c
    """  #116 (line in Coconut source)
    if TYPE_CHECKING:  #117 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #117 (line in Coconut source)
    else:  #117 (line in Coconut source)
        @_coconut_tco  #117 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #117 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #117 (line in Coconut source)
            _coconut_match_check_5 = False  #117 (line in Coconut source)
            if TYPE_CHECKING:  #117 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #117 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #117 (line in Coconut source)
                f = _coconut_sentinel  #117 (line in Coconut source)
                x = _coconut_sentinel  #117 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #117 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #117 (line in Coconut source)
            if _coconut_match_args_len == 1:  #117 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #117 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 2):  #117 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_20[0]  #117 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20[1]  #117 (line in Coconut source)
                    if not _coconut_match_kwargs:  #117 (line in Coconut source)
                        _coconut_match_check_5 = True  #117 (line in Coconut source)
            if _coconut_match_check_5:  #117 (line in Coconut source)
                f = _coconut_match_set_name_f  #117 (line in Coconut source)
                x = _coconut_match_set_name_x  #117 (line in Coconut source)
            if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #117 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'rmap((def ((f, x)) => f(x)), first_(p))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #117 (line in Coconut source)
            if _coconut_match_check_5 is False:  #117 (line in Coconut source)
                raise _coconut_FunctionMatchError('rmap((def ((f, x)) => f(x)), first_(p))', _coconut_match_args, _coconut_match_kwargs)  #117 (line in Coconut source)
            return _coconut_tail_call_of(f)(x)  #117 (line in Coconut source)

    return _coconut_tail_call_of(rmap)((((lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)), first_(p))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncurry_)  #113 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def strong(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], p: T.Any) -> T.Any:  #120 (line in Coconut source)
    """
    strong :: Strong p => (a -> b -> c) -> p a b -> p a c
    -- the output combined with the input: for a function, x => func(x, p(x))
    """  #124 (line in Coconut source)
    if TYPE_CHECKING:  #125 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(func(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #125 (line in Coconut source)
    else:  #125 (line in Coconut source)
        @_coconut_tco  #125 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #125 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)
            _coconut_match_check_6 = False  #125 (line in Coconut source)
            if TYPE_CHECKING:  #125 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #125 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #125 (line in Coconut source)
                x = _coconut_sentinel  #125 (line in Coconut source)
                y = _coconut_sentinel  #125 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #125 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
            if _coconut_match_args_len == 1:  #125 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #125 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 2):  #125 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_21[0]  #125 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_21[1]  #125 (line in Coconut source)
                    if not _coconut_match_kwargs:  #125 (line in Coconut source)
                        _coconut_match_check_6 = True  #125 (line in Coconut source)
            if _coconut_match_check_6:  #125 (line in Coconut source)
                x = _coconut_match_set_name_x  #125 (line in Coconut source)
                y = _coconut_match_set_name_y  #125 (line in Coconut source)
            if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #125 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'dimap(x => (x, x), (def ((x, y)) => func(x, y)), second_(p))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #125 (line in Coconut source)
            if _coconut_match_check_6 is False:  #125 (line in Coconut source)
                raise _coconut_FunctionMatchError('dimap(x => (x, x), (def ((x, y)) => func(x, y)), second_(p))', _coconut_match_args, _coconut_match_kwargs)  #125 (line in Coconut source)
            return _coconut_tail_call_of(func)(x, y)  #125 (line in Coconut source)

    return _coconut_tail_call_of(dimap)(lambda x: (x, x), (((lambda _coconut_lambda_arg_0: ([(func(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)), second_(p))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strong)  #120 (line in Coconut source)


if TYPE_CHECKING:  #128 (line in Coconut source)
    @_coconut_tco  #128 (line in Coconut source)
    def left_(p: T.Any) -> T.Any:  #128 (line in Coconut source)
        """
    left' :: Choice p => p a b -> p (Either a c) (Either b c)
    """  #128 (line in Coconut source)

        _coconut_case_p_12 = p  #133 (line in Coconut source)
        if (defines)(_coconut_case_p_12, "__left__"):  #133 (line in Coconut source)
            return method(_coconut_case_p_12, "__left__")()  #133 (line in Coconut source)
        _coconut_case_p_13 = _coconut_sentinel  #134 (line in Coconut source)
        if (defines)(_coconut_case_p_13, "__right__"):  #134 (line in Coconut source)
            return dimap(  #134 (line in Coconut source)
                _mirror, _mirror, method(_coconut_case_p_13, "__right__")())  #135 (line in Coconut source)
        _coconut_case_p_14 = _coconut_sentinel  #137 (line in Coconut source)
        if callable(_coconut_case_p_14):  #137 (line in Coconut source)
            return lambda e: either(lambda x: Left(_coconut_case_p_14(x)), Right, e)  #137 (line in Coconut source)
        _coconut_case_p_15 = _coconut_sentinel  #138 (line in Coconut source)
        raise TypeError(f"left': {type(_coconut_case_p_15).__name__} is not a Choice")  #139 (line in Coconut source)


else:  #128 (line in Coconut source)
    @_coconut_tco  #128 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'T.Any', "return": 'T.Any'})  #131 (line in Coconut source)
    def left_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #128 (line in Coconut source)
        """
    left' :: Choice p => p a b -> p (Either a c) (Either b c)
    """  #128 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #128 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #128 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #128 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #128 (line in Coconut source)
        if not _coconut_match_check_7:  #133 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #133 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #133 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_22  #133 (line in Coconut source)
                if not _coconut_match_kwargs:  #133 (line in Coconut source)
                    _coconut_match_check_7 = True  #133 (line in Coconut source)
            if _coconut_match_check_7:  #133 (line in Coconut source)
                p = _coconut_match_set_name_p  #133 (line in Coconut source)
                if (defines)(p, "__left__"):  #133 (line in Coconut source)

                    return _coconut_tail_call_of(method(p, "__left__"))()  #133 (line in Coconut source)
                else:  #133 (line in Coconut source)
                    _coconut_match_check_7 = False  #133 (line in Coconut source)

        if not _coconut_match_check_7:  #134 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #134 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #134 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_23  #134 (line in Coconut source)
                if not _coconut_match_kwargs:  #134 (line in Coconut source)
                    _coconut_match_check_7 = True  #134 (line in Coconut source)
            if _coconut_match_check_7:  #134 (line in Coconut source)
                p = _coconut_match_set_name_p  #134 (line in Coconut source)
                if (defines)(p, "__right__"):  #134 (line in Coconut source)

                    return _coconut_tail_call_of(dimap)(  #134 (line in Coconut source)
                        _mirror, _mirror, method(p, "__right__")())  #135 (line in Coconut source)
                else:  #134 (line in Coconut source)
                    _coconut_match_check_7 = False  #134 (line in Coconut source)

        if not _coconut_match_check_7:  #137 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #137 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #137 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #137 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_24  #137 (line in Coconut source)
                if not _coconut_match_kwargs:  #137 (line in Coconut source)
                    _coconut_match_check_7 = True  #137 (line in Coconut source)
            if _coconut_match_check_7:  #137 (line in Coconut source)
                p = _coconut_match_set_name_p  #137 (line in Coconut source)
                if callable(p):  #137 (line in Coconut source)

                    return lambda e: either(lambda x: Left(p(x)), Right, e)  #137 (line in Coconut source)
                else:  #137 (line in Coconut source)
                    _coconut_match_check_7 = False  #137 (line in Coconut source)

        if not _coconut_match_check_7:  #138 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #138 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #138 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_25  #138 (line in Coconut source)
                if not _coconut_match_kwargs:  #138 (line in Coconut source)
                    _coconut_match_check_7 = True  #138 (line in Coconut source)
            if _coconut_match_check_7:  #138 (line in Coconut source)
                p = _coconut_match_set_name_p  #138 (line in Coconut source)

                raise TypeError(f"left': {type(p).__name__} is not a Choice")  #139 (line in Coconut source)



        if _coconut_match_check_7 is False:  #128 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def left_:', _coconut_match_args, _coconut_match_kwargs)  #128 (line in Coconut source)




if TYPE_CHECKING:  #142 (line in Coconut source)
    @_coconut_tco  #142 (line in Coconut source)
    def right_(p: T.Any) -> T.Any:  #142 (line in Coconut source)
        """
    right' :: Choice p => p a b -> p (Either c a) (Either c b)
    """  #142 (line in Coconut source)

        _coconut_case_p_16 = p  #147 (line in Coconut source)
        if (defines)(_coconut_case_p_16, "__right__"):  #147 (line in Coconut source)
            return method(_coconut_case_p_16, "__right__")()  #147 (line in Coconut source)
        _coconut_case_p_17 = _coconut_sentinel  #148 (line in Coconut source)
        if (defines)(_coconut_case_p_17, "__left__"):  #148 (line in Coconut source)
            return dimap(_mirror, _mirror, method(_coconut_case_p_17, "__left__")())  #148 (line in Coconut source)
        _coconut_case_p_18 = _coconut_sentinel  #149 (line in Coconut source)
        if callable(_coconut_case_p_18):  #149 (line in Coconut source)
            return lambda e: either(Left, lambda x: Right(_coconut_case_p_18(x)), e)  #149 (line in Coconut source)
        _coconut_case_p_19 = _coconut_sentinel  #150 (line in Coconut source)
        raise TypeError(f"right': {type(_coconut_case_p_19).__name__} is not a Choice")  #151 (line in Coconut source)


else:  #142 (line in Coconut source)
    @_coconut_tco  #142 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'T.Any', "return": 'T.Any'})  #145 (line in Coconut source)
    def right_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #142 (line in Coconut source)
        """
    right' :: Choice p => p a b -> p (Either c a) (Either c b)
    """  #142 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #142 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #142 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #142 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #142 (line in Coconut source)
        if not _coconut_match_check_8:  #147 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #147 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #147 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_26  #147 (line in Coconut source)
                if not _coconut_match_kwargs:  #147 (line in Coconut source)
                    _coconut_match_check_8 = True  #147 (line in Coconut source)
            if _coconut_match_check_8:  #147 (line in Coconut source)
                p = _coconut_match_set_name_p  #147 (line in Coconut source)
                if (defines)(p, "__right__"):  #147 (line in Coconut source)

                    return _coconut_tail_call_of(method(p, "__right__"))()  #147 (line in Coconut source)
                else:  #147 (line in Coconut source)
                    _coconut_match_check_8 = False  #147 (line in Coconut source)

        if not _coconut_match_check_8:  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #148 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #148 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_27  #148 (line in Coconut source)
                if not _coconut_match_kwargs:  #148 (line in Coconut source)
                    _coconut_match_check_8 = True  #148 (line in Coconut source)
            if _coconut_match_check_8:  #148 (line in Coconut source)
                p = _coconut_match_set_name_p  #148 (line in Coconut source)
                if (defines)(p, "__left__"):  #148 (line in Coconut source)

                    return _coconut_tail_call_of(dimap)(_mirror, _mirror, method(p, "__left__")())  #148 (line in Coconut source)
                else:  #148 (line in Coconut source)
                    _coconut_match_check_8 = False  #148 (line in Coconut source)

        if not _coconut_match_check_8:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #149 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #149 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_28  #149 (line in Coconut source)
                if not _coconut_match_kwargs:  #149 (line in Coconut source)
                    _coconut_match_check_8 = True  #149 (line in Coconut source)
            if _coconut_match_check_8:  #149 (line in Coconut source)
                p = _coconut_match_set_name_p  #149 (line in Coconut source)
                if callable(p):  #149 (line in Coconut source)

                    return lambda e: either(Left, lambda x: Right(p(x)), e)  #149 (line in Coconut source)
                else:  #149 (line in Coconut source)
                    _coconut_match_check_8 = False  #149 (line in Coconut source)

        if not _coconut_match_check_8:  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #150 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #150 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #150 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_29  #150 (line in Coconut source)
                if not _coconut_match_kwargs:  #150 (line in Coconut source)
                    _coconut_match_check_8 = True  #150 (line in Coconut source)
            if _coconut_match_check_8:  #150 (line in Coconut source)
                p = _coconut_match_set_name_p  #150 (line in Coconut source)

                raise TypeError(f"right': {type(p).__name__} is not a Choice")  #151 (line in Coconut source)



        if _coconut_match_check_8 is False:  #142 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def right_:', _coconut_match_args, _coconut_match_kwargs)  #142 (line in Coconut source)




if TYPE_CHECKING:  #154 (line in Coconut source)
    @_coconut_tco  #154 (line in Coconut source)
    def closed(p: T.Any) -> T.Any:  #154 (line in Coconut source)
        """
    closed :: Closed p => p a b -> p (x -> a) (x -> b)
    -- for a function, composition after: g => g ..> p
    """  #154 (line in Coconut source)

        _coconut_case_p_20 = p  #160 (line in Coconut source)
        if (defines)(_coconut_case_p_20, "__closed__"):  #160 (line in Coconut source)
            return method(_coconut_case_p_20, "__closed__")()  #160 (line in Coconut source)
        _coconut_case_p_21 = _coconut_sentinel  #161 (line in Coconut source)
        if callable(_coconut_case_p_21):  #161 (line in Coconut source)
            return lambda g: _coconut_base_compose(g, (_coconut_case_p_21, 0, False))  #161 (line in Coconut source)
        _coconut_case_p_22 = _coconut_sentinel  #162 (line in Coconut source)
        raise TypeError(f"closed: {type(_coconut_case_p_22).__name__} is not Closed")  #163 (line in Coconut source)


else:  #154 (line in Coconut source)
    @_coconut_tco  #154 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'T.Any', "return": 'T.Any'})  #158 (line in Coconut source)
    def closed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #154 (line in Coconut source)
        """
    closed :: Closed p => p a b -> p (x -> a) (x -> b)
    -- for a function, composition after: g => g ..> p
    """  #154 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #154 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #154 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #154 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #154 (line in Coconut source)
        if not _coconut_match_check_9:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #160 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_30  #160 (line in Coconut source)
                if not _coconut_match_kwargs:  #160 (line in Coconut source)
                    _coconut_match_check_9 = True  #160 (line in Coconut source)
            if _coconut_match_check_9:  #160 (line in Coconut source)
                p = _coconut_match_set_name_p  #160 (line in Coconut source)
                if (defines)(p, "__closed__"):  #160 (line in Coconut source)

                    return _coconut_tail_call_of(method(p, "__closed__"))()  #160 (line in Coconut source)
                else:  #160 (line in Coconut source)
                    _coconut_match_check_9 = False  #160 (line in Coconut source)

        if not _coconut_match_check_9:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #161 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #161 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_31  #161 (line in Coconut source)
                if not _coconut_match_kwargs:  #161 (line in Coconut source)
                    _coconut_match_check_9 = True  #161 (line in Coconut source)
            if _coconut_match_check_9:  #161 (line in Coconut source)
                p = _coconut_match_set_name_p  #161 (line in Coconut source)
                if callable(p):  #161 (line in Coconut source)

                    return lambda g: _coconut_base_compose(g, (p, 0, False))  #161 (line in Coconut source)
                else:  #161 (line in Coconut source)
                    _coconut_match_check_9 = False  #161 (line in Coconut source)

        if not _coconut_match_check_9:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #162 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #162 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_32  #162 (line in Coconut source)
                if not _coconut_match_kwargs:  #162 (line in Coconut source)
                    _coconut_match_check_9 = True  #162 (line in Coconut source)
            if _coconut_match_check_9:  #162 (line in Coconut source)
                p = _coconut_match_set_name_p  #162 (line in Coconut source)

                raise TypeError(f"closed: {type(p).__name__} is not Closed")  #163 (line in Coconut source)



        if _coconut_match_check_9 is False:  #154 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def closed:', _coconut_match_args, _coconut_match_kwargs)  #154 (line in Coconut source)




@_coconut_tco  #166 (line in Coconut source)
def curry_(p: T.Any) -> T.Any:  #166 (line in Coconut source)
    """
    curry' :: Closed p => p (a, b) c -> p a (b -> c)
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(dimap)(lambda x: lambda y: (x, y), ident, closed(p))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(curry_)  #166 (line in Coconut source)


if TYPE_CHECKING:  #173 (line in Coconut source)
    @_coconut_tco  #173 (line in Coconut source)
    def map_(p: T.Any) -> T.Any:  #173 (line in Coconut source)
        """
    map' :: Mapping p => p a b -> p (f a) (f b)
    -- p applied inside any Functor: for a function, fmap$(p)
    """  #173 (line in Coconut source)

        _coconut_case_p_23 = p  #179 (line in Coconut source)
        if (defines)(_coconut_case_p_23, "__map__"):  #179 (line in Coconut source)
            return method(_coconut_case_p_23, "__map__")()  #179 (line in Coconut source)
        _coconut_case_p_24 = _coconut_sentinel  #180 (line in Coconut source)
        if (defines)(_coconut_case_p_24, "__roam__"):  #180 (line in Coconut source)
            return method(_coconut_case_p_24, "__roam__")(lambda func: _coconut_partial(fmap, func))  #180 (line in Coconut source)
        _coconut_case_p_25 = _coconut_sentinel  #181 (line in Coconut source)
        if callable(_coconut_case_p_25):  #181 (line in Coconut source)
            return _coconut_partial(fmap, _coconut_case_p_25)  #181 (line in Coconut source)
        _coconut_case_p_26 = _coconut_sentinel  #182 (line in Coconut source)
        raise TypeError(f"map': {type(_coconut_case_p_26).__name__} is not a Mapping")  #183 (line in Coconut source)


else:  #173 (line in Coconut source)
    @_coconut_tco  #173 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'T.Any', "return": 'T.Any'})  #177 (line in Coconut source)
    def map_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #173 (line in Coconut source)
        """
    map' :: Mapping p => p a b -> p (f a) (f b)
    -- p applied inside any Functor: for a function, fmap$(p)
    """  #173 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #173 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #173 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #173 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #173 (line in Coconut source)
        if not _coconut_match_check_10:  #179 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #179 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #179 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #179 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_33  #179 (line in Coconut source)
                if not _coconut_match_kwargs:  #179 (line in Coconut source)
                    _coconut_match_check_10 = True  #179 (line in Coconut source)
            if _coconut_match_check_10:  #179 (line in Coconut source)
                p = _coconut_match_set_name_p  #179 (line in Coconut source)
                if (defines)(p, "__map__"):  #179 (line in Coconut source)

                    return _coconut_tail_call_of(method(p, "__map__"))()  #179 (line in Coconut source)
                else:  #179 (line in Coconut source)
                    _coconut_match_check_10 = False  #179 (line in Coconut source)

        if not _coconut_match_check_10:  #180 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #180 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #180 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_34  #180 (line in Coconut source)
                if not _coconut_match_kwargs:  #180 (line in Coconut source)
                    _coconut_match_check_10 = True  #180 (line in Coconut source)
            if _coconut_match_check_10:  #180 (line in Coconut source)
                p = _coconut_match_set_name_p  #180 (line in Coconut source)
                if (defines)(p, "__roam__"):  #180 (line in Coconut source)

                    return _coconut_tail_call_of(method(p, "__roam__"))(lambda func: _coconut_partial(fmap, func))  #180 (line in Coconut source)
                else:  #180 (line in Coconut source)
                    _coconut_match_check_10 = False  #180 (line in Coconut source)

        if not _coconut_match_check_10:  #181 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #181 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #181 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #181 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_35  #181 (line in Coconut source)
                if not _coconut_match_kwargs:  #181 (line in Coconut source)
                    _coconut_match_check_10 = True  #181 (line in Coconut source)
            if _coconut_match_check_10:  #181 (line in Coconut source)
                p = _coconut_match_set_name_p  #181 (line in Coconut source)
                if callable(p):  #181 (line in Coconut source)

                    return _coconut_partial(fmap, p)  #181 (line in Coconut source)
                else:  #181 (line in Coconut source)
                    _coconut_match_check_10 = False  #181 (line in Coconut source)

        if not _coconut_match_check_10:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #182 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #182 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_36  #182 (line in Coconut source)
                if not _coconut_match_kwargs:  #182 (line in Coconut source)
                    _coconut_match_check_10 = True  #182 (line in Coconut source)
            if _coconut_match_check_10:  #182 (line in Coconut source)
                p = _coconut_match_set_name_p  #182 (line in Coconut source)

                raise TypeError(f"map': {type(p).__name__} is not a Mapping")  #183 (line in Coconut source)



        if _coconut_match_check_10 is False:  #173 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def map_:', _coconut_match_args, _coconut_match_kwargs)  #173 (line in Coconut source)




if TYPE_CHECKING:  #186 (line in Coconut source)
    @_coconut_tco  #186 (line in Coconut source)
    def roam(setter: T.Any, p: T.Any) -> T.Any:  #186 (line in Coconut source)
        """
    roam :: Mapping p => ((a -> b) -> s -> t) -> p a b -> p s t
    -- p applied at every target of a setter, such as fmap or Control.Lens's over(l)
    """  #186 (line in Coconut source)

        _coconut_case_setter_0 = setter  #192 (line in Coconut source)
        _coconut_case_p_27 = p  #192 (line in Coconut source)
        if (defines)(_coconut_case_p_27, "__roam__"):  #192 (line in Coconut source)
            return method(_coconut_case_p_27, "__roam__")(_coconut_case_setter_0)  #192 (line in Coconut source)
        _coconut_case_p_28 = _coconut_sentinel  #193 (line in Coconut source)
        _coconut_case_setter_1 = setter  #193 (line in Coconut source)
        if (defines)(_coconut_case_p_28, "__map__"):  #193 (line in Coconut source)
            return dimap(  #193 (line in Coconut source)
                lambda s: _Bar(lambda func: _coconut_case_setter_1(func)(s)), _lent, map_(_coconut_case_p_28))  #194 (line in Coconut source)
        _coconut_case_p_29 = _coconut_sentinel  #196 (line in Coconut source)
        _coconut_case_setter_2 = setter  #196 (line in Coconut source)
        if callable(_coconut_case_p_29):  #196 (line in Coconut source)
            return _coconut_case_setter_2(_coconut_case_p_29)  #196 (line in Coconut source)
        _coconut_case_p_30 = _coconut_sentinel  #197 (line in Coconut source)
        raise TypeError(f"roam: {type(_coconut_case_p_30).__name__} is not a Mapping")  #198 (line in Coconut source)


else:  #186 (line in Coconut source)
    @_coconut_tco  #186 (line in Coconut source)
    @_coconut_match_params('0 setter, p', {"setter": 'T.Any', "p": 'T.Any', "return": 'T.Any'})  #190 (line in Coconut source)
    def roam(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #186 (line in Coconut source)
        """
    roam :: Mapping p => ((a -> b) -> s -> t) -> p a b -> p s t
    -- p applied at every target of a setter, such as fmap or Control.Lens's over(l)
    """  #186 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #186 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #186 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #186 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #186 (line in Coconut source)
        if not _coconut_match_check_11:  #192 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #192 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("setter" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #192 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("setter")  #192 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #192 (line in Coconut source)
                _coconut_match_set_name_setter = _coconut_match_temp_37  #192 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_38  #192 (line in Coconut source)
                if not _coconut_match_kwargs:  #192 (line in Coconut source)
                    _coconut_match_check_11 = True  #192 (line in Coconut source)
            if _coconut_match_check_11:  #192 (line in Coconut source)
                setter = _coconut_match_set_name_setter  #192 (line in Coconut source)
                p = _coconut_match_set_name_p  #192 (line in Coconut source)
                if (defines)(p, "__roam__"):  #192 (line in Coconut source)

                    return _coconut_tail_call_of(method(p, "__roam__"))(setter)  #192 (line in Coconut source)
                else:  #192 (line in Coconut source)
                    _coconut_match_check_11 = False  #192 (line in Coconut source)

        if not _coconut_match_check_11:  #193 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #193 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("setter" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #193 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("setter")  #193 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #193 (line in Coconut source)
                _coconut_match_set_name_setter = _coconut_match_temp_39  #193 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_40  #193 (line in Coconut source)
                if not _coconut_match_kwargs:  #193 (line in Coconut source)
                    _coconut_match_check_11 = True  #193 (line in Coconut source)
            if _coconut_match_check_11:  #193 (line in Coconut source)
                setter = _coconut_match_set_name_setter  #193 (line in Coconut source)
                p = _coconut_match_set_name_p  #193 (line in Coconut source)
                if (defines)(p, "__map__"):  #193 (line in Coconut source)

                    return _coconut_tail_call_of(dimap)(  #193 (line in Coconut source)
                        lambda s: _Bar(lambda func: setter(func)(s)), _lent, map_(p))  #194 (line in Coconut source)
                else:  #193 (line in Coconut source)
                    _coconut_match_check_11 = False  #193 (line in Coconut source)

        if not _coconut_match_check_11:  #196 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #196 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("setter" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #196 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("setter")  #196 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #196 (line in Coconut source)
                _coconut_match_set_name_setter = _coconut_match_temp_41  #196 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_42  #196 (line in Coconut source)
                if not _coconut_match_kwargs:  #196 (line in Coconut source)
                    _coconut_match_check_11 = True  #196 (line in Coconut source)
            if _coconut_match_check_11:  #196 (line in Coconut source)
                setter = _coconut_match_set_name_setter  #196 (line in Coconut source)
                p = _coconut_match_set_name_p  #196 (line in Coconut source)
                if callable(p):  #196 (line in Coconut source)

                    return _coconut_tail_call_of(setter)(p)  #196 (line in Coconut source)
                else:  #196 (line in Coconut source)
                    _coconut_match_check_11 = False  #196 (line in Coconut source)

        if not _coconut_match_check_11:  #197 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #197 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #197 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #197 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_43  #197 (line in Coconut source)
                if not _coconut_match_kwargs:  #197 (line in Coconut source)
                    _coconut_match_check_11 = True  #197 (line in Coconut source)
            if _coconut_match_check_11:  #197 (line in Coconut source)
                p = _coconut_match_set_name_p  #197 (line in Coconut source)

                raise TypeError(f"roam: {type(p).__name__} is not a Mapping")  #198 (line in Coconut source)



        if _coconut_match_check_11 is False:  #186 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def roam:', _coconut_match_args, _coconut_match_kwargs)  #186 (line in Coconut source)




class _Bar(_coconut.typing.NamedTuple("_Bar", [("runBar", '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]')])):  #201 (line in Coconut source)
    """newtype Bar t b a = Bar {runBar :: (a -> b) -> t}, a Functor of what a setter sets"""  #202 (line in Coconut source)

    __slots__ = ()  #201 (line in Coconut source)
    _coconut_is_data = True  #201 (line in Coconut source)
    __match_args__ = ('runBar',)  #201 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #201 (line in Coconut source)
    def __eq__(self, other):  #201 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #201 (line in Coconut source)
    def __hash__(self):  #201 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #201 (line in Coconut source)
    if not TYPE_CHECKING:  #201 (line in Coconut source)
        runBar: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]  #201 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #201 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #201 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #201 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #201 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #201 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runBar,) = _coconut.data_field_getters(1)  #201 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #201 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> _Bar:  #204 (line in Coconut source)
        return _Bar(lambda k: self.runBar(_coconut_base_compose(func, (k, 0, False))))  #204 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runBar',))  #204 (line in Coconut source)

@_coconut_tco  #207 (line in Coconut source)
def _lent(bar: _Bar) -> T.Any:  #207 (line in Coconut source)
    return _coconut_tail_call_of(bar.runBar)(ident)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lent)  #207 (line in Coconut source)


if TYPE_CHECKING:  #210 (line in Coconut source)
    @_coconut_tco  #210 (line in Coconut source)
    def unfirst(p: T.Any) -> T.Any:  #210 (line in Coconut source)
        """
    unfirst :: Costrong p => p (a, d) (b, d) -> p a b
    -- feeds the second output back in as the second input, as a thunk (see
    --  Control.Arrow's loop, which this is for functions and arrows)
    """  #210 (line in Coconut source)

        _coconut_case_p_31 = p  #217 (line in Coconut source)
        if (defines)(_coconut_case_p_31, "__unfirst__"):  #217 (line in Coconut source)
            return method(_coconut_case_p_31, "__unfirst__")()  #217 (line in Coconut source)
        _coconut_case_p_32 = _coconut_sentinel  #218 (line in Coconut source)
        if (defines)(_coconut_case_p_32, "__unsecond__"):  #218 (line in Coconut source)
            return method(  #218 (line in Coconut source)
                dimap(_swap, _swap, _coconut_case_p_32), "__unsecond__"  #219 (line in Coconut source)
                )()  #220 (line in Coconut source)
        _coconut_case_p_33 = _coconut_sentinel  #221 (line in Coconut source)
        if (defines)(_coconut_case_p_33, "__loop__") or not (defines)(_coconut_case_p_33, "__dimap__") and callable(_coconut_case_p_33):  #222 (line in Coconut source)
            return loop(_coconut_case_p_33)  #223 (line in Coconut source)
        _coconut_case_p_34 = _coconut_sentinel  #224 (line in Coconut source)
        raise TypeError(f"unfirst: {type(_coconut_case_p_34).__name__} is not Costrong")  #225 (line in Coconut source)


else:  #210 (line in Coconut source)
    @_coconut_tco  #210 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'T.Any', "return": 'T.Any'})  #215 (line in Coconut source)
    def unfirst(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #210 (line in Coconut source)
        """
    unfirst :: Costrong p => p (a, d) (b, d) -> p a b
    -- feeds the second output back in as the second input, as a thunk (see
    --  Control.Arrow's loop, which this is for functions and arrows)
    """  #210 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #210 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #210 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #210 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #210 (line in Coconut source)
        if not _coconut_match_check_12:  #217 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #217 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #217 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #217 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_44  #217 (line in Coconut source)
                if not _coconut_match_kwargs:  #217 (line in Coconut source)
                    _coconut_match_check_12 = True  #217 (line in Coconut source)
            if _coconut_match_check_12:  #217 (line in Coconut source)
                p = _coconut_match_set_name_p  #217 (line in Coconut source)
                if (defines)(p, "__unfirst__"):  #217 (line in Coconut source)

                    return _coconut_tail_call_of(method(p, "__unfirst__"))()  #217 (line in Coconut source)
                else:  #217 (line in Coconut source)
                    _coconut_match_check_12 = False  #217 (line in Coconut source)

        if not _coconut_match_check_12:  #218 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #218 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #218 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #218 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_45  #218 (line in Coconut source)
                if not _coconut_match_kwargs:  #218 (line in Coconut source)
                    _coconut_match_check_12 = True  #218 (line in Coconut source)
            if _coconut_match_check_12:  #218 (line in Coconut source)
                p = _coconut_match_set_name_p  #218 (line in Coconut source)
                if (defines)(p, "__unsecond__"):  #218 (line in Coconut source)

                    return _coconut_tail_call_of(method(  #218 (line in Coconut source)
                        dimap(_swap, _swap, p), "__unsecond__"))()  #219 (line in Coconut source)
                else:  #218 (line in Coconut source)
                    _coconut_match_check_12 = False  #218 (line in Coconut source)

        if not _coconut_match_check_12:  #221 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #221 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #221 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #221 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_46  #221 (line in Coconut source)
                if not _coconut_match_kwargs:  #221 (line in Coconut source)
                    _coconut_match_check_12 = True  #221 (line in Coconut source)
            if _coconut_match_check_12:  #221 (line in Coconut source)
                p = _coconut_match_set_name_p  #221 (line in Coconut source)
                if (defines)(p, "__loop__") or not (defines)(p, "__dimap__") and callable(p):  #222 (line in Coconut source)

                    return _coconut_tail_call_of(loop)(p)  #223 (line in Coconut source)
                else:  #222 (line in Coconut source)
                    _coconut_match_check_12 = False  #221 (line in Coconut source)

        if not _coconut_match_check_12:  #224 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #224 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #224 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #224 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_47  #224 (line in Coconut source)
                if not _coconut_match_kwargs:  #224 (line in Coconut source)
                    _coconut_match_check_12 = True  #224 (line in Coconut source)
            if _coconut_match_check_12:  #224 (line in Coconut source)
                p = _coconut_match_set_name_p  #224 (line in Coconut source)

                raise TypeError(f"unfirst: {type(p).__name__} is not Costrong")  #225 (line in Coconut source)



        if _coconut_match_check_12 is False:  #210 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def unfirst:', _coconut_match_args, _coconut_match_kwargs)  #210 (line in Coconut source)




if TYPE_CHECKING:  #228 (line in Coconut source)
    @_coconut_tco  #228 (line in Coconut source)
    def unsecond(p: T.Any) -> T.Any:  #228 (line in Coconut source)
        """
    unsecond :: Costrong p => p (d, a) (d, b) -> p a b
    -- feeds the first output back in as the first input
    """  #228 (line in Coconut source)

        _coconut_case_p_35 = p  #234 (line in Coconut source)
        if (defines)(_coconut_case_p_35, "__unsecond__"):  #234 (line in Coconut source)
            return method(_coconut_case_p_35, "__unsecond__")()  #234 (line in Coconut source)
        _coconut_case_p_36 = _coconut_sentinel  #235 (line in Coconut source)
        return unfirst(dimap(_swap, _swap, _coconut_case_p_36))  #235 (line in Coconut source)


else:  #228 (line in Coconut source)
    @_coconut_tco  #228 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'T.Any', "return": 'T.Any'})  #232 (line in Coconut source)
    def unsecond(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #228 (line in Coconut source)
        """
    unsecond :: Costrong p => p (d, a) (d, b) -> p a b
    -- feeds the first output back in as the first input
    """  #228 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #228 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #228 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #228 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #228 (line in Coconut source)
        if not _coconut_match_check_13:  #234 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #234 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #234 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #234 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_48  #234 (line in Coconut source)
                if not _coconut_match_kwargs:  #234 (line in Coconut source)
                    _coconut_match_check_13 = True  #234 (line in Coconut source)
            if _coconut_match_check_13:  #234 (line in Coconut source)
                p = _coconut_match_set_name_p  #234 (line in Coconut source)
                if (defines)(p, "__unsecond__"):  #234 (line in Coconut source)

                    return _coconut_tail_call_of(method(p, "__unsecond__"))()  #234 (line in Coconut source)
                else:  #234 (line in Coconut source)
                    _coconut_match_check_13 = False  #234 (line in Coconut source)

        if not _coconut_match_check_13:  #235 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #235 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #235 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #235 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_49  #235 (line in Coconut source)
                if not _coconut_match_kwargs:  #235 (line in Coconut source)
                    _coconut_match_check_13 = True  #235 (line in Coconut source)
            if _coconut_match_check_13:  #235 (line in Coconut source)
                p = _coconut_match_set_name_p  #235 (line in Coconut source)

                return _coconut_tail_call_of(unfirst)(dimap(_swap, _swap, p))  #235 (line in Coconut source)



        if _coconut_match_check_13 is False:  #228 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def unsecond:', _coconut_match_args, _coconut_match_kwargs)  #228 (line in Coconut source)




if TYPE_CHECKING:  #238 (line in Coconut source)
    @_coconut_tco  #238 (line in Coconut source)
    def unleft(p: T.Any) -> T.Any:  #238 (line in Coconut source)
        """
    unleft :: Cochoice p => p (Either a d) (Either b d) -> p a b
    -- goes around again for as long as the output is a Right
    """  #238 (line in Coconut source)

        _coconut_case_p_37 = p  #244 (line in Coconut source)
        if (defines)(_coconut_case_p_37, "__unleft__"):  #244 (line in Coconut source)
            return method(_coconut_case_p_37, "__unleft__")()  #244 (line in Coconut source)
        _coconut_case_p_38 = _coconut_sentinel  #245 (line in Coconut source)
        if (defines)(_coconut_case_p_38, "__unright__"):  #245 (line in Coconut source)
            return method(  #245 (line in Coconut source)
                dimap(_mirror, _mirror, _coconut_case_p_38), "__unright__"  #246 (line in Coconut source)
                )()  #247 (line in Coconut source)
        _coconut_case_p_39 = _coconut_sentinel  # type: ignore  #248 (line in Coconut source)
        if not (defines)(_coconut_case_p_39, "__dimap__") and callable(_coconut_case_p_39):  # type: ignore  #248 (line in Coconut source)
            return _coconut_base_compose(Left, (_coconut_partial(_until_left, _coconut_case_p_39), 0, False))  # type: ignore  #248 (line in Coconut source)
        _coconut_case_p_40 = _coconut_sentinel  #249 (line in Coconut source)
        raise TypeError(f"unleft: {type(_coconut_case_p_40).__name__} is not a Cochoice")  #250 (line in Coconut source)


else:  #238 (line in Coconut source)
    @_coconut_tco  #238 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'T.Any', "return": 'T.Any'})  #242 (line in Coconut source)
    def unleft(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #238 (line in Coconut source)
        """
    unleft :: Cochoice p => p (Either a d) (Either b d) -> p a b
    -- goes around again for as long as the output is a Right
    """  #238 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #238 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #238 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #238 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #238 (line in Coconut source)
        if not _coconut_match_check_14:  #244 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #244 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #244 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #244 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_50  #244 (line in Coconut source)
                if not _coconut_match_kwargs:  #244 (line in Coconut source)
                    _coconut_match_check_14 = True  #244 (line in Coconut source)
            if _coconut_match_check_14:  #244 (line in Coconut source)
                p = _coconut_match_set_name_p  #244 (line in Coconut source)
                if (defines)(p, "__unleft__"):  #244 (line in Coconut source)

                    return _coconut_tail_call_of(method(p, "__unleft__"))()  #244 (line in Coconut source)
                else:  #244 (line in Coconut source)
                    _coconut_match_check_14 = False  #244 (line in Coconut source)

        if not _coconut_match_check_14:  #245 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #245 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #245 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #245 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_51  #245 (line in Coconut source)
                if not _coconut_match_kwargs:  #245 (line in Coconut source)
                    _coconut_match_check_14 = True  #245 (line in Coconut source)
            if _coconut_match_check_14:  #245 (line in Coconut source)
                p = _coconut_match_set_name_p  #245 (line in Coconut source)
                if (defines)(p, "__unright__"):  #245 (line in Coconut source)

                    return _coconut_tail_call_of(method(  #245 (line in Coconut source)
                        dimap(_mirror, _mirror, p), "__unright__"))()  #246 (line in Coconut source)
                else:  #245 (line in Coconut source)
                    _coconut_match_check_14 = False  #245 (line in Coconut source)

        if not _coconut_match_check_14:  # type: ignore  #248 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #248 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  # type: ignore  #248 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  # type: ignore  #248 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_52  # type: ignore  #248 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #248 (line in Coconut source)
                    _coconut_match_check_14 = True  # type: ignore  #248 (line in Coconut source)
            if _coconut_match_check_14:  # type: ignore  #248 (line in Coconut source)
                p = _coconut_match_set_name_p  # type: ignore  #248 (line in Coconut source)
                if not (defines)(p, "__dimap__") and callable(p):  # type: ignore  #248 (line in Coconut source)

                    return _coconut_base_compose(Left, (_coconut_partial(_until_left, p), 0, False))  # type: ignore  #248 (line in Coconut source)
                else:  # type: ignore  #248 (line in Coconut source)
                    _coconut_match_check_14 = False  # type: ignore  #248 (line in Coconut source)

        if not _coconut_match_check_14:  #249 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #249 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #249 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #249 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_53  #249 (line in Coconut source)
                if not _coconut_match_kwargs:  #249 (line in Coconut source)
                    _coconut_match_check_14 = True  #249 (line in Coconut source)
            if _coconut_match_check_14:  #249 (line in Coconut source)
                p = _coconut_match_set_name_p  #249 (line in Coconut source)

                raise TypeError(f"unleft: {type(p).__name__} is not a Cochoice")  #250 (line in Coconut source)



        if _coconut_match_check_14 is False:  #238 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def unleft:', _coconut_match_args, _coconut_match_kwargs)  #238 (line in Coconut source)




@_coconut_tco  #253 (line in Coconut source)
def _until_left(p: _coconut.typing.Callable[[T.Any], Either], x: T.Any, wrap: _coconut.typing.Callable[[T.Any], T.Any]=ident) -> T.Any:  #253 (line in Coconut source)
    while True:  #253 (line in Coconut source)
        result = p(x)  #254 (line in Coconut source)
        if (isinstance)(result, Left):  #255 (line in Coconut source)
            return result.x  #256 (line in Coconut source)
        try:  #257 (line in Coconut source)
            _coconut_tre_check_0 = _until_left is _coconut_recursive_func_0  #257 (line in Coconut source)
        except _coconut.NameError:  #257 (line in Coconut source)
            _coconut_tre_check_0 = False  #257 (line in Coconut source)
        if _coconut_tre_check_0:  #257 (line in Coconut source)
            (p, x, wrap,) = (p, (asTypeOf)(wrap(result), x), wrap,)  #257 (line in Coconut source)
            continue  #257 (line in Coconut source)
        else:  #257 (line in Coconut source)
            return _coconut_tail_call_of(_until_left)(p, (asTypeOf)(wrap(result), x), wrap)  #257 (line in Coconut source)
        return None  #253 (line in Coconut source)


_coconut_recursive_func_0 = _until_left  #253 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_until_left)  #253 (line in Coconut source)


if TYPE_CHECKING:  #260 (line in Coconut source)
    @_coconut_tco  #260 (line in Coconut source)
    def unright(p: T.Any) -> T.Any:  #260 (line in Coconut source)
        """
    unright :: Cochoice p => p (Either d a) (Either d b) -> p a b
    -- goes around again for as long as the output is a Left
    """  #260 (line in Coconut source)

        _coconut_case_p_41 = p  #266 (line in Coconut source)
        if (defines)(_coconut_case_p_41, "__unright__"):  #266 (line in Coconut source)
            return method(_coconut_case_p_41, "__unright__")()  #266 (line in Coconut source)
        _coconut_case_p_42 = _coconut_sentinel  #267 (line in Coconut source)
        return unleft(dimap(_mirror, _mirror, _coconut_case_p_42))  #267 (line in Coconut source)


else:  #260 (line in Coconut source)
    @_coconut_tco  #260 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'T.Any', "return": 'T.Any'})  #264 (line in Coconut source)
    def unright(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #260 (line in Coconut source)
        """
    unright :: Cochoice p => p (Either d a) (Either d b) -> p a b
    -- goes around again for as long as the output is a Left
    """  #260 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #260 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #260 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #260 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #260 (line in Coconut source)
        if not _coconut_match_check_15:  #266 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #266 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #266 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #266 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_54  #266 (line in Coconut source)
                if not _coconut_match_kwargs:  #266 (line in Coconut source)
                    _coconut_match_check_15 = True  #266 (line in Coconut source)
            if _coconut_match_check_15:  #266 (line in Coconut source)
                p = _coconut_match_set_name_p  #266 (line in Coconut source)
                if (defines)(p, "__unright__"):  #266 (line in Coconut source)

                    return _coconut_tail_call_of(method(p, "__unright__"))()  #266 (line in Coconut source)
                else:  #266 (line in Coconut source)
                    _coconut_match_check_15 = False  #266 (line in Coconut source)

        if not _coconut_match_check_15:  #267 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #267 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #267 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #267 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_55  #267 (line in Coconut source)
                if not _coconut_match_kwargs:  #267 (line in Coconut source)
                    _coconut_match_check_15 = True  #267 (line in Coconut source)
            if _coconut_match_check_15:  #267 (line in Coconut source)
                p = _coconut_match_set_name_p  #267 (line in Coconut source)

                return _coconut_tail_call_of(unleft)(dimap(_mirror, _mirror, p))  #267 (line in Coconut source)



        if _coconut_match_check_15 is False:  #260 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def unright:', _coconut_match_args, _coconut_match_kwargs)  #260 (line in Coconut source)




if TYPE_CHECKING:  #270 (line in Coconut source)
    _Traversal = _coconut.TypeAliasType("_Traversal", '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], _coconut.typing.Callable[[T.Any], T.Any]]')  # type: _coconut.typing.TypeAlias  #270 (line in Coconut source)
else:  #270 (line in Coconut source)
    _Traversal = _coconut_type_alias('_Traversal', '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], _coconut.typing.Callable[[T.Any], T.Any]]', _coconut.globals())  #270 (line in Coconut source)



if TYPE_CHECKING:  #273 (line in Coconut source)
    @_coconut_tco  #273 (line in Coconut source)
    def wander(trav: _Traversal, p: T.Any) -> T.Any:  #273 (line in Coconut source)
        """
    wander :: Traversing p => (forall f. Applicative f => (a -> f b) -> s -> f t) -> p a b -> p s t
    -- p applied at every target of a van Laarhoven traversal, such as
    --  Control.Lens's traversed, both, or _1 (for functions, Star, and Forget)
    """  #273 (line in Coconut source)

        _coconut_case_p_43 = p  #280 (line in Coconut source)
        if (defines)(_coconut_case_p_43, "__wander__"):  #280 (line in Coconut source)
            return method(_coconut_case_p_43, "__wander__")(trav)  #280 (line in Coconut source)
        _coconut_case_p_44 = _coconut_sentinel  #281 (line in Coconut source)
        if callable(_coconut_case_p_44):  #281 (line in Coconut source)
            return lambda s: ((asTypeOf)(trav(_coconut_base_compose(_coconut_case_p_44, (Identity, 0, False)))(s), Identity(None))  #282 (line in Coconut source)
                ).runIdentity  #283 (line in Coconut source)
        _coconut_case_p_45 = _coconut_sentinel  #284 (line in Coconut source)
        raise TypeError(f"wander: {type(_coconut_case_p_45).__name__} is not Traversing")  #285 (line in Coconut source)


else:  #273 (line in Coconut source)
    @_coconut_tco  #273 (line in Coconut source)
    @_coconut_match_params('0 trav, p', {"trav": '_Traversal', "p": 'T.Any', "return": 'T.Any'})  #278 (line in Coconut source)
    def wander(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #273 (line in Coconut source)
        """
    wander :: Traversing p => (forall f. Applicative f => (a -> f b) -> s -> f t) -> p a b -> p s t
    -- p applied at every target of a van Laarhoven traversal, such as
    --  Control.Lens's traversed, both, or _1 (for functions, Star, and Forget)
    """  #273 (line in Coconut source)

        _coconut_match_check_16 = False  # type: _coconut.bool  #273 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #273 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #273 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #273 (line in Coconut source)
        if not _coconut_match_check_16:  #280 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #280 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("trav" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #280 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("trav")  #280 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #280 (line in Coconut source)
                _coconut_match_set_name_trav = _coconut_match_temp_56  #280 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_57  #280 (line in Coconut source)
                if not _coconut_match_kwargs:  #280 (line in Coconut source)
                    _coconut_match_check_16 = True  #280 (line in Coconut source)
            if _coconut_match_check_16:  #280 (line in Coconut source)
                trav = _coconut_match_set_name_trav  #280 (line in Coconut source)
                p = _coconut_match_set_name_p  #280 (line in Coconut source)
                if (defines)(p, "__wander__"):  #280 (line in Coconut source)

                    return _coconut_tail_call_of(method(p, "__wander__"))(trav)  #280 (line in Coconut source)
                else:  #280 (line in Coconut source)
                    _coconut_match_check_16 = False  #280 (line in Coconut source)

        if not _coconut_match_check_16:  #281 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #281 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("trav" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #281 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("trav")  #281 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #281 (line in Coconut source)
                _coconut_match_set_name_trav = _coconut_match_temp_58  #281 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_59  #281 (line in Coconut source)
                if not _coconut_match_kwargs:  #281 (line in Coconut source)
                    _coconut_match_check_16 = True  #281 (line in Coconut source)
            if _coconut_match_check_16:  #281 (line in Coconut source)
                trav = _coconut_match_set_name_trav  #281 (line in Coconut source)
                p = _coconut_match_set_name_p  #281 (line in Coconut source)
                if callable(p):  #281 (line in Coconut source)

                    return lambda s: ((asTypeOf)(trav(_coconut_base_compose(p, (Identity, 0, False)))(s), Identity(None))  #282 (line in Coconut source)
                        ).runIdentity  #283 (line in Coconut source)
                else:  #281 (line in Coconut source)
                    _coconut_match_check_16 = False  #281 (line in Coconut source)

        if not _coconut_match_check_16:  #284 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #284 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #284 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #284 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_60  #284 (line in Coconut source)
                if not _coconut_match_kwargs:  #284 (line in Coconut source)
                    _coconut_match_check_16 = True  #284 (line in Coconut source)
            if _coconut_match_check_16:  #284 (line in Coconut source)
                p = _coconut_match_set_name_p  #284 (line in Coconut source)

                raise TypeError(f"wander: {type(p).__name__} is not Traversing")  #285 (line in Coconut source)



        if _coconut_match_check_16 is False:  #273 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def wander:', _coconut_match_args, _coconut_match_kwargs)  #273 (line in Coconut source)




@_coconut_tco  #288 (line in Coconut source)
def traverseP(p: T.Any) -> T.Any:  #288 (line in Coconut source)
    """
    traverse' :: (Traversing p, Traversable f) => p a b -> p (f a) (f b)
    -- p applied at every element of a Traversable
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(wander)(lambda k: _coconut_partial(traverse, k), p)  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseP)  #288 (line in Coconut source)


class Star(_coconut.typing.NamedTuple("Star", [("runStar", '_coconut.typing.Callable[[T.Any], T.Any]')]), Wrapper, Monadic[T.Any]):  #296 (line in Coconut source)
    """
    newtype Star f d c = Star {runStar :: d -> f c}
    -- a Kleisli arrow as a profunctor: its outputs are in a Functor, and it's
    --  an Applicative, an Alternative, or a Monad in c if f is, and a
    --  Category if f is a Monad
    """  #302 (line in Coconut source)

    __slots__ = ()  #296 (line in Coconut source)
    _coconut_is_data = True  #296 (line in Coconut source)
    __match_args__ = ('runStar',)  #296 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #296 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #296 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #296 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #296 (line in Coconut source)
    def __eq__(self, other):  #296 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #296 (line in Coconut source)
    def __hash__(self):  #296 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #296 (line in Coconut source)
    if not TYPE_CHECKING:  #296 (line in Coconut source)
        runStar: _coconut.typing.Callable[[T.Any], T.Any]  #296 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #296 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #296 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #296 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #296 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #296 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runStar,) = _coconut.data_field_getters(1)  #296 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #296 (line in Coconut source)

    def __dimap__(  #304 (line in Coconut source)
        self,  #305 (line in Coconut source)
        f: _coconut.typing.Callable[[T.Any], T.Any],  #306 (line in Coconut source)
        g: _coconut.typing.Callable[[T.Any], T.Any]) -> Star:  #307 (line in Coconut source)
        return Star(_coconut_base_compose(f, (self.runStar, 0, False), (_coconut_partial(fmap, g), 0, False)))  #308 (line in Coconut source)


    def __fmap__(self, g: _coconut.typing.Callable[[T.Any], T.Any]) -> Star:  #310 (line in Coconut source)
        return Star(_coconut_base_compose(self.runStar, (_coconut_partial(fmap, g), 0, False)))  #310 (line in Coconut source)


    def __first__(self) -> Star:  #312 (line in Coconut source)
        if TYPE_CHECKING:  #312 (line in Coconut source)
            _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(fmap(lambda b: (b, y), self.runStar(x))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #312 (line in Coconut source)
        else:  #312 (line in Coconut source)
            @_coconut_tco  #312 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #312 (line in Coconut source)
            def _coconut_lambda_4(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #312 (line in Coconut source)
                _coconut_match_check_17 = False  #312 (line in Coconut source)
                if TYPE_CHECKING:  #312 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #312 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #312 (line in Coconut source)
                    x = _coconut_sentinel  #312 (line in Coconut source)
                    y = _coconut_sentinel  #312 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #312 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #312 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #312 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #312 (line in Coconut source)
                if _coconut_match_args_len == 1:  #312 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[0]  #312 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list) or _coconut.isinstance(_coconut_match_temp_61, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_61) == 2):  #312 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_61[0]  #312 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_61[1]  #312 (line in Coconut source)
                        if not _coconut_match_kwargs:  #312 (line in Coconut source)
                            _coconut_match_check_17 = True  #312 (line in Coconut source)
                if _coconut_match_check_17:  #312 (line in Coconut source)
                    x = _coconut_match_set_name_x  #312 (line in Coconut source)
                    y = _coconut_match_set_name_y  #312 (line in Coconut source)
                if _coconut_match_check_17 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_61, _coconut.str_like_types)):  #312 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def __first__(self) -> Star = Star(def ((x, y)) => fmap(b => (b, y), self.runStar(x)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #312 (line in Coconut source)
                if _coconut_match_check_17 is False:  #312 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def __first__(self) -> Star = Star(def ((x, y)) => fmap(b => (b, y), self.runStar(x)))', _coconut_match_args, _coconut_match_kwargs)  #312 (line in Coconut source)
                return _coconut_tail_call_of(fmap)(lambda b: (b, y), self.runStar(x))  #312 (line in Coconut source)

        return Star(((lambda _coconut_lambda_arg_0: ([(fmap(lambda b: (b, y), self.runStar(x))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4))  #312 (line in Coconut source)


    def __second__(self) -> Star:  #314 (line in Coconut source)
        if TYPE_CHECKING:  #314 (line in Coconut source)
            _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([(fmap(lambda b: (x, b), self.runStar(y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #314 (line in Coconut source)
        else:  #314 (line in Coconut source)
            @_coconut_tco  #314 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #314 (line in Coconut source)
            def _coconut_lambda_5(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #314 (line in Coconut source)
                _coconut_match_check_18 = False  #314 (line in Coconut source)
                if TYPE_CHECKING:  #314 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #314 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #314 (line in Coconut source)
                    x = _coconut_sentinel  #314 (line in Coconut source)
                    y = _coconut_sentinel  #314 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #314 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #314 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #314 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #314 (line in Coconut source)
                if _coconut_match_args_len == 1:  #314 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[0]  #314 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_62, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_62, _coconut.list) or _coconut.isinstance(_coconut_match_temp_62, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_62) == 2):  #314 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_62[0]  #314 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_62[1]  #314 (line in Coconut source)
                        if not _coconut_match_kwargs:  #314 (line in Coconut source)
                            _coconut_match_check_18 = True  #314 (line in Coconut source)
                if _coconut_match_check_18:  #314 (line in Coconut source)
                    x = _coconut_match_set_name_x  #314 (line in Coconut source)
                    y = _coconut_match_set_name_y  #314 (line in Coconut source)
                if _coconut_match_check_18 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_62, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_62, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_62, _coconut.str_like_types)):  #314 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def __second__(self) -> Star = Star(def ((x, y)) => fmap(b => (x, b), self.runStar(y)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #314 (line in Coconut source)
                if _coconut_match_check_18 is False:  #314 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def __second__(self) -> Star = Star(def ((x, y)) => fmap(b => (x, b), self.runStar(y)))', _coconut_match_args, _coconut_match_kwargs)  #314 (line in Coconut source)
                return _coconut_tail_call_of(fmap)(lambda b: (x, b), self.runStar(y))  #314 (line in Coconut source)

        return Star(((lambda _coconut_lambda_arg_0: ([(fmap(lambda b: (x, b), self.runStar(y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5))  #314 (line in Coconut source)


    def __left__(self) -> Star:  #316 (line in Coconut source)
        return Star(  #316 (line in Coconut source)
            lambda e: either(_coconut_base_compose(self.runStar, (_coconut_partial(fmap, Left), 0, False)), _coconut_base_compose(Right, (pure, 0, False)), e))  #317 (line in Coconut source)


    def __right__(self) -> Star:  #320 (line in Coconut source)
        return Star(  #320 (line in Coconut source)
            lambda e: either(_coconut_base_compose(Left, (pure, 0, False)), _coconut_base_compose(self.runStar, (_coconut_partial(fmap, Right), 0, False)), e))  #321 (line in Coconut source)


    def __wander__(self, trav: _Traversal) -> Star:  #324 (line in Coconut source)
        return Star(trav(self.runStar))  #324 (line in Coconut source)


    def __map__(self) -> Star:  #326 (line in Coconut source)
# (not at the top, since Data.Functor.Rep has instances for types that use this module)
        from prelude.Data.Distributive import collect  #328 (line in Coconut source)

        return Star(_coconut_partial(collect, self.runStar))  #330 (line in Coconut source)


    def __unright__(self) -> Star:  #332 (line in Coconut source)
        return Star(_coconut_base_compose(Right, (_coconut_partial(_until_right, self.runStar), 0, False)))  #332 (line in Coconut source)


    @staticmethod  #334 (line in Coconut source)
    def __arr__(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Star:  #335 (line in Coconut source)
        return Star(_coconut_base_compose(func, (pure, 0, False)))  #335 (line in Coconut source)


    def __andThen__(self, other: Star) -> Star:  #337 (line in Coconut source)
        return Star(  #337 (line in Coconut source)
            lambda x: bind(self.runStar(x), other.runStar))  #338 (line in Coconut source)


    @staticmethod  #341 (line in Coconut source)
    def __pure__(x: T.Any) -> Star:  #342 (line in Coconut source)
        return Star(const(pure(x)))  #342 (line in Coconut source)


    def __ap__(self, other: Star) -> Star:  #344 (line in Coconut source)
        return Star(  #344 (line in Coconut source)
            lambda x: ap(self.runStar(x), other.runStar(x)))  #345 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[T.Any], Star]) -> Star:  #348 (line in Coconut source)
        return Star(lambda x: bind(self.runStar(x), lambda y: ((asTypeOf)(func(y), self)).runStar(x)))  #349 (line in Coconut source)


    @staticmethod  #351 (line in Coconut source)
    def __empty__() -> Star:  #352 (line in Coconut source)
        return Star(const(empty))  #352 (line in Coconut source)


    def __alt__(self, other: Star) -> Star:  #354 (line in Coconut source)
        return Star(  #354 (line in Coconut source)
            lambda x: alt(self.runStar(x), other.runStar(x)))  #355 (line in Coconut source)


    @_coconut_tco  #358 (line in Coconut source)
    def __call__(self, x: T.Any) -> T.Any:  #358 (line in Coconut source)
        return _coconut_tail_call_of(self.runStar)(x)  #358 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runStar',))  #358 (line in Coconut source)

@_coconut_tco  #361 (line in Coconut source)
def _until_right(func: _coconut.typing.Callable[[T.Any], T.Any], x: Either) -> T.Any:  #361 (line in Coconut source)
# (go around with a Left, once the functor's been turned inside out)
    while True:  #361 (line in Coconut source)
        result = sequenceA(func(x))  #363 (line in Coconut source)
        if (isinstance)(result, Right):  #364 (line in Coconut source)
            return result.x  #365 (line in Coconut source)
        try:  #366 (line in Coconut source)
            _coconut_tre_check_0 = _until_right is _coconut_recursive_func_1  #366 (line in Coconut source)
        except _coconut.NameError:  #366 (line in Coconut source)
            _coconut_tre_check_0 = False  #366 (line in Coconut source)
        if _coconut_tre_check_0:  #366 (line in Coconut source)
            (func, x,) = (func, result,)  #366 (line in Coconut source)
            continue  #366 (line in Coconut source)
        else:  #366 (line in Coconut source)
            return _coconut_tail_call_of(_until_right)(func, result)  #366 (line in Coconut source)
        return None  #361 (line in Coconut source)


_coconut_recursive_func_1 = _until_right  #361 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_until_right)  #361 (line in Coconut source)


class Costar(_coconut.typing.NamedTuple("Costar", [("runCostar", '_coconut.typing.Callable[[T.Any], T.Any]')]), Wrapper, Monadic[T.Any]):  #369 (line in Coconut source)
    """
    newtype Costar f d c = Costar {runCostar :: f d -> c}
    -- a co-Kleisli arrow as a profunctor: its inputs are in a Functor
    """  #373 (line in Coconut source)

    __slots__ = ()  #369 (line in Coconut source)
    _coconut_is_data = True  #369 (line in Coconut source)
    __match_args__ = ('runCostar',)  #369 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #369 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #369 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #369 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #369 (line in Coconut source)
    def __eq__(self, other):  #369 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #369 (line in Coconut source)
    def __hash__(self):  #369 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #369 (line in Coconut source)
    if not TYPE_CHECKING:  #369 (line in Coconut source)
        runCostar: _coconut.typing.Callable[[T.Any], T.Any]  #369 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #369 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #369 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #369 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #369 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #369 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runCostar,) = _coconut.data_field_getters(1)  #369 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #369 (line in Coconut source)

    def __dimap__(  #375 (line in Coconut source)
        self,  #376 (line in Coconut source)
        f: _coconut.typing.Callable[[T.Any], T.Any],  #377 (line in Coconut source)
        g: _coconut.typing.Callable[[T.Any], T.Any]) -> Costar:  #378 (line in Coconut source)
        return Costar(_coconut_base_compose(_coconut_partial(fmap, f), (self.runCostar, 0, False), (g, 0, False)))  #379 (line in Coconut source)


    def __fmap__(self, g: _coconut.typing.Callable[[T.Any], T.Any]) -> Costar:  #381 (line in Coconut source)
        return Costar(_coconut_base_compose(self.runCostar, (g, 0, False)))  #381 (line in Coconut source)


    def __closed__(self) -> Costar:  #383 (line in Coconut source)
        return Costar(  #383 (line in Coconut source)
            lambda fs: lambda x: self.runCostar(fmap(lambda f: f(x), fs)))  #384 (line in Coconut source)


    def __unfirst__(self) -> Costar:  #387 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #388 (line in Coconut source)
            if TYPE_CHECKING:  #388 (line in Coconut source)
                xs = _coconut.typing.cast(_coconut.typing.Any, None)  #388 (line in Coconut source)
            else:  #388 (line in Coconut source)
                try: xs = _coconut_lambda_locals_0['xs'] if 'xs' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #388 (line in Coconut source)
                except _coconut.NameError: pass  #388 (line in Coconut source)
            if TYPE_CHECKING:  #388 (line in Coconut source)
                _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([(self.runCostar(fmap(lambda y: (y, rec), ys))) for [ys, rec] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #388 (line in Coconut source)
            else:  #388 (line in Coconut source)
                @_coconut_tco  #388 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #388 (line in Coconut source)
                def _coconut_lambda_6(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #388 (line in Coconut source)
                    _coconut_match_check_19 = False  #388 (line in Coconut source)
                    if TYPE_CHECKING:  #388 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_sentinel  #388 (line in Coconut source)
                        _coconut_match_set_name_rec = _coconut_sentinel  #388 (line in Coconut source)
                        ys = _coconut_sentinel  #388 (line in Coconut source)
                        rec = _coconut_sentinel  #388 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #388 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #388 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #388 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #388 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #388 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_args[0]  #388 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_63, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_63, _coconut.list) or _coconut.isinstance(_coconut_match_temp_63, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_63) == 2):  #388 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_63[0]  #388 (line in Coconut source)
                            _coconut_match_set_name_rec = _coconut_match_temp_63[1]  #388 (line in Coconut source)
                            if not _coconut_match_kwargs:  #388 (line in Coconut source)
                                _coconut_match_check_19 = True  #388 (line in Coconut source)
                    if _coconut_match_check_19:  #388 (line in Coconut source)
                        ys = _coconut_match_set_name_ys  #388 (line in Coconut source)
                        rec = _coconut_match_set_name_rec  #388 (line in Coconut source)
                    if _coconut_match_check_19 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_63, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_63, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_63, _coconut.str_like_types)):  #388 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Costar(xs => loop(def ((ys, rec)) => self.runCostar(fmap(y => (y, rec), ys)))(xs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #388 (line in Coconut source)
                    if _coconut_match_check_19 is False:  #388 (line in Coconut source)
                        raise _coconut_FunctionMatchError('Costar(xs => loop(def ((ys, rec)) => self.runCostar(fmap(y => (y, rec), ys)))(xs))', _coconut_match_args, _coconut_match_kwargs)  #388 (line in Coconut source)
                    return _coconut_tail_call_of(self.runCostar)(fmap(lambda y: (y, rec), ys))  #388 (line in Coconut source)

            return _coconut_lambda_6  #388 (line in Coconut source)
        return Costar(lambda xs: loop(((lambda _coconut_lambda_arg_0: ([(self.runCostar(fmap(lambda y: (y, rec), ys))) for [ys, rec] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: xs, )))))(xs))  #388 (line in Coconut source)


    def __unleft__(self) -> Costar:  #390 (line in Coconut source)
        return Costar(  #390 (line in Coconut source)
            lambda xs: _until_left(self.runCostar, fmap(Left, xs), pure))  #391 (line in Coconut source)


    @staticmethod  #394 (line in Coconut source)
    def __pure__(x: T.Any) -> Costar:  #395 (line in Coconut source)
        return Costar(const(x))  #395 (line in Coconut source)


    def __ap__(self, other: Costar) -> Costar:  #397 (line in Coconut source)
        return Costar(  #397 (line in Coconut source)
            lambda xs: self.runCostar(xs)(other.runCostar(xs)))  #398 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[T.Any], Costar]) -> Costar:  #401 (line in Coconut source)
        return Costar(lambda xs: ((asTypeOf)(func(self.runCostar(xs)), self)).runCostar(xs))  #402 (line in Coconut source)


    @_coconut_tco  #404 (line in Coconut source)
    def __call__(self, x: T.Any) -> T.Any:  #404 (line in Coconut source)
        return _coconut_tail_call_of(self.runCostar)(x)  #404 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runCostar',))  #404 (line in Coconut source)

class Forget(_coconut.typing.NamedTuple("Forget", [("runForget", '_coconut.typing.Callable[[T.Any], T.Any]')]), Wrapper):  #407 (line in Coconut source)
    """
    newtype Forget r a b = Forget {runForget :: a -> r}
    -- a getter as a profunctor: it never produces a b, so mapping the
    --  output does nothing (and left' needs r to be a Monoid)
    """  #412 (line in Coconut source)

    __slots__ = ()  #407 (line in Coconut source)
    _coconut_is_data = True  #407 (line in Coconut source)
    __match_args__ = ('runForget',)  #407 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #407 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #407 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #407 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #407 (line in Coconut source)
    def __eq__(self, other):  #407 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #407 (line in Coconut source)
    def __hash__(self):  #407 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #407 (line in Coconut source)
    if not TYPE_CHECKING:  #407 (line in Coconut source)
        runForget: _coconut.typing.Callable[[T.Any], T.Any]  #407 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #407 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #407 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #407 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #407 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #407 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runForget,) = _coconut.data_field_getters(1)  #407 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #407 (line in Coconut source)

    def __contramap__(self, f: _coconut.typing.Callable[[T.Any], T.Any]) -> Forget:  #414 (line in Coconut source)
        return self  #414 (line in Coconut source)


    def __mappend__(self, other: Forget) -> Forget:  #416 (line in Coconut source)
        return Forget(lambda x: mappend(self.runForget(x), other.runForget(x)))  #417 (line in Coconut source)


    @staticmethod  #419 (line in Coconut source)
    def __mempty__() -> Forget:  #420 (line in Coconut source)
        return Forget(const(mempty))  #420 (line in Coconut source)


    def __unleft__(self) -> Forget:  #422 (line in Coconut source)
        return Forget(_coconut_base_compose(Left, (self.runForget, 0, False)))  #422 (line in Coconut source)


    def __unright__(self) -> Forget:  #424 (line in Coconut source)
        return Forget(_coconut_base_compose(Right, (self.runForget, 0, False)))  #424 (line in Coconut source)


    def __dimap__(  #426 (line in Coconut source)
        self,  #427 (line in Coconut source)
        f: _coconut.typing.Callable[[T.Any], T.Any],  #428 (line in Coconut source)
        g: _coconut.typing.Callable[[T.Any], T.Any]) -> Forget:  #429 (line in Coconut source)
        return Forget(_coconut_base_compose(f, (self.runForget, 0, False)))  #430 (line in Coconut source)


    def __fmap__(self, g: _coconut.typing.Callable[[T.Any], T.Any]) -> Forget:  #432 (line in Coconut source)
        return self  #432 (line in Coconut source)


    def __first__(self) -> Forget:  #434 (line in Coconut source)
        return Forget(_coconut_base_compose(_coconut.operator.itemgetter((0)), (self.runForget, 0, False)))  #434 (line in Coconut source)


    def __second__(self) -> Forget:  #436 (line in Coconut source)
        return Forget(_coconut_base_compose(_coconut.operator.itemgetter((1)), (self.runForget, 0, False)))  #436 (line in Coconut source)


    def __left__(self) -> Forget:  #438 (line in Coconut source)
        return Forget(lambda e: either(self.runForget, lambda _: mempty, e))  #438 (line in Coconut source)


    def __right__(self) -> Forget:  #440 (line in Coconut source)
        return Forget(lambda e: either(lambda _: mempty, self.runForget, e))  #440 (line in Coconut source)


    def __wander__(self, trav: _Traversal) -> Forget:  #442 (line in Coconut source)
        return Forget(  #443 (line in Coconut source)
            lambda s: ((asTypeOf)(trav(_coconut_base_compose(self.runForget, (Const, 0, False)))(s), Const(mempty))).getConst)  #444 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runForget',))  #443 (line in Coconut source)

runStar = ((lambda _coconut_obj: _coconut_obj.runStar) if TYPE_CHECKING else _coconut.operator.attrgetter("runStar"))  #448 (line in Coconut source)
runCostar = ((lambda _coconut_obj: _coconut_obj.runCostar) if TYPE_CHECKING else _coconut.operator.attrgetter("runCostar"))  #449 (line in Coconut source)
runForget = ((lambda _coconut_obj: _coconut_obj.runForget) if TYPE_CHECKING else _coconut.operator.attrgetter("runForget"))  #450 (line in Coconut source)


__all__ = [  #453 (line in Coconut source)
    "Profunctor",  #454 (line in Coconut source)
    "dimap",  #455 (line in Coconut source)
    "lmap",  #456 (line in Coconut source)
    "rmap",  #457 (line in Coconut source)
    "first_",  #458 (line in Coconut source)
    "second_",  #459 (line in Coconut source)
    "uncurry_",  #460 (line in Coconut source)
    "strong",  #461 (line in Coconut source)
    "left_",  #462 (line in Coconut source)
    "right_",  #463 (line in Coconut source)
    "closed",  #464 (line in Coconut source)
    "curry_",  #465 (line in Coconut source)
    "map_",  #466 (line in Coconut source)
    "roam",  #467 (line in Coconut source)
    "unfirst",  #468 (line in Coconut source)
    "unsecond",  #469 (line in Coconut source)
    "unleft",  #470 (line in Coconut source)
    "unright",  #471 (line in Coconut source)
    "wander",  #472 (line in Coconut source)
    "traverseP",  #473 (line in Coconut source)
    "Star",  #474 (line in Coconut source)
    "runStar",  #475 (line in Coconut source)
    "Costar",  #476 (line in Coconut source)
    "runCostar",  #477 (line in Coconut source)
    "Forget",  #478 (line in Coconut source)
    "runForget"]  #479 (line in Coconut source)
