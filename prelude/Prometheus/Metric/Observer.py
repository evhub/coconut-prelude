#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xce8b00b0

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Prometheus/Metric/Observer.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Prometheus.Metric.Observer (from the prometheus-client package): metrics that
are made from many values, which are summaries and histograms.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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

from prelude.base.classes import asActionOf  #8 (line in Coconut source)
from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import liftIO  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.instances import method  #9 (line in Coconut source)
from prelude.Prometheus.MonadMonitor import doIO  #10 (line in Coconut source)
from prelude.System.Clock import Monotonic  #11 (line in Coconut source)
from prelude.System.Clock import TimeSpec  #11 (line in Coconut source)
from prelude.System.Clock import getTime  #11 (line in Coconut source)
from prelude.System.Clock import toNanoSecs  #11 (line in Coconut source)


@_coconut_tco  #14 (line in Coconut source)
def observe(metric: T.Any, value: float) -> T.Any:  #14 (line in Coconut source)
    """
    observe :: (Observer metric, MonadMonitor m) => metric -> Double -> m ()
    -- overridden by the __observe__ method, whose result is in IO
    """  #18 (line in Coconut source)
    return _coconut_tail_call_of(doIO)(method(metric, "__observe__")(value))  #19 (line in Coconut source)


#: the time on a clock that never goes backwards
if not TYPE_CHECKING: _coconut_lazy_annotate_def(observe)  #14 (line in Coconut source)


_now: T.Any = liftIO(getTime(Monotonic()))  #23 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #23 (line in Coconut source)


def _seconds(start: TimeSpec, end: TimeSpec) -> float:  #26 (line in Coconut source)
    return toNanoSecs(end - start) / 1e9  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seconds)  #26 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def timeAction(action: T.Any) -> T.Any:  #29 (line in Coconut source)
    """
    timeAction :: MonadIO m => m a -> m (a, Double)
    -- also gives how many seconds it took
    """  #33 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(  #34 (line in Coconut source)
            ((bind)(_now,  #36 (line in Coconut source)
        (lambda start: (bind)(action,  #35 (line in Coconut source)
            (lambda result:  #36 (line in Coconut source)
        (bind)(_now,  #34 (line in Coconut source)
            (lambda end: pure((result, _seconds(start, end)))))))))),  #36 (line in Coconut source)
        action)  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeAction)  #29 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #41 (line in Coconut source)

@_coconut_tco  #42 (line in Coconut source)
def _timed(action: _coconut_typevar_M_0, use: _coconut.typing.Callable[[float], T.Any]) -> _coconut_typevar_M_0:  #41 (line in Coconut source)
    """An action whose time is then used for something."""  #42 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #43 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #43 (line in Coconut source)
        if TYPE_CHECKING:  #43 (line in Coconut source)
            _coconut_match_set_name_result = _coconut.unmatched  #43 (line in Coconut source)
            _coconut_match_set_name_seconds = _coconut.unmatched  #43 (line in Coconut source)
            result = _coconut.unmatched  #44 (line in Coconut source)
            seconds = _coconut.unmatched  #44 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #44 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #43 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #43 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((result, seconds))', _coconut_match_args, _coconut_match_kwargs)  #43 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #43 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #43 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((result, seconds))', _coconut_match_args, _coconut_match_kwargs)  #43 (line in Coconut source)
        _coconut_match_set_name_result = _coconut_match_temp_0[0]  #43 (line in Coconut source)
        _coconut_match_set_name_seconds = _coconut_match_temp_0[1]  #43 (line in Coconut source)
        if _coconut_match_kwargs:  #43 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((result, seconds))', _coconut_match_args, _coconut_match_kwargs)  #43 (line in Coconut source)
        result = _coconut_match_set_name_result  #43 (line in Coconut source)
        seconds = _coconut_match_set_name_seconds  #43 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #43 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((result, seconds))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #43 (line in Coconut source)
        return _coconut_tail_call_of((bind))(use(seconds), (lambda _: pure(result)))  #44 (line in Coconut source)

    return _coconut_tail_call_of((bind))(timeAction(action), (_coconut_lambda_0))  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_timed)  #41 (line in Coconut source)


_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #48 (line in Coconut source)

@_coconut_tco  #53 (line in Coconut source)
def observeDuration(metric: T.Any, action: _coconut_typevar_M_1) -> _coconut_typevar_M_1:  #48 (line in Coconut source)
    """
    observeDuration :: (Observer metric, MonadIO m, MonadMonitor m) => metric -> m a -> m a
    -- observes how many seconds an action takes, if it doesn't throw an
    --  exception
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(_timed)(action, _coconut_partial(observe, metric))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observeDuration)  #48 (line in Coconut source)


__all__ = [  #57 (line in Coconut source)
    "observe",  #58 (line in Coconut source)
    "timeAction",  #59 (line in Coconut source)
    "observeDuration"]  #60 (line in Coconut source)
