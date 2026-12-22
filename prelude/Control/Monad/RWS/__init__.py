#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x533c0d23

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../../../prelude-source/Control/Monad/RWS/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.RWS: the RWS monad, combining Reader, Writer, and State
(RWST over Identity). Long chains of binds run in constant stack space.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.classes import asTypeOf  #8 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #9 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import RWST  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import runRWST  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import rws  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import ask  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import asks  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import local  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import tell  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import listen  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import censor  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import get  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import put  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import modify  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import gets  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import state  # NOQA (re-exported)  #10 (line in Coconut source)


RWS = RWST  #28 (line in Coconut source)


def runRWS(m: T.Any, r: T.Any, s: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any, T.Any]):  #31 (line in Coconut source)
    """
    runRWS :: Monoid w => RWS r w s a -> r -> s -> (a, s, w)
    """  #34 (line in Coconut source)
    return ((asTypeOf)(runRWST(m, r, s), Identity(None))).runIdentity  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runRWS)  #31 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def evalRWS(m: T.Any, r: T.Any, s: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #38 (line in Coconut source)
    """
    evalRWS :: Monoid w => RWS r w s a -> r -> s -> (a, w)
    """  #41 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #42 (line in Coconut source)
    def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #42 (line in Coconut source)
        _coconut_match_check_0 = False  #42 (line in Coconut source)
        _coconut_match_temp_0 = False  #42 (line in Coconut source)
        _coconut_match_set_name_a = _coconut_sentinel  #42 (line in Coconut source)
        _coconut_match_set_name_w = _coconut_sentinel  #42 (line in Coconut source)
        if TYPE_CHECKING:  #42 (line in Coconut source)
            a = _coconut_sentinel  #42 (line in Coconut source)
            w = _coconut_sentinel  #42 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #42 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #42 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #42 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #42 (line in Coconut source)
        if _coconut_match_args_len == 1:  #42 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #42 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_1, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 3):  #42 (line in Coconut source)
                _coconut_match_temp_0 = _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)  #42 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_1[0]  #42 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_1[2]  #42 (line in Coconut source)
                if not _coconut_match_kwargs:  #42 (line in Coconut source)
                    _coconut_match_check_0 = True  #42 (line in Coconut source)
        if _coconut_match_check_0:  #42 (line in Coconut source)
            if _coconut_match_set_name_a is not _coconut_sentinel:  #42 (line in Coconut source)
                a = _coconut_match_set_name_a  #42 (line in Coconut source)
            if _coconut_match_set_name_w is not _coconut_sentinel:  #42 (line in Coconut source)
                w = _coconut_match_set_name_w  #42 (line in Coconut source)
        if _coconut_match_check_0 and (_coconut_match_temp_0):  #42 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'runRWS(m, r, s) |> (def ((a, _, w)) => (a, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #42 (line in Coconut source)
        if _coconut_match_check_0 is False:  #42 (line in Coconut source)
            raise _coconut_FunctionMatchError('runRWS(m, r, s) |> (def ((a, _, w)) => (a, w))', _coconut_match_args)  #42 (line in Coconut source)
        return (a, w)  #42 (line in Coconut source)

    return _coconut_tail_call_of(((_coconut_lambda_0)))(runRWS(m, r, s))  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalRWS)  #38 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def execRWS(m: T.Any, r: T.Any, s: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #45 (line in Coconut source)
    """
    execRWS :: Monoid w => RWS r w s a -> r -> s -> (s, w)
    """  #48 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #49 (line in Coconut source)
    def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)
        _coconut_match_check_1 = False  #49 (line in Coconut source)
        _coconut_match_temp_2 = False  #49 (line in Coconut source)
        _coconut_match_set_name_s2 = _coconut_sentinel  #49 (line in Coconut source)
        _coconut_match_set_name_w = _coconut_sentinel  #49 (line in Coconut source)
        if TYPE_CHECKING:  #49 (line in Coconut source)
            s2 = _coconut_sentinel  #49 (line in Coconut source)
            w = _coconut_sentinel  #49 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #49 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #49 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #49 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
        if _coconut_match_args_len == 1:  #49 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_args[0]  #49 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_3, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 3):  #49 (line in Coconut source)
                _coconut_match_temp_2 = _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)  #49 (line in Coconut source)
                _coconut_match_set_name_s2 = _coconut_match_temp_3[1]  #49 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_3[2]  #49 (line in Coconut source)
                if not _coconut_match_kwargs:  #49 (line in Coconut source)
                    _coconut_match_check_1 = True  #49 (line in Coconut source)
        if _coconut_match_check_1:  #49 (line in Coconut source)
            if _coconut_match_set_name_s2 is not _coconut_sentinel:  #49 (line in Coconut source)
                s2 = _coconut_match_set_name_s2  #49 (line in Coconut source)
            if _coconut_match_set_name_w is not _coconut_sentinel:  #49 (line in Coconut source)
                w = _coconut_match_set_name_w  #49 (line in Coconut source)
        if _coconut_match_check_1 and (_coconut_match_temp_2):  #49 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'runRWS(m, r, s) |> (def ((_, s2, w)) => (s2, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #49 (line in Coconut source)
        if _coconut_match_check_1 is False:  #49 (line in Coconut source)
            raise _coconut_FunctionMatchError('runRWS(m, r, s) |> (def ((_, s2, w)) => (s2, w))', _coconut_match_args)  #49 (line in Coconut source)
        return (s2, w)  #49 (line in Coconut source)

    return _coconut_tail_call_of(((_coconut_lambda_1)))(runRWS(m, r, s))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execRWS)  #45 (line in Coconut source)


__all__ = ["RWS", "RWST", "runRWS", "evalRWS", "execRWS", "rws", "ask", "asks", "local", "tell", "listen", "censor", "get", "put", "modify", "gets", "state"]  #52 (line in Coconut source)
