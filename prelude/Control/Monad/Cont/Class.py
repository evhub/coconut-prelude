#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3e8b513a

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../../../prelude-source/Control/Monad/Cont/Class.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Cont.Class: the MonadCont class (as in Haskell's mtl), whose
callCC works in ContT and in any other monad transformer over it. Escaping
from a transformer over ContT keeps the state that it has at that point.

Instances: a static __callCC__(func) method. Transformers without one lift
it to their inner monad (see Control.Monad.Trans.Control).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #10 (line in Coconut source)

from prelude.base.instances import defines  #12 (line in Coconut source)
from prelude.base.instances import method  #12 (line in Coconut source)
from prelude.base.classes import fmap  #13 (line in Coconut source)
from prelude.base.classes import pure  #13 (line in Coconut source)
from prelude.base.classes import bind  #13 (line in Coconut source)
from prelude.base.classes import lift  #13 (line in Coconut source)
from prelude.base.classes import ByType  #13 (line in Coconut source)
from prelude.base.classes import noInstance  #13 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_callCC  #14 (line in Coconut source)


class MonadCont(T.Protocol):  #17 (line in Coconut source)
    """
    class Monad m => MonadCont m where
        callCC :: ((a -> m b) -> m a) -> m a
    """  #21 (line in Coconut source)
    @staticmethod  #22 (line in Coconut source)
    def __callCC__(func: T.Any, /) -> T.Any:  #23 (line in Coconut source)
        ...  #23 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #23 (line in Coconut source)

if TYPE_CHECKING:  #26 (line in Coconut source)
    @_coconut_tco  #26 (line in Coconut source)
    def _callCC_at(func: T.Any, example: T.Any) -> T.Any:  #26 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    @_coconut_tco  #26 (line in Coconut source)
    @_coconut_match_params('0 func, example', {"func": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #27 (line in Coconut source)
    def _callCC_at(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #26 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #26 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #26 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #26 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #26 (line in Coconut source)
        if TYPE_CHECKING:  #26 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #26 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #26 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #26 (line in Coconut source)
        if not _coconut_match_check_0:  #28 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #28 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #28 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #28 (line in Coconut source)
            if TYPE_CHECKING:  #28 (line in Coconut source)
                func = _coconut_sentinel  #28 (line in Coconut source)
                example = _coconut_sentinel  #28 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #28 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #28 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #28 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_0  #28 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_1  #28 (line in Coconut source)
                if not _coconut_match_kwargs:  #28 (line in Coconut source)
                    _coconut_match_check_0 = True  #28 (line in Coconut source)
            if _coconut_match_check_0:  #28 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #28 (line in Coconut source)
                    func = _coconut_match_set_name_func  #28 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #28 (line in Coconut source)
                    example = _coconut_match_set_name_example  #28 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(example, "__callCC__")):  #28 (line in Coconut source)
                _coconut_match_check_0 = False  #28 (line in Coconut source)

            if _coconut_match_check_0:  #28 (line in Coconut source)

                    if TYPE_CHECKING:  #28 (line in Coconut source)
                        assert (defines)(example, "__callCC__")  #28 (line in Coconut source)
                    return _coconut_tail_call_of(method(example, "__callCC__"))(func)  #28 (line in Coconut source)

        if not _coconut_match_check_0:  #29 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #29 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #29 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #29 (line in Coconut source)
            if TYPE_CHECKING:  #29 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #29 (line in Coconut source)
                func = _coconut_sentinel  #29 (line in Coconut source)
                example = _coconut_sentinel  #29 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #29 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #29 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #29 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_2  #29 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_3  #29 (line in Coconut source)
                if not _coconut_match_kwargs:  #29 (line in Coconut source)
                    _coconut_match_check_0 = True  #29 (line in Coconut source)
            if _coconut_match_check_0:  #29 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #29 (line in Coconut source)
                    func = _coconut_match_set_name_func  #29 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #29 (line in Coconut source)
                    example = _coconut_match_set_name_example  #29 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(example, "__controlT__")):  #29 (line in Coconut source)
                _coconut_match_check_0 = False  #29 (line in Coconut source)

            if _coconut_match_check_0:  #29 (line in Coconut source)

                    if TYPE_CHECKING:  #29 (line in Coconut source)
                        assert (defines)(example, "__controlT__")  #29 (line in Coconut source)
                    return _coconut_tail_call_of(_lift_callCC)(example, callCC, func)  #29 (line in Coconut source)

        if not _coconut_match_check_0:  #30 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #30 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #30 (line in Coconut source)
            if TYPE_CHECKING:  #30 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #30 (line in Coconut source)
                example = _coconut_sentinel  #30 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #30 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #30 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_4  #30 (line in Coconut source)
                if not _coconut_match_kwargs:  #30 (line in Coconut source)
                    _coconut_match_check_0 = True  #30 (line in Coconut source)
            if _coconut_match_check_0:  #30 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #30 (line in Coconut source)
                    example = _coconut_match_set_name_example  #30 (line in Coconut source)

            if _coconut_match_check_0:  #30 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("MonadCont", example)  #30 (line in Coconut source)



        if _coconut_match_check_0 is False:  #26 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _callCC_at:', _coconut_match_args)  #26 (line in Coconut source)




@_coconut_tco  #33 (line in Coconut source)
def callCC(func: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]) -> T.Any:  #33 (line in Coconut source)
    """
    callCC :: MonadCont m => ((a -> m b) -> m a) -> m a
    -- call with current continuation: func gets an escape function, and
    --  running escape(x) makes the whole callCC(...) return x at once
    """  #38 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("callCC", _coconut_partial(_callCC_at, func))  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(callCC)  #33 (line in Coconut source)


@_coconut_tco  #42 (line in Coconut source)
def label(x: T.Any) -> T.Any:  #42 (line in Coconut source)
    """
    label :: MonadCont m => a -> m (a -> m b, a)
    -- returns a function that comes back to this point with a new value,
    --  and x, e.g. (again, n) = await label(0) and then again(n + 1)
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of(callCC)(_coconut_partial(_labelled, x))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #42 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def _labelled(x: T.Any, escape: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #51 (line in Coconut source)
    @_coconut_tco  #52 (line in Coconut source)
    def go(y: T.Any) -> T.Any:  #52 (line in Coconut source)
        return _coconut_tail_call_of(escape)((go, y))  #52 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, {"T": lambda: T})  #52 (line in Coconut source)


    return _coconut_tail_call_of(pure)((go, x))  #53 (line in Coconut source)


#: label_ :: MonadCont m => m (m a)
#: -- an action that comes back to this point
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_labelled)  #51 (line in Coconut source)


if TYPE_CHECKING:  #58 (line in Coconut source)
    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(again(())) for [again, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    @_coconut_tco  #58 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #58 (line in Coconut source)
    def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #58 (line in Coconut source)
        _coconut_match_check_1 = False  #58 (line in Coconut source)
        _coconut_match_temp_5 = False  #58 (line in Coconut source)
        _coconut_match_set_name_again = _coconut_sentinel  #58 (line in Coconut source)
        if TYPE_CHECKING:  #58 (line in Coconut source)
            again = _coconut_sentinel  #58 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #58 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #58 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #58 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #58 (line in Coconut source)
        if _coconut_match_args_len == 1:  #58 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_args[0]  #58 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_6, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2):  #58 (line in Coconut source)
                _coconut_match_temp_5 = _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)  #58 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_match_temp_6[0]  #58 (line in Coconut source)
                if not _coconut_match_kwargs:  #58 (line in Coconut source)
                    _coconut_match_check_1 = True  #58 (line in Coconut source)
        if _coconut_match_check_1:  #58 (line in Coconut source)
            if _coconut_match_set_name_again is not _coconut_sentinel:  #58 (line in Coconut source)
                again = _coconut_match_set_name_again  #58 (line in Coconut source)
        if _coconut_match_check_1 and (_coconut_match_temp_5):  #58 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'label_: T.Any = fmap((def ((again, _)) => again(())), label(()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #58 (line in Coconut source)
        if _coconut_match_check_1 is False:  #58 (line in Coconut source)
            raise _coconut_FunctionMatchError('label_: T.Any = fmap((def ((again, _)) => again(())), label(()))', _coconut_match_args)  #58 (line in Coconut source)
        return _coconut_tail_call_of(again)(())  #58 (line in Coconut source)

label_: T.Any = fmap((((lambda _coconut_lambda_arg_0: ([(again(())) for [again, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), label(()))  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def liftCallCC(call_cc: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #61 (line in Coconut source)
    """
    liftCallCC :: (MonadTrans t, Monad m) => CallCC m (t m a) b -> CallCC (t m) a b
    -- callCC for a transformer that only has lift, given the inner monad's
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of((bind))(lift(call_cc(lambda escape: pure(func(lambda a: lift(escape(pure(a))))))), (lambda m: m))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftCallCC)  #61 (line in Coconut source)


__all__ = ["MonadCont", "callCC", "label", "label_", "liftCallCC"]  #69 (line in Coconut source)
