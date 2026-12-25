#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd65a9585

# Compiled with Coconut version 3.4.0-post_dev57
# This file was compiled from ../../../prelude-source/Criterion/Measurement/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Criterion.Measurement: how long something takes (the criterion-measurement
package). Criterion has what most programs need.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev57', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_match_iterators, _coconut_pattern_call_args, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
import gc as _gc  #7 (line in Coconut source)
import operator as _op  #8 (line in Coconut source)
import sys as _sys  #9 (line in Coconut source)
import time as _time  #10 (line in Coconut source)

from importlib.util import find_spec as _find_spec  #12 (line in Coconut source)

from prelude.base.classes import fmap  #14 (line in Coconut source)
from prelude.base.classes import pure  #14 (line in Coconut source)
from prelude.base.do_notation import do  #15 (line in Coconut source)
from prelude.base.io import IO  #16 (line in Coconut source)
from prelude.base.io import unIO  #16 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import Unit  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.Control.Applicative import liftA2  #18 (line in Coconut source)
from prelude.Control.Exception import evaluate  #19 (line in Coconut source)
from prelude.Control.Exception import bracket_  #19 (line in Coconut source)
from prelude.Control.Exception import finally_  #19 (line in Coconut source)
from prelude.Control.DeepSeq import rnf  #20 (line in Coconut source)
from prelude.Control.Monad import foldM  #21 (line in Coconut source)
from prelude.Criterion.Measurement.Types import Benchmarkable  #22 (line in Coconut source)
from prelude.Criterion.Measurement.Types import Measured  #22 (line in Coconut source)
from prelude.Data.Vector import Vector  #23 (line in Coconut source)
from prelude.Data.Vector import fromList  #23 (line in Coconut source)
from prelude.Numeric import showGFloat  #24 (line in Coconut source)
from prelude.System.Mem import performGC  #25 (line in Coconut source)
from prelude.System.Mem import performMinorGC  #25 (line in Coconut source)


#: initializeTime :: IO ()
#: -- Python's clocks don't need it
initializeTime: IO[Unit] = IO.__pure__(())  #30 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #30 (line in Coconut source)

#: getTime :: IO Double
#: -- in seconds, since some time or other
getTime: IO[float] = IO(_time.perf_counter)  #34 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #34 (line in Coconut source)

#: getCPUTime :: IO Double
#: -- how long the program has been computing, in seconds
getCPUTime: IO[float] = IO(_time.process_time)  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)


def secs(t: float) -> str:  #41 (line in Coconut source)
    """
    secs :: Double -> String
    -- a time with a unit: secs(0.00123) == "1.230 ms"
    """  #45 (line in Coconut source)
    if t < 0:  #46 (line in Coconut source)
        return "-" + secs(-t)  #47 (line in Coconut source)
    _coconut_case_match_to_0 = [(t / size, unit) for size, unit in _units if t >= size]  #48 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #49 (line in Coconut source)
    if TYPE_CHECKING:  #49 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #49 (line in Coconut source)
        _coconut_match_set_name_unit_ = _coconut_sentinel  #49 (line in Coconut source)
        x = _coconut_sentinel  #49 (line in Coconut source)
        unit_ = _coconut_sentinel  #49 (line in Coconut source)
    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Iterable)):  #49 (line in Coconut source)
        _coconut_match_temp_0 = _coconut.iter(_coconut_case_match_to_0)  #49 (line in Coconut source)
        _coconut_match_temp_1 = _coconut.tuple(_coconut_iter_getitem(_coconut_match_temp_0, _coconut.slice(None, 1)))  #49 (line in Coconut source)
        if _coconut.len(_coconut_match_temp_1) == 1:  #49 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_temp_1[0]  #49 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #49 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2[0]  #49 (line in Coconut source)
                _coconut_match_set_name_unit_ = _coconut_match_temp_2[1]  #49 (line in Coconut source)
                _coconut_case_match_check_0 = True  #49 (line in Coconut source)
    if _coconut_case_match_check_0:  #49 (line in Coconut source)
        x = _coconut_match_set_name_x  #49 (line in Coconut source)
        unit_ = _coconut_match_set_name_unit_  #49 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #49 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [(x, unit_)] :: _:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #49 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #49 (line in Coconut source)
        return f"{_digits(x)} {unit_}"  #50 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #51 (line in Coconut source)
        return f"{t:g} s"  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(secs)  #41 (line in Coconut source)


_units = [  #55 (line in Coconut source)
    (1, "s"),  #56 (line in Coconut source)
    (1e-3, "ms"),  #57 (line in Coconut source)
    (1e-6, "μs"),  #58 (line in Coconut source)
    (1e-9, "ns"),  #59 (line in Coconut source)
    (1e-12, "ps"),  #60 (line in Coconut source)
    (1e-15, "fs"),  #61 (line in Coconut source)
    (1e-18, "as")]  #62 (line in Coconut source)


if TYPE_CHECKING:  #66 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    def _digits(x: float) -> str:  #66 (line in Coconut source)
        """At least four of them."""  #66 (line in Coconut source)

        if x >= 1e9:  #69 (line in Coconut source)
            return showGFloat(Just(4), x)("")  #69 (line in Coconut source)
        if x >= 1e3:  #70 (line in Coconut source)
            return f"{x:.0f}"  #70 (line in Coconut source)
        if x >= 1e2:  #71 (line in Coconut source)
            return f"{x:.1f}"  #71 (line in Coconut source)
        if x >= 1e1:  #72 (line in Coconut source)
            return f"{x:.2f}"  #72 (line in Coconut source)
        return f"{x:.3f}"  #73 (line in Coconut source)


else:  #66 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'float', "return": 'str'})  #66 (line in Coconut source)
    def _digits(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #66 (line in Coconut source)
        """At least four of them."""  #66 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #66 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #66 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #66 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #66 (line in Coconut source)
        if not _coconut_match_check_0:  #69 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #69 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #69 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #69 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #69 (line in Coconut source)
                if not _coconut_match_kwargs:  #69 (line in Coconut source)
                    _coconut_match_check_0 = True  #69 (line in Coconut source)
            if _coconut_match_check_0:  #69 (line in Coconut source)
                x = _coconut_match_set_name_x  #69 (line in Coconut source)
                if x >= 1e9:  #69 (line in Coconut source)

                    return _coconut_tail_call_of(showGFloat(Just(4), x))("")  #69 (line in Coconut source)
                else:  #69 (line in Coconut source)
                    _coconut_match_check_0 = False  #69 (line in Coconut source)

        if not _coconut_match_check_0:  #70 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #70 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #70 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #70 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #70 (line in Coconut source)
                if not _coconut_match_kwargs:  #70 (line in Coconut source)
                    _coconut_match_check_0 = True  #70 (line in Coconut source)
            if _coconut_match_check_0:  #70 (line in Coconut source)
                x = _coconut_match_set_name_x  #70 (line in Coconut source)
                if x >= 1e3:  #70 (line in Coconut source)

                    return f"{x:.0f}"  #70 (line in Coconut source)
                else:  #70 (line in Coconut source)
                    _coconut_match_check_0 = False  #70 (line in Coconut source)

        if not _coconut_match_check_0:  #71 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #71 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #71 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #71 (line in Coconut source)
                if not _coconut_match_kwargs:  #71 (line in Coconut source)
                    _coconut_match_check_0 = True  #71 (line in Coconut source)
            if _coconut_match_check_0:  #71 (line in Coconut source)
                x = _coconut_match_set_name_x  #71 (line in Coconut source)
                if x >= 1e2:  #71 (line in Coconut source)

                    return f"{x:.1f}"  #71 (line in Coconut source)
                else:  #71 (line in Coconut source)
                    _coconut_match_check_0 = False  #71 (line in Coconut source)

        if not _coconut_match_check_0:  #72 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #72 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #72 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  #72 (line in Coconut source)
                if not _coconut_match_kwargs:  #72 (line in Coconut source)
                    _coconut_match_check_0 = True  #72 (line in Coconut source)
            if _coconut_match_check_0:  #72 (line in Coconut source)
                x = _coconut_match_set_name_x  #72 (line in Coconut source)
                if x >= 1e1:  #72 (line in Coconut source)

                    return f"{x:.2f}"  #72 (line in Coconut source)
                else:  #72 (line in Coconut source)
                    _coconut_match_check_0 = False  #72 (line in Coconut source)

        if not _coconut_match_check_0:  #73 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #73 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #73 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #73 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #73 (line in Coconut source)
                if not _coconut_match_kwargs:  #73 (line in Coconut source)
                    _coconut_match_check_0 = True  #73 (line in Coconut source)
            if _coconut_match_check_0:  #73 (line in Coconut source)
                x = _coconut_match_set_name_x  #73 (line in Coconut source)

                return f"{x:.3f}"  #73 (line in Coconut source)



        if _coconut_match_check_0 is False:  #66 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _digits', _coconut_match_args, _coconut_match_kwargs)  #66 (line in Coconut source)




def _num_gcs() -> int:  #76 (line in Coconut source)
    return sum((generation["collections"] for generation in _gc.get_stats()))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_num_gcs)  #76 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def _peak_megabytes() -> Maybe[int]:  #79 (line in Coconut source)
    # (Windows doesn't have it)
    if _find_spec("resource") is None:  #81 (line in Coconut source)
        return nothing  #82 (line in Coconut source)
    import resource  #83 (line in Coconut source)
    # (in kilobytes, except on a Mac)
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss  #85 (line in Coconut source)
    return _coconut_tail_call_of(Just)(peak // (1024 * 1024 if _sys.platform == "darwin" else 1024))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_peak_megabytes)  #79 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def measure(run: Benchmarkable, iters: int) -> IO[(_coconut.typing.Tuple[Measured, float])]:  #89 (line in Coconut source)
    """
    measure :: Benchmarkable -> Int64 -> IO (Measured, Double)
    -- what doing something that many times took, and when it was done
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(runBenchmarkable)(run, iters, _add_measured, _measure_once)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(measure)  #89 (line in Coconut source)


@do  #97 (line in Coconut source)
async def _measure_once(n: int, act: IO[T.Any]) -> IO[(_coconut.typing.Tuple[Measured, float])]:  #98 (line in Coconut source)
    await performMinorGC  #99 (line in Coconut source)
    # (the times when garbage collections start and end)
    times: T.List[(_coconut.typing.Tuple[float, float])] = []  #101 (line in Coconut source)

    def note_time(_phase: str, _info: T.Any) -> None:  #103 (line in Coconut source)
        times.append((_time.perf_counter(), _time.process_time()))  # NOQA (what a callback is told)  #104 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(note_time, None, lambda: {"str": lambda: str, "T": lambda: T})  #103 (line in Coconut source)


    measured = await bracket_(  #106 (line in Coconut source)
        IO(lambda: _gc.callbacks.append(note_time)),  #107 (line in Coconut source)
        IO(lambda: _gc.callbacks.remove(note_time)),  #108 (line in Coconut source)
        IO(lambda: _timed(n, act, times)))  #109 (line in Coconut source)
    now = await getTime  #111 (line in Coconut source)
    return pure((measured, now))  #112 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_measure_once)  #97 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def _timed(n: int, act: IO[T.Any], times: T.List[(_coconut.typing.Tuple[float, float])]) -> Measured:  #115 (line in Coconut source)
    """What act takes, with nothing else between looking at the clock and running it."""  #116 (line in Coconut source)
    gcs = _num_gcs()  #117 (line in Coconut source)
    start_cpu, start = _time.process_time(), _time.perf_counter()  #118 (line in Coconut source)
    unIO(act)  #119 (line in Coconut source)
    end, end_cpu = _time.perf_counter(), _time.process_time()  #120 (line in Coconut source)
    wall, cpu = max(0.0, end - start), max(0.0, end_cpu - start_cpu)  #121 (line in Coconut source)
    gc_wall, gc_cpu = [  #122 (line in Coconut source)
        sum((done[i] - began[i] for began, done in zip(times[::2], times[1::2])))  #123 (line in Coconut source)
        for i in range(2)]  #124 (line in Coconut source)
    return _coconut_tail_call_of(Measured)(  #126 (line in Coconut source)
        measTime=wall, measCpuTime=cpu, measCycles=nothing, measIters=n,  #127 (line in Coconut source)
        measPeakMbAllocated=_peak_megabytes(), measNumGcs=Just(_num_gcs() - gcs),  #128 (line in Coconut source)
        measMutatorWallSeconds=Just(max(0.0, wall - gc_wall)),  #129 (line in Coconut source)
        measMutatorCpuSeconds=Just(max(0.0, cpu - gc_cpu)),  #130 (line in Coconut source)
        measGcWallSeconds=Just(gc_wall), measGcCpuSeconds=Just(gc_cpu))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_timed)  #115 (line in Coconut source)


def _add_measured(x: (_coconut.typing.Tuple[Measured, float]), y: (_coconut.typing.Tuple[Measured, float])) -> (_coconut.typing.Tuple[Measured, float]):  #135 (line in Coconut source)
    return (  #136 (line in Coconut source)
        Measured(  #137 (line in Coconut source)
            *[_combined(name, a, b) for name, a, b in zip(Measured._fields, x[0], y[0])]),  #138 (line in Coconut source)
        y[1])  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_measured)  #135 (line in Coconut source)


if TYPE_CHECKING:  #144 (line in Coconut source)
    @_coconut_tco  #144 (line in Coconut source)
    def _combined(name: str, a: T.Any, b: T.Any) -> T.Any:  #144 (line in Coconut source)
        """Two values of one of the fields together."""  #144 (line in Coconut source)

        if name == "measPeakMbAllocated":  #147 (line in Coconut source)
            return liftA2(max, a, b)  #147 (line in Coconut source)
        _coconut_case_a_0 = a  # type: ignore  #148 (line in Coconut source)
        _coconut_case_b_0 = b  # type: ignore  #148 (line in Coconut source)
        if (isinstance)(_coconut_case_a_0, Maybe):  # type: ignore  #148 (line in Coconut source)
            return liftA2(_op.add, _coconut_case_a_0, _coconut_case_b_0)  # type: ignore  #148 (line in Coconut source)
        return a + b  #149 (line in Coconut source)


#: threshold :: Double
#: -- the least time that's long enough to say something, in seconds
else:  #144 (line in Coconut source)
    @_coconut_tco  #144 (line in Coconut source)
    @_coconut_match_params('1 name, a, b', {"name": 'str', "a": 'T.Any', "b": 'T.Any', "return": 'T.Any'})  #144 (line in Coconut source)
    def _combined(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #144 (line in Coconut source)
        """Two values of one of the fields together."""  #144 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #144 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #144 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #144 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #144 (line in Coconut source)
        if not _coconut_match_check_1:  #147 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #147 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                if _coconut_match_args[0] == "measPeakMbAllocated":  #147 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #147 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #147 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_8  #147 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_9  #147 (line in Coconut source)
                    if not _coconut_match_kwargs:  #147 (line in Coconut source)
                        _coconut_match_check_1 = True  #147 (line in Coconut source)
            if _coconut_match_check_1:  #147 (line in Coconut source)
                a = _coconut_match_set_name_a  #147 (line in Coconut source)
                b = _coconut_match_set_name_b  #147 (line in Coconut source)

                return _coconut_tail_call_of(liftA2)(max, a, b)  #147 (line in Coconut source)

        if not _coconut_match_check_1:  # type: ignore  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #148 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  # type: ignore  #148 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  # type: ignore  #148 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  # type: ignore  #148 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_10  # type: ignore  #148 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_11  # type: ignore  #148 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #148 (line in Coconut source)
                    _coconut_match_check_1 = True  # type: ignore  #148 (line in Coconut source)
            if _coconut_match_check_1:  # type: ignore  #148 (line in Coconut source)
                a = _coconut_match_set_name_a  # type: ignore  #148 (line in Coconut source)
                b = _coconut_match_set_name_b  # type: ignore  #148 (line in Coconut source)
                if (isinstance)(a, Maybe):  # type: ignore  #148 (line in Coconut source)

                    return _coconut_tail_call_of(liftA2)(_op.add, a, b)  # type: ignore  #148 (line in Coconut source)
                else:  # type: ignore  #148 (line in Coconut source)
                    _coconut_match_check_1 = False  # type: ignore  #148 (line in Coconut source)

        if not _coconut_match_check_1:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #149 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #149 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #149 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_12  #149 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_13  #149 (line in Coconut source)
                if not _coconut_match_kwargs:  #149 (line in Coconut source)
                    _coconut_match_check_1 = True  #149 (line in Coconut source)
            if _coconut_match_check_1:  #149 (line in Coconut source)
                a = _coconut_match_set_name_a  #149 (line in Coconut source)
                b = _coconut_match_set_name_b  #149 (line in Coconut source)

                return a + b  #149 (line in Coconut source)





        if _coconut_match_check_1 is False:  #144 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _combined', _coconut_match_args, _coconut_match_kwargs)  #144 (line in Coconut source)




threshold = 0.03  #154 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #158 (line in Coconut source)

@do  #157 (line in Coconut source)
async def runBenchmarkable(  #158 (line in Coconut source)
    bm: Benchmarkable,  #159 (line in Coconut source)
    iters: int,  #160 (line in Coconut source)
    comb: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], _coconut_typevar_A_0],  #161 (line in Coconut source)
    func: _coconut.typing.Callable[[int, IO[T.Any]], IO[_coconut_typevar_A_0]]  #162 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_0]:  #163 (line in Coconut source)
    """
    runBenchmarkable :: Benchmarkable -> Int64 -> (a -> a -> a) -> (Int64 -> IO () -> IO a) -> IO a
    -- gives func what does something a number of times, once its environment
    --  is there, and combines the results if each time needs its own
    """  #168 (line in Coconut source)
    size = 1 if bm.perRun else iters  #169 (line in Coconut source)

    @do  #171 (line in Coconut source)
    async def work() -> IO[_coconut_typevar_A_0]:  #172 (line in Coconut source)
        environment = await bm.allocEnv(size)  #173 (line in Coconut source)
        await evaluate(rnf(environment))  #174 (line in Coconut source)
        return (finally_)(func(size, bm.runRepeatedly(environment, size)), bm.cleanEnv(  #175 (line in Coconut source)
            size, environment))  #176 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(work, None, lambda: {"IO": lambda: IO, "_coconut_typevar_A_0": lambda: _coconut_typevar_A_0})  #171 (line in Coconut source)


    first = await work()  #179 (line in Coconut source)
    return foldM(  #180 (line in Coconut source)
        lambda so_far, _: fmap(_coconut_partial(comb, so_far), work()),  #181 (line in Coconut source)
        first,  #182 (line in Coconut source)
        range(iters - 1 if bm.perRun else 0))  #183 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(runBenchmarkable)  #157 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def runBenchmarkable_(bm: Benchmarkable, iters: int) -> IO[Unit]:  #187 (line in Coconut source)
    """
    runBenchmarkable_ :: Benchmarkable -> Int64 -> IO ()
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(runBenchmarkable)(bm, iters, lambda _x, _y: (), lambda _, act: fmap(const(()), act))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runBenchmarkable_)  #187 (line in Coconut source)


@do  #194 (line in Coconut source)
async def runBenchmark(  #195 (line in Coconut source)
    bm: Benchmarkable,  #196 (line in Coconut source)
    time_limit: float  #197 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[Vector[Measured], float])]:  #198 (line in Coconut source)
    """
    runBenchmark :: Benchmarkable -> Double -> IO (Vector Measured, Double)
    -- does something once, twice, and so on, more and more times, until there
    --  are enough measurements and it has taken long enough
    """  #203 (line in Coconut source)
    await runBenchmarkable_(bm, 1)  #204 (line in Coconut source)
    await performGC  #205 (line in Coconut source)
    start = await getTime  #206 (line in Coconut source)

    @do  #208 (line in Coconut source)
    async def loop(  #209 (line in Coconut source)
        size: float,  #210 (line in Coconut source)
        over: float,  #211 (line in Coconut source)
        so_far: _coconut.typing.Sequence[Measured]  #212 (line in Coconut source)
        ) -> IO[(_coconut.typing.Tuple[Vector[Measured], float])]:  #213 (line in Coconut source)
        m, end = await measure(bm, int(size))  #214 (line in Coconut source)
        now_over = over + max(0.0, m.measTime - threshold)  #215 (line in Coconut source)
        if end - start >= time_limit and now_over > threshold * 10 and len(so_far) >= 4:  #216 (line in Coconut source)
            return pure((fromList(so_far), end - start))  #217 (line in Coconut source)
        return loop(_next_size(size), now_over, (*so_far, m))  #218 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(loop, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut, "Measured": lambda: Measured, "IO": lambda: IO, "Vector": lambda: Vector})  #208 (line in Coconut source)


    return loop(1.0, 0.0, ())  #220 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(runBenchmark)  #194 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def _next_size(size: float) -> float:  #223 (line in Coconut source)
    """5% more iterations, or however many are at least one more."""  #224 (line in Coconut source)
    while True:  #223 (line in Coconut source)
        _coconut_where_larger_0 = size * 1.05  #226 (line in Coconut source)


        if int(_coconut_where_larger_0) > int(size):  #225 (line in Coconut source)
            return _coconut_where_larger_0  #225 (line in Coconut source)
        try:  #225 (line in Coconut source)
            _coconut_tre_check_0 = _next_size is _coconut_recursive_func_0  #225 (line in Coconut source)
        except _coconut.NameError:  #225 (line in Coconut source)
            _coconut_tre_check_0 = False  #225 (line in Coconut source)
        if _coconut_tre_check_0:  #225 (line in Coconut source)
            (size,) = (_coconut_where_larger_0,)  #225 (line in Coconut source)
            continue  #225 (line in Coconut source)
        else:  #225 (line in Coconut source)
            return _coconut_tail_call_of(_next_size)(_coconut_where_larger_0)  #225 (line in Coconut source)
        return None  #223 (line in Coconut source)

_coconut_recursive_func_0 = _next_size  #223 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_size)  #223 (line in Coconut source)


__all__ = [  #229 (line in Coconut source)
    "initializeTime",  #230 (line in Coconut source)
    "getTime",  #231 (line in Coconut source)
    "getCPUTime",  #232 (line in Coconut source)
    "secs",  #233 (line in Coconut source)
    "measure",  #234 (line in Coconut source)
    "threshold",  #235 (line in Coconut source)
    "runBenchmarkable",  #236 (line in Coconut source)
    "runBenchmarkable_",  #237 (line in Coconut source)
    "runBenchmark"]  #238 (line in Coconut source)
