#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa99d2478

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Criterion/Main/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Criterion.Main: programs that measure how long things take (the criterion
package).

    def fib(n: int) -> int = n if n < 2 else fib(n - 1) + fib(n - 2)

    main = defaultMain([
        bgroup("fib", [bench(str(n), whnf(fib, n)) for n in (1, 5, 9, 11)]),
    ])

prints something like

    benchmarking fib/1
    time                 61.36 ns   (61.02 ns .. 61.85 ns)
                         1.000 R²   (0.999 R² .. 1.000 R²)
    mean                 61.23 ns   (61.09 ns .. 61.45 ns)
    std dev              584.1 ps   (386.4 ps .. 893.0 ps)

for each. The time comes from a linear regression over more and more
iterations, which leaves out what looking at the clock costs, and the ranges
are 95% confidence intervals, from resampling the measurements. An R² much
below 0.99 means that something else was going on.

--output report.html also draws all of it on a page, --json and --csv save the
results, and names (or --match glob "fib/*") choose which benchmarks to run;
--help has the rest. Test.Tasty.Bench is for benchmarks among a program's
tests.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #30 (line in Coconut source)
    import typing as T  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    try:  #30 (line in Coconut source)
        T = _coconut.typing  #30 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #30 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #30 (line in Coconut source)
from sys import stderr as _stderr  # NOQA (so that tests can replace it)  #31 (line in Coconut source)

from prelude.base.classes import fmap  #33 (line in Coconut source)
from prelude.base.classes import bind  #33 (line in Coconut source)
from prelude.base.classes import pure  #33 (line in Coconut source)
from prelude.base.do_notation import do  #34 (line in Coconut source)
from prelude.base.foldable import mapM_  #35 (line in Coconut source)
from prelude.base.io import IO  #36 (line in Coconut source)
from prelude.base.io import putStrLn  #36 (line in Coconut source)
from prelude.base.types import Either  #37 (line in Coconut source)
from prelude.base.types import Left  #37 (line in Coconut source)
from prelude.base.types import Right  #37 (line in Coconut source)
from prelude.base.types import Unit  #37 (line in Coconut source)
from prelude.Control.Monad import mapM  #38 (line in Coconut source)
from prelude.Control.Monad import when  #38 (line in Coconut source)
from prelude.Criterion.Internal import runAndAnalyse  #39 (line in Coconut source)
from prelude.Criterion.Internal import runFixedIters  #39 (line in Coconut source)
from prelude.Criterion.IO.Printf import printError  #40 (line in Coconut source)
from prelude.Criterion.IO.Printf import writeCsv  #40 (line in Coconut source)
from prelude.Criterion.Main.Options import Glob  #41 (line in Coconut source)
from prelude.Criterion.Main.Options import IPattern  #41 (line in Coconut source)
from prelude.Criterion.Main.Options import List  #41 (line in Coconut source)
from prelude.Criterion.Main.Options import MatchType  #41 (line in Coconut source)
from prelude.Criterion.Main.Options import Mode  #41 (line in Coconut source)
from prelude.Criterion.Main.Options import Pattern  #41 (line in Coconut source)
from prelude.Criterion.Main.Options import Prefix  #41 (line in Coconut source)
from prelude.Criterion.Main.Options import Run  #41 (line in Coconut source)
from prelude.Criterion.Main.Options import RunIters  #41 (line in Coconut source)
from prelude.Criterion.Main.Options import Version  #41 (line in Coconut source)
from prelude.Criterion.Main.Options import defaultConfig  #41 (line in Coconut source)
from prelude.Criterion.Main.Options import describe  #41 (line in Coconut source)
from prelude.Criterion.Main.Options import versionInfo  #41 (line in Coconut source)
from prelude.Criterion.Monad import withConfig  #56 (line in Coconut source)
from prelude.Criterion.Types import Benchmark  #57 (line in Coconut source)
from prelude.Criterion.Types import Benchmarkable  #57 (line in Coconut source)
from prelude.Criterion.Types import Config  #57 (line in Coconut source)
from prelude.Criterion.Types import bench  #57 (line in Coconut source)
from prelude.Criterion.Types import benchNames  #57 (line in Coconut source)
from prelude.Criterion.Types import bgroup  #57 (line in Coconut source)
from prelude.Criterion.Types import env  #57 (line in Coconut source)
from prelude.Criterion.Types import envWithCleanup  #57 (line in Coconut source)
from prelude.Criterion.Types import nf  #57 (line in Coconut source)
from prelude.Criterion.Types import nfAppIO  #57 (line in Coconut source)
from prelude.Criterion.Types import nfIO  #57 (line in Coconut source)
from prelude.Criterion.Types import perBatchEnv  #57 (line in Coconut source)
from prelude.Criterion.Types import perBatchEnvWithCleanup  #57 (line in Coconut source)
from prelude.Criterion.Types import perRunEnv  #57 (line in Coconut source)
from prelude.Criterion.Types import perRunEnvWithCleanup  #57 (line in Coconut source)
from prelude.Criterion.Types import toBenchmarkable  #57 (line in Coconut source)
from prelude.Criterion.Types import whnf  #57 (line in Coconut source)
from prelude.Criterion.Types import whnfAppIO  #57 (line in Coconut source)
from prelude.Criterion.Types import whnfIO  #57 (line in Coconut source)
from prelude.Options.Applicative import execParser  #78 (line in Coconut source)
from prelude.System.Environment import getProgName  #79 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #80 (line in Coconut source)
from prelude.System.Exit import exitWith  #80 (line in Coconut source)
from prelude.System.FilePath.Glob import compDefault  #81 (line in Coconut source)
from prelude.System.FilePath.Glob import match  #81 (line in Coconut source)
from prelude.System.FilePath.Glob import tryCompileWith  #81 (line in Coconut source)


if TYPE_CHECKING:  #84 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    def makeMatcher(matchType: MatchType, names: _coconut.typing.Sequence[str]) -> Either[str, _coconut.typing.Callable[[str], bool]]:  #84 (line in Coconut source)
        """
    makeMatcher :: MatchType -> [String] -> Either String (String -> Bool)
    -- whether a benchmark's name is one of those asked for (all of them, if
    --  there aren't any)
    """  #84 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #84 (line in Coconut source)
            if _coconut.isinstance(names, _coconut.tuple) and _coconut.len(names) == 0:  #84 (line in Coconut source)
                pass  #84 (line in Coconut source)
            else:  #84 (line in Coconut source)
                _coconut.match_unhandled(names)  #84 (line in Coconut source)
                if _coconut.isinstance(matchType, _coconut.unhandled_data_type(Prefix, 0)[0] or Prefix) or _coconut.isinstance(matchType, _coconut.unhandled_data_type(Pattern, 0)[0] or Pattern) or _coconut.isinstance(matchType, _coconut.unhandled_data_type(IPattern, 0)[0] or IPattern) or _coconut.isinstance(matchType, _coconut.unhandled_data_type(Glob, 0)[0] or Glob):  #84 (line in Coconut source)
                    pass  #84 (line in Coconut source)
                else:  #84 (line in Coconut source)
                    _coconut.match_must_be_total(matchType)  #84 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Prefix, 'Prefix', 0)  # type: _coconut_matched_fields  #92 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Pattern, 'Pattern', 0)  # type: _coconut_matched_fields  #93 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, IPattern, 'IPattern', 0)  # type: _coconut_matched_fields  #94 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Glob, 'Glob', 0)  # type: _coconut_matched_fields  #97 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((names,)))  #91 (line in Coconut source)
        if _coconut.isinstance(names, _coconut.abc.Sequence) and not _coconut.isinstance(names, (_coconut.str, _coconut.bytes)) and _coconut.len(names) == 0:  #91 (line in Coconut source)
            return Right(const(True))  #91 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Prefix, _coconut.typing.cast(Prefix, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #92 (line in Coconut source)
        if _coconut.is_instance(matchType, _coconut_case_instance_0):  #92 (line in Coconut source)
            return Right(lambda name: name.startswith(tuple(names)))  #92 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Pattern, _coconut.typing.cast(Pattern, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #93 (line in Coconut source)
        if _coconut.is_instance(matchType, _coconut_case_instance_1):  #93 (line in Coconut source)
            return Right(lambda name: any((part in name for part in names)))  #93 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(IPattern, _coconut.typing.cast(IPattern, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #94 (line in Coconut source)
        if _coconut.is_instance(matchType, _coconut_case_instance_2):  #94 (line in Coconut source)
            return Right(  #94 (line in Coconut source)
                lambda name: any((part.lower() in name.lower() for part in names)))  #95 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Glob, _coconut.typing.cast(Glob, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #97 (line in Coconut source)
        if _coconut.is_instance(matchType, _coconut_case_instance_3):  #97 (line in Coconut source)
            return fmap(  #97 (line in Coconut source)
                lambda patterns: lambda name: any((match(p, name) for p in patterns)),  #98 (line in Coconut source)
                mapM(_coconut_partial(tryCompileWith, compDefault._replace(errorRecovery=False)), names))  #99 (line in Coconut source)


        raise _coconut.NotImplementedError  #84 (line in Coconut source)
else:  #84 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    @_coconut_match_params('1 matchType, names', {"matchType": 'MatchType', "names": '_coconut.typing.Sequence[str]', "return": 'Either[str, _coconut.typing.Callable[[str], bool]]'})  #84 (line in Coconut source)
    def makeMatcher(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #84 (line in Coconut source)
        """
    makeMatcher :: MatchType -> [String] -> Either String (String -> Bool)
    -- whether a benchmark's name is one of those asked for (all of them, if
    --  there aren't any)
    """  #84 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #84 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #84 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #84 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #84 (line in Coconut source)
        if not _coconut_match_check_0:  #91 (line in Coconut source)
            if _coconut_match_args_len == 2:  #91 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #91 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 0):  #91 (line in Coconut source)
                    if not _coconut_match_kwargs:  #91 (line in Coconut source)
                        _coconut_match_check_0 = True  #91 (line in Coconut source)
            if _coconut_match_check_0:  #91 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #91 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #91 (line in Coconut source)

                return _coconut_tail_call_of(Right)(const(True))  #91 (line in Coconut source)

        if not _coconut_match_check_0:  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #92 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("names" in _coconut_match_kwargs)):  #92 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #92 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("names")  #92 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Prefix if TYPE_CHECKING or _coconut_type(Prefix) is _coconut_type else _coconut_checkable(Prefix)):  #92 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, Prefix, 'Prefix', 0)  # type: _coconut_matched_fields  #92 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_match_temp_2  #92 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_0 = True  #92 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #92 (line in Coconut source)
                        _coconut_match_check_0 = None  #92 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, Prefix, 'Prefix', 0, ())  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)
                names = _coconut_match_set_name_names  #92 (line in Coconut source)

                return _coconut_tail_call_of(Right)(lambda name: name.startswith(tuple(names)))  #92 (line in Coconut source)

        if not _coconut_match_check_0:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #93 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("names" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #93 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("names")  #93 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Pattern if TYPE_CHECKING or _coconut_type(Pattern) is _coconut_type else _coconut_checkable(Pattern)):  #93 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_4, Pattern, 'Pattern', 0)  # type: _coconut_matched_fields  #93 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_match_temp_5  #93 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #93 (line in Coconut source)
                        if not _coconut_match_kwargs:  #93 (line in Coconut source)
                            _coconut_match_check_0 = True  #93 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #93 (line in Coconut source)
                        _coconut_match_check_0 = None  #93 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Pattern, 'Pattern', 0, ())  #93 (line in Coconut source)
            if _coconut_match_check_0:  #93 (line in Coconut source)
                names = _coconut_match_set_name_names  #93 (line in Coconut source)

                return _coconut_tail_call_of(Right)(lambda name: any((part in name for part in names)))  #93 (line in Coconut source)

        if not _coconut_match_check_0:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #94 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("names" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #94 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("names")  #94 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, IPattern if TYPE_CHECKING or _coconut_type(IPattern) is _coconut_type else _coconut_checkable(IPattern)):  #94 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, IPattern, 'IPattern', 0)  # type: _coconut_matched_fields  #94 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_match_temp_8  #94 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_0 = True  #94 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #94 (line in Coconut source)
                        _coconut_match_check_0 = None  #94 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_7, IPattern, 'IPattern', 0, ())  #94 (line in Coconut source)
            if _coconut_match_check_0:  #94 (line in Coconut source)
                names = _coconut_match_set_name_names  #94 (line in Coconut source)

                return _coconut_tail_call_of(Right)(  #94 (line in Coconut source)
                    lambda name: any((part.lower() in name.lower() for part in names)))  #95 (line in Coconut source)

        if not _coconut_match_check_0:  #97 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #97 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("names" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #97 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("names")  #97 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Glob if TYPE_CHECKING or _coconut_type(Glob) is _coconut_type else _coconut_checkable(Glob)):  #97 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_10, Glob, 'Glob', 0)  # type: _coconut_matched_fields  #97 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_match_temp_11  #97 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #97 (line in Coconut source)
                        if not _coconut_match_kwargs:  #97 (line in Coconut source)
                            _coconut_match_check_0 = True  #97 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #97 (line in Coconut source)
                        _coconut_match_check_0 = None  #97 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, Glob, 'Glob', 0, ())  #97 (line in Coconut source)
            if _coconut_match_check_0:  #97 (line in Coconut source)
                names = _coconut_match_set_name_names  #97 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(  #97 (line in Coconut source)
                    lambda patterns: lambda name: any((match(p, name) for p in patterns)),  #98 (line in Coconut source)
                    mapM(_coconut_partial(tryCompileWith, compDefault._replace(errorRecovery=False)), names))  #99 (line in Coconut source)



        if not _coconut_match_check_0:  #84 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def makeMatcher', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #84 (line in Coconut source)




@do  #103 (line in Coconut source)
@_coconut_lazy_annotated  #104 (line in Coconut source)
async def _select(  #104 (line in Coconut source)
    matchType: MatchType,  #105 (line in Coconut source)
    names: _coconut.typing.Sequence[str],  #106 (line in Coconut source)
    benchmark: Benchmark  #107 (line in Coconut source)
    ) -> IO[_coconut.typing.Callable[[str], bool]]:  #108 (line in Coconut source)
    _coconut_case_match_to_0 = makeMatcher(matchType, names)  #109 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #110 (line in Coconut source)
    if TYPE_CHECKING:  #110 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #110 (line in Coconut source)
        _coconut_match_set_name_err = _coconut.unmatched  #110 (line in Coconut source)
        err = _coconut.unmatched  #110 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #110 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #110 (line in Coconut source)
        if _coconut_match_temp_13 is not None:  #110 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_13[0]  #110 (line in Coconut source)
            _coconut_case_match_check_0 = True  #110 (line in Coconut source)
    if _coconut_case_match_check_0:  #110 (line in Coconut source)
        err = _coconut_match_set_name_err  #110 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #110 (line in Coconut source)
        return _parse_error(err)  #111 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #112 (line in Coconut source)
        if TYPE_CHECKING:  #112 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #112 (line in Coconut source)
            _coconut_match_set_name_is_wanted = _coconut.unmatched  #112 (line in Coconut source)
            is_wanted = _coconut.unmatched  #112 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #112 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #112 (line in Coconut source)
                _coconut_match_set_name_is_wanted = _coconut_match_temp_14[0]  #112 (line in Coconut source)
                _coconut_case_match_check_0 = True  #112 (line in Coconut source)
        if _coconut_case_match_check_0:  #112 (line in Coconut source)
            is_wanted = _coconut_match_set_name_is_wanted  #112 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #112 (line in Coconut source)
            await when(  #113 (line in Coconut source)
                bool(names) and not any(map(is_wanted, benchNames(benchmark))),  #114 (line in Coconut source)
                _parse_error("none of the specified names matches a benchmark"))  #115 (line in Coconut source)
            return pure(is_wanted)  #117 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #109 (line in Coconut source)
        if TYPE_CHECKING:  #109 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #109 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #109 (line in Coconut source)
                _coconut.match_already_handled()  #109 (line in Coconut source)
            else:  #109 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #109 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #109 (line in Coconut source)


@do  #120 (line in Coconut source)
@_coconut_lazy_annotated  #121 (line in Coconut source)
async def _parse_error(message: str) -> IO[T.Any]:  #121 (line in Coconut source)
    await printError("Error: %s\n", message)  #122 (line in Coconut source)
    name = await getProgName  #123 (line in Coconut source)
    await printError("Run \"%s --help\" for usage information\n", name)  #124 (line in Coconut source)
    return exitWith(ExitFailure(64))  #125 (line in Coconut source)



if TYPE_CHECKING:  #128 (line in Coconut source)
    @_coconut_tco  #128 (line in Coconut source)
    def runMode(mode: Mode, benchmarks: _coconut.typing.Iterable[Benchmark]) -> IO[Unit]:  #128 (line in Coconut source)
        """
    runMode :: Mode -> [Benchmark] -> IO ()
    """  #128 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #128 (line in Coconut source)
            if _coconut.isinstance(mode, _coconut.unhandled_data_type(List, 0)[0] or List) or _coconut.isinstance(mode, _coconut.unhandled_data_type(Version, 0)[0] or Version) or _coconut.isinstance(mode, _coconut.unhandled_data_type(RunIters, 4)[0] or RunIters) or _coconut.isinstance(mode, _coconut.unhandled_data_type(Run, 3)[0] or Run):  #128 (line in Coconut source)
                pass  #128 (line in Coconut source)
            else:  #128 (line in Coconut source)
                _coconut.match_must_be_total(mode)  #128 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, List, 'List', 0)  # type: _coconut_matched_fields  #133 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Version, 'Version', 0)  # type: _coconut_matched_fields  #136 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, RunIters, 'RunIters', 4)  # type: _coconut_matched_fields  #137 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Run, 'Run', 3)  # type: _coconut_matched_fields  #142 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(List, _coconut.typing.cast(List, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #133 (line in Coconut source)
        if _coconut.is_instance(mode, _coconut_case_instance_4):  #133 (line in Coconut source)
            return mapM_(  #133 (line in Coconut source)
                putStrLn, sorted((name for b in benchmarks for name in benchNames(b))))  #134 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Version, _coconut.typing.cast(Version, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #136 (line in Coconut source)
        if _coconut.is_instance(mode, _coconut_case_instance_5):  #136 (line in Coconut source)
            return putStrLn(versionInfo)  #136 (line in Coconut source)
        if _coconut.isinstance(mode, RunIters):  #137 (line in Coconut source)
            _coconut_case_config_0 = _coconut.data_fields_tuple(_coconut.fields_of(RunIters)(mode))[0]  #137 (line in Coconut source)
            iters = _coconut.data_fields_tuple(_coconut.fields_of(RunIters)(mode))[1]  #137 (line in Coconut source)
            _coconut_case_matchType_0 = _coconut.data_fields_tuple(_coconut.fields_of(RunIters)(mode))[2]  #137 (line in Coconut source)
            _coconut_case_names_0 = _coconut.data_fields_tuple(_coconut.fields_of(RunIters)(mode))[3]  #137 (line in Coconut source)
            _coconut_where_group_0 = bgroup("", benchmarks)  #141 (line in Coconut source)
            return (bind)(_select(_coconut_case_matchType_0, _coconut_case_names_0, _coconut_where_group_0),  #138 (line in Coconut source)
                (lambda select: withConfig(_coconut_case_config_0, runFixedIters(iters, select, _coconut_where_group_0))))  #139 (line in Coconut source)

        if _coconut.isinstance(mode, Run):  #142 (line in Coconut source)
            _coconut_case_config_1 = _coconut.data_fields_tuple(_coconut.fields_of(Run)(mode))[0]  #142 (line in Coconut source)
            _coconut_case_matchType_1 = _coconut.data_fields_tuple(_coconut.fields_of(Run)(mode))[1]  #142 (line in Coconut source)
            _coconut_case_names_1 = _coconut.data_fields_tuple(_coconut.fields_of(Run)(mode))[2]  #142 (line in Coconut source)
            _coconut_where_group_1 = bgroup("", benchmarks)  #149 (line in Coconut source)


            return (bind)(_select(_coconut_case_matchType_1, _coconut_case_names_1, _coconut_where_group_1), (lambda select: withConfig(_coconut_case_config_1, ((bind)(  #143 (line in Coconut source)
                writeCsv(  #144 (line in Coconut source)
                    ("Name", "Mean", "MeanLB", "MeanUB", "Stddev", "StddevLB", "StddevUB")),  #145 (line in Coconut source)
                (lambda _: runAndAnalyse(select, _coconut_where_group_1)))))))  #147 (line in Coconut source)

        raise _coconut.NotImplementedError  #128 (line in Coconut source)
else:  #128 (line in Coconut source)
    @_coconut_tco  #128 (line in Coconut source)
    @_coconut_match_params('1 mode, benchmarks', {"mode": 'Mode', "benchmarks": '_coconut.typing.Iterable[Benchmark]', "return": 'IO[Unit]'})  #128 (line in Coconut source)
    def runMode(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #128 (line in Coconut source)
        """
    runMode :: Mode -> [Benchmark] -> IO ()
    """  #128 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #128 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #128 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #128 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #128 (line in Coconut source)
        if not _coconut_match_check_1:  #133 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #133 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("benchmarks" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #133 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("benchmarks")  #133 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, List if TYPE_CHECKING or _coconut_type(List) is _coconut_type else _coconut_checkable(List)):  #133 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_15, List, 'List', 0)  # type: _coconut_matched_fields  #133 (line in Coconut source)
                    _coconut_match_set_name_benchmarks = _coconut_match_temp_16  #133 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #133 (line in Coconut source)
                        if not _coconut_match_kwargs:  #133 (line in Coconut source)
                            _coconut_match_check_1 = True  #133 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #133 (line in Coconut source)
                        _coconut_match_check_1 = None  #133 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_15, List, 'List', 0, ())  #133 (line in Coconut source)
            if _coconut_match_check_1:  #133 (line in Coconut source)
                benchmarks = _coconut_match_set_name_benchmarks  #133 (line in Coconut source)

                return _coconut_tail_call_of(mapM_)(  #133 (line in Coconut source)
                    putStrLn, sorted((name for b in benchmarks for name in benchNames(b))))  #134 (line in Coconut source)

        if not _coconut_match_check_1:  #136 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #136 (line in Coconut source)
            if _coconut_match_args_len == 2:  #136 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #136 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Version if TYPE_CHECKING or _coconut_type(Version) is _coconut_type else _coconut_checkable(Version)):  #136 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Version, 'Version', 0)  # type: _coconut_matched_fields  #136 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #136 (line in Coconut source)
                        if not _coconut_match_kwargs:  #136 (line in Coconut source)
                            _coconut_match_check_1 = True  #136 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #136 (line in Coconut source)
                        _coconut_match_check_1 = None  #136 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_18, Version, 'Version', 0, ())  #136 (line in Coconut source)
            if _coconut_match_check_1:  #136 (line in Coconut source)

                return _coconut_tail_call_of(putStrLn)(versionInfo)  #136 (line in Coconut source)

        if not _coconut_match_check_1:  #137 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #137 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("benchmarks" in _coconut_match_kwargs)):  #137 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #137 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("benchmarks")  #137 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, RunIters if TYPE_CHECKING or _coconut_type(RunIters) is _coconut_type else _coconut_checkable(RunIters)):  #137 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_20, RunIters, 'RunIters', 4)  # type: _coconut_matched_fields  #137 (line in Coconut source)
                    _coconut_match_set_name_benchmarks = _coconut_match_temp_21  #137 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #137 (line in Coconut source)
                        _coconut_match_set_name_config = _coconut_match_temp_22[0]  #137 (line in Coconut source)
                        _coconut_match_set_name_iters = _coconut_match_temp_22[1]  #137 (line in Coconut source)
                        _coconut_match_set_name_matchType = _coconut_match_temp_22[2]  #137 (line in Coconut source)
                        _coconut_match_set_name_names = _coconut_match_temp_22[3]  #137 (line in Coconut source)
                        if not _coconut_match_kwargs:  #137 (line in Coconut source)
                            _coconut_match_check_1 = True  #137 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #137 (line in Coconut source)
                        _coconut_match_check_1 = None  #137 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_20, RunIters, 'RunIters', 4, ())  #137 (line in Coconut source)
            if _coconut_match_check_1:  #137 (line in Coconut source)
                config = _coconut_match_set_name_config  #137 (line in Coconut source)
                iters = _coconut_match_set_name_iters  #137 (line in Coconut source)
                matchType = _coconut_match_set_name_matchType  #137 (line in Coconut source)
                names = _coconut_match_set_name_names  #137 (line in Coconut source)
                benchmarks = _coconut_match_set_name_benchmarks  #137 (line in Coconut source)

                _coconut_where_group_0 = bgroup("", benchmarks)  #141 (line in Coconut source)
                return _coconut_tail_call_of((bind))(_select(matchType, names, _coconut_where_group_0),  #138 (line in Coconut source)
                    (lambda select: withConfig(config, runFixedIters(iters, select, _coconut_where_group_0))))  #139 (line in Coconut source)


        if not _coconut_match_check_1:  #142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #142 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("benchmarks" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #142 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("benchmarks")  #142 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Run if TYPE_CHECKING or _coconut_type(Run) is _coconut_type else _coconut_checkable(Run)):  #142 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_23, Run, 'Run', 3)  # type: _coconut_matched_fields  #142 (line in Coconut source)
                    _coconut_match_set_name_benchmarks = _coconut_match_temp_24  #142 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #142 (line in Coconut source)
                        _coconut_match_set_name_config = _coconut_match_temp_25[0]  #142 (line in Coconut source)
                        _coconut_match_set_name_matchType = _coconut_match_temp_25[1]  #142 (line in Coconut source)
                        _coconut_match_set_name_names = _coconut_match_temp_25[2]  #142 (line in Coconut source)
                        if not _coconut_match_kwargs:  #142 (line in Coconut source)
                            _coconut_match_check_1 = True  #142 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #142 (line in Coconut source)
                        _coconut_match_check_1 = None  #142 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_23, Run, 'Run', 3, ())  #142 (line in Coconut source)
            if _coconut_match_check_1:  #142 (line in Coconut source)
                config = _coconut_match_set_name_config  #142 (line in Coconut source)
                matchType = _coconut_match_set_name_matchType  #142 (line in Coconut source)
                names = _coconut_match_set_name_names  #142 (line in Coconut source)
                benchmarks = _coconut_match_set_name_benchmarks  #142 (line in Coconut source)

                _coconut_where_group_1 = bgroup("", benchmarks)  #149 (line in Coconut source)


                return _coconut_tail_call_of((bind))(  #147 (line in Coconut source)
                    _select(matchType, names, _coconut_where_group_1), (lambda select: withConfig(config, ((bind)(  #143 (line in Coconut source)
                    writeCsv(  #144 (line in Coconut source)
                        ("Name", "Mean", "MeanLB", "MeanUB", "Stddev", "StddevLB", "StddevUB")),  #145 (line in Coconut source)
                    (lambda _: runAndAnalyse(select, _coconut_where_group_1)))))))  #147 (line in Coconut source)


        if not _coconut_match_check_1:  #128 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def runMode', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #128 (line in Coconut source)




@_coconut_tco  #152 (line in Coconut source)
def defaultMainWith(config: Config, benchmarks: _coconut.typing.Iterable[Benchmark]) -> IO[Unit]:  #152 (line in Coconut source)
    """
    defaultMainWith :: Config -> [Benchmark] -> IO ()
    -- with other defaults: defaultConfig._replace(timeLimit=1)
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of((bind))(execParser(describe(config)), (lambda mode: runMode(mode, tuple(benchmarks))))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultMainWith)  #152 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def defaultMain(benchmarks: _coconut.typing.Iterable[Benchmark]) -> IO[Unit]:  #160 (line in Coconut source)
    """
    defaultMain :: [Benchmark] -> IO ()
    -- does what the program's arguments ask for
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(defaultMainWith)(defaultConfig, benchmarks)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultMain)  #160 (line in Coconut source)


__all__ = [  #168 (line in Coconut source)
    "Benchmark",  #169 (line in Coconut source)
    "Benchmarkable",  #170 (line in Coconut source)
    "Config",  #171 (line in Coconut source)
    "bench",  #172 (line in Coconut source)
    "benchNames",  #173 (line in Coconut source)
    "bgroup",  #174 (line in Coconut source)
    "env",  #175 (line in Coconut source)
    "envWithCleanup",  #176 (line in Coconut source)
    "nf",  #177 (line in Coconut source)
    "nfAppIO",  #178 (line in Coconut source)
    "nfIO",  #179 (line in Coconut source)
    "perBatchEnv",  #180 (line in Coconut source)
    "perBatchEnvWithCleanup",  #181 (line in Coconut source)
    "perRunEnv",  #182 (line in Coconut source)
    "perRunEnvWithCleanup",  #183 (line in Coconut source)
    "toBenchmarkable",  #184 (line in Coconut source)
    "whnf",  #185 (line in Coconut source)
    "whnfAppIO",  #186 (line in Coconut source)
    "whnfIO",  #187 (line in Coconut source)
    "defaultConfig",  #188 (line in Coconut source)
    "makeMatcher",  #189 (line in Coconut source)
    "runMode",  #190 (line in Coconut source)
    "defaultMainWith",  #191 (line in Coconut source)
    "defaultMain"]  #192 (line in Coconut source)
