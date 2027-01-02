#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x473e1fc8

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Criterion/IO/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Criterion.IO: files of results, which `--json` and `--raw` write.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
import struct as _struct  #6 (line in Coconut source)

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import either  #11 (line in Coconut source)
from prelude.Control.Monad import when  #12 (line in Coconut source)
from prelude.Criterion.Types import Report  #13 (line in Coconut source)
from prelude.Data.Aeson import eitherDecodeFileStrict  #14 (line in Coconut source)
from prelude.Data.Aeson import encodeFile  #14 (line in Coconut source)
from prelude.Data.Binary import encode as _encode  #15 (line in Coconut source)
from prelude.Data.Binary.Get import Get  #16 (line in Coconut source)
from prelude.Data.Binary.Get import isEmpty  #16 (line in Coconut source)
from prelude.Data.Binary.Get import runGetOrFail  #16 (line in Coconut source)
from prelude.Data.Binary import get as _get  #17 (line in Coconut source)
from prelude.Data.ByteString import readFile as _readFile  #18 (line in Coconut source)
from prelude.Data.ByteString import writeFile as _writeFile  #18 (line in Coconut source)
from prelude.System.IO import hPutStrLn  #19 (line in Coconut source)
from prelude.System.IO import stderr  #19 (line in Coconut source)
from prelude.typevars import TypeForm  #20 (line in Coconut source)


#: headerRoot :: String
headerRoot = "criterion"  #24 (line in Coconut source)

_version = (1, 6, 5, 0)  #26 (line in Coconut source)

#: critVersion :: String
#: -- of the Haskell package that the files are like
critVersion = ".".join(_coconut.map(str, _version))  #30 (line in Coconut source)

#: header :: ByteString
#: -- what a file of records starts with
header = headerRoot.encode() + _struct.pack(">4H", *_version)  #34 (line in Coconut source)

if TYPE_CHECKING:  #36 (line in Coconut source)
    ReportFileContents = _coconut.TypeAliasType("ReportFileContents", '(_coconut.typing.Tuple[str, str, T.List[Report]])')  # type: _coconut.typing.TypeAlias  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    ReportFileContents = _coconut_type_alias('ReportFileContents', '(_coconut.typing.Tuple[str, str, T.List[Report]])', _coconut.globals())  #36 (line in Coconut source)



@_coconut_tco  #39 (line in Coconut source)
def writeRecords(path: str, records: _coconut.typing.Iterable[T.Any]) -> IO[Unit]:  #39 (line in Coconut source)
    """
    writeRecords :: Binary a => FilePath -> [a] -> IO ()
    """  #42 (line in Coconut source)
    return _coconut_tail_call_of(_writeFile)(path, header + b"".join(map(_encode, records)))  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeRecords)  #39 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #46 (line in Coconut source)

@_coconut_tco  #50 (line in Coconut source)
def readRecords(tp: TypeForm[_coconut_typevar_A_0], path: str) -> IO[Either[str, T.List[_coconut_typevar_A_0]]]:  #46 (line in Coconut source)
    """
    readRecords :: Binary a => FilePath -> IO (Either String [a])
    -- given their type, such as Report
    """  #50 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(_records, tp), _readFile(path))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readRecords)  #46 (line in Coconut source)


if TYPE_CHECKING:  #54 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    def _records(tp: T.Any, contents: bytes) -> Either[str, T.List[T.Any]]:  #54 (line in Coconut source)

        _coconut_case_tp_0 = tp  #56 (line in Coconut source)
        if contents.startswith(header):  #56 (line in Coconut source)
            if TYPE_CHECKING:  #57 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(Left(err)) for [_coconut_wildcard, _coconut_wildcard, err] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #58 (line in Coconut source)
            else:  #57 (line in Coconut source)
                @_coconut_tco  #57 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #57 (line in Coconut source)
                def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)
                    if TYPE_CHECKING:  #57 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut.unmatched  #57 (line in Coconut source)
                        err = _coconut.unmatched  #58 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #58 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #57 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((_, _, err))', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #57 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 3)):  #57 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((_, _, err))', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_0[2]  #57 (line in Coconut source)
                    if _coconut_match_kwargs:  #57 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((_, _, err))', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                    err = _coconut_match_set_name_err  #57 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #57 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, _, err))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #57 (line in Coconut source)
                    return _coconut_tail_call_of(Left)(err)  #58 (line in Coconut source)

            if TYPE_CHECKING:  #57 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(Right(xs)) for [_coconut_wildcard, _coconut_wildcard, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #59 (line in Coconut source)
            else:  #57 (line in Coconut source)
                @_coconut_tco  #57 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #57 (line in Coconut source)
                def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)
                    if TYPE_CHECKING:  #57 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut.unmatched  #57 (line in Coconut source)
                        xs = _coconut.unmatched  #59 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #59 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #57 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((_, _, xs))', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #57 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 3)):  #57 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((_, _, xs))', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_1[2]  #57 (line in Coconut source)
                    if _coconut_match_kwargs:  #57 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((_, _, xs))', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #57 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #57 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, _, xs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #57 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(xs)  #59 (line in Coconut source)

            return either(  #57 (line in Coconut source)
                (((lambda _coconut_lambda_arg_0: ([(Left(err)) for [_coconut_wildcard, _coconut_wildcard, err] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #58 (line in Coconut source)
                (((lambda _coconut_lambda_arg_0: ([(Right(xs)) for [_coconut_wildcard, _coconut_wildcard, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)),  #59 (line in Coconut source)
                runGetOrFail(_all_of(_coconut_case_tp_0), contents[len(header):]))  #60 (line in Coconut source)
        return Left(f"unexpected header, expected criterion version: {critVersion}")  #62 (line in Coconut source)


else:  #54 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    @_coconut_match_params('0 tp, contents', {"tp": 'T.Any', "contents": 'bytes', "return": 'Either[str, T.List[T.Any]]'})  #54 (line in Coconut source)
    def _records(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #54 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #54 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #54 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #54 (line in Coconut source)
        if not _coconut_match_check_0:  #56 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("contents" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #56 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("contents")  #56 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_2  #56 (line in Coconut source)
                _coconut_match_set_name_contents = _coconut_match_temp_3  #56 (line in Coconut source)
                if not _coconut_match_kwargs:  #56 (line in Coconut source)
                    _coconut_match_check_0 = True  #56 (line in Coconut source)
            if _coconut_match_check_0:  #56 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #56 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #56 (line in Coconut source)
                if contents.startswith(header):  #56 (line in Coconut source)

                    if TYPE_CHECKING:  #57 (line in Coconut source)
                        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(Left(err)) for [_coconut_wildcard, _coconut_wildcard, err] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #58 (line in Coconut source)
                    else:  #57 (line in Coconut source)
                        @_coconut_tco  #57 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #57 (line in Coconut source)
                        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)
                            if TYPE_CHECKING:  #57 (line in Coconut source)
                                _coconut_match_set_name_err = _coconut.unmatched  #57 (line in Coconut source)
                                err = _coconut.unmatched  #58 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #58 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
                            if not (_coconut_match_args_len == 1):  #57 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((_, _, err))', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                            _coconut_match_temp_0 = _coconut_match_args[0]  #57 (line in Coconut source)
                            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 3)):  #57 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((_, _, err))', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                            _coconut_match_set_name_err = _coconut_match_temp_0[2]  #57 (line in Coconut source)
                            if _coconut_match_kwargs:  #57 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((_, _, err))', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                            err = _coconut_match_set_name_err  #57 (line in Coconut source)
                            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #57 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, _, err))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #57 (line in Coconut source)
                            return _coconut_tail_call_of(Left)(err)  #58 (line in Coconut source)

                    if TYPE_CHECKING:  #57 (line in Coconut source)
                        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(Right(xs)) for [_coconut_wildcard, _coconut_wildcard, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #59 (line in Coconut source)
                    else:  #57 (line in Coconut source)
                        @_coconut_tco  #57 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #57 (line in Coconut source)
                        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)
                            if TYPE_CHECKING:  #57 (line in Coconut source)
                                _coconut_match_set_name_xs = _coconut.unmatched  #57 (line in Coconut source)
                                xs = _coconut.unmatched  #59 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #59 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
                            if not (_coconut_match_args_len == 1):  #57 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((_, _, xs))', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut_match_args[0]  #57 (line in Coconut source)
                            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 3)):  #57 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((_, _, xs))', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_1[2]  #57 (line in Coconut source)
                            if _coconut_match_kwargs:  #57 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((_, _, xs))', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                            xs = _coconut_match_set_name_xs  #57 (line in Coconut source)
                            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #57 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, _, xs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #57 (line in Coconut source)
                            return _coconut_tail_call_of(Right)(xs)  #59 (line in Coconut source)

                    return _coconut_tail_call_of(either)(  #57 (line in Coconut source)
                        (((lambda _coconut_lambda_arg_0: ([(Left(err)) for [_coconut_wildcard, _coconut_wildcard, err] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #58 (line in Coconut source)
                        (((lambda _coconut_lambda_arg_0: ([(Right(xs)) for [_coconut_wildcard, _coconut_wildcard, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)),  #59 (line in Coconut source)
                        runGetOrFail(_all_of(tp), contents[len(header):]))  #60 (line in Coconut source)
                else:  #56 (line in Coconut source)
                    _coconut_match_check_0 = False  #56 (line in Coconut source)

        if not _coconut_match_check_0:  #62 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #62 (line in Coconut source)
            if _coconut_match_args_len == 2:  #62 (line in Coconut source)
                if not _coconut_match_kwargs:  #62 (line in Coconut source)
                    _coconut_match_check_0 = True  #62 (line in Coconut source)
            if _coconut_match_check_0:  #62 (line in Coconut source)

                return _coconut_tail_call_of(Left)(f"unexpected header, expected criterion version: {critVersion}")  #62 (line in Coconut source)



        if _coconut_match_check_0 is False:  #54 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _records', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)




@do  #65 (line in Coconut source)
@_coconut_lazy_annotated  #66 (line in Coconut source)
async def _all_of(tp: T.Any, so_far: T.Tuple[T.Any, ...]=()) -> Get[T.List[T.Any]]:  #66 (line in Coconut source)
    done = await isEmpty  #67 (line in Coconut source)
    if done:  #68 (line in Coconut source)
        return pure(list(so_far))  #69 (line in Coconut source)
    x = await _get(tp)  #70 (line in Coconut source)
    return _all_of(tp, (*so_far, x))  #71 (line in Coconut source)



@_coconut_tco  #74 (line in Coconut source)
def writeJSONReports(path: str, reports: _coconut.typing.Sequence[Report]) -> IO[Unit]:  #74 (line in Coconut source)
    """
    writeJSONReports :: FilePath -> [Report] -> IO ()
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(encodeFile)(path, (headerRoot, critVersion, reports))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeJSONReports)  #74 (line in Coconut source)


@do  #81 (line in Coconut source)
@_coconut_lazy_annotated  #82 (line in Coconut source)
async def readJSONReports(path: str) -> IO[Either[str, ReportFileContents]]:  #82 (line in Coconut source)
    """
    readJSONReports :: FilePath -> IO (Either String ReportFileContents)
    -- warns if they're from another version
    """  #86 (line in Coconut source)
    contents = await eitherDecodeFileStrict(ReportFileContents, path)  #87 (line in Coconut source)
    found = either(const((headerRoot, critVersion)), (_coconut.operator.itemgetter((_coconut.slice(None, 2)))), contents)  #88 (line in Coconut source)
    await when(found != (headerRoot, critVersion), hPutStrLn(  #89 (line in Coconut source)
        stderr,  #90 (line in Coconut source)
        f"Warning, readJSONReports: mismatched header, expected {(headerRoot, critVersion)} received {found}"))  #91 (line in Coconut source)
    return pure(contents)  #93 (line in Coconut source)



__all__ = [  #96 (line in Coconut source)
    "headerRoot",  #97 (line in Coconut source)
    "critVersion",  #98 (line in Coconut source)
    "header",  #99 (line in Coconut source)
    "writeRecords",  #100 (line in Coconut source)
    "readRecords",  #101 (line in Coconut source)
    "writeJSONReports",  #102 (line in Coconut source)
    "readJSONReports",  #103 (line in Coconut source)
    "ReportFileContents"]  #104 (line in Coconut source)
