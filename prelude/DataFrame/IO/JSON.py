#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x179d2b62

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/DataFrame/IO/JSON.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
DataFrame.IO.JSON: data frames from JSON arrays of objects, or a line for each.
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


import sys as _sys  #4 (line in Coconut source)
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
from prelude.base.io import IO  #6 (line in Coconut source)
from prelude.base.types import Either  #7 (line in Coconut source)
from prelude.base.types import Just  #7 (line in Coconut source)
from prelude.base.types import Left  #7 (line in Coconut source)
from prelude.base.types import Maybe  #7 (line in Coconut source)
from prelude.base.types import Right  #7 (line in Coconut source)
from prelude.base.types import either  #7 (line in Coconut source)
from prelude.base.types import nothing  #7 (line in Coconut source)
from prelude.Data.Aeson import Array  #8 (line in Coconut source)
from prelude.Data.Aeson import Bool  #8 (line in Coconut source)
from prelude.Data.Aeson import Null  #8 (line in Coconut source)
from prelude.Data.Aeson import Number  #8 (line in Coconut source)
from prelude.Data.Aeson import Object  #8 (line in Coconut source)
from prelude.Data.Aeson import String  #8 (line in Coconut source)
from prelude.Data.Aeson import Value  #8 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #8 (line in Coconut source)
from prelude.DataFrame.Internal.Column import Column  #18 (line in Coconut source)
from prelude.DataFrame.Internal.Column import fromList  #18 (line in Coconut source)
from prelude.DataFrame.Internal.DataFrame import DataFrame  #19 (line in Coconut source)
from prelude.DataFrame.Internal.DataFrame import fromColumns  #19 (line in Coconut source)


@_coconut_tco  #22 (line in Coconut source)
def readJSONEither(content: _coconut.typing.Union[bytes, str]) -> Either[str, DataFrame]:  #22 (line in Coconut source)
    """
    readJSONEither :: ByteString -> Either String DataFrame
    -- from an array of objects, whose keys are the columns
    """  #26 (line in Coconut source)
    return _coconut_tail_call_of(eitherDecode(Value, content).__bind__(_objects_of).__fmap__)(_from_objects)  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readJSONEither)  #22 (line in Coconut source)


@_coconut_tco  #30 (line in Coconut source)
def readJSON(path: str) -> IO[DataFrame]:  #30 (line in Coconut source)
    """
    readJSON :: FilePath -> IO DataFrame
    -- a file whose name ends in .jsonl or .ndjson can have an object on each line
    """  #34 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _read(path))  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readJSON)  #30 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def _read(path: str) -> DataFrame:  #38 (line in Coconut source)
    with open(path, encoding="utf-8") as file:  #39 (line in Coconut source)
        content = file.read()  #40 (line in Coconut source)
    by_lines = (  #41 (line in Coconut source)
        path.lower().endswith((".jsonl", ".ndjson"))  #42 (line in Coconut source)
        and not content.lstrip().startswith("["))  #43 (line in Coconut source)
    return _coconut_tail_call_of(either)(_failed, ident, (readLines if by_lines else readJSONEither)(content))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #38 (line in Coconut source)


def _failed(problem: str) -> DataFrame:  #48 (line in Coconut source)
    raise OSError("user error (readJSON: " + problem + ")")  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failed)  #48 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def readLines(content: str) -> Either[str, DataFrame]:  #52 (line in Coconut source)
    """
    readLines :: ByteString -> Either String DataFrame
    -- from an object on each line
    """  #56 (line in Coconut source)
    found = [  #57 (line in Coconut source)
        _record(i, line) for i, line in enumerate(content.split("\n"), 1) if line.strip()]  #58 (line in Coconut source)
    problems = [x.x for x in found if (isinstance)(x, Left)]  #60 (line in Coconut source)
    if problems:  #62 (line in Coconut source)
        return _coconut_tail_call_of(Left)(problems[0])  #62 (line in Coconut source)
    if not found:  #63 (line in Coconut source)
        return _coconut_tail_call_of(Left)("No JSON objects found")  #63 (line in Coconut source)
    return _coconut_tail_call_of(Right)(_from_objects([x.x for x in found if (isinstance)(x, Right)]))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readLines)  #52 (line in Coconut source)


if TYPE_CHECKING:  #68 (line in Coconut source)
    Record = _coconut.TypeAliasType("Record", 'T.Mapping[str, Value]')  # type: _coconut.typing.TypeAlias  #68 (line in Coconut source)
else:  #68 (line in Coconut source)
    Record = _coconut_type_alias('Record', 'T.Mapping[str, Value]', _coconut.globals())  #68 (line in Coconut source)



if TYPE_CHECKING:  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    def _as_record(i: int, found: Either[str, Value]) -> Either[str, Record]:  #71 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #71 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(found, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #71 (line in Coconut source)
                pass  #71 (line in Coconut source)
            else:  #71 (line in Coconut source)
                _coconut.match_must_be_total(found)  #71 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #73 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #73 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #74 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
        if _coconut.isinstance(found, Right) and _coconut.bool():  #73 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(found))[0]  #73 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Object)  #73 (line in Coconut source)
            items = _coconut.data_fields_tuple(_coconut.fields_of(Object)(_coconut_case_item_0))[0]  #73 (line in Coconut source)
            return Right(items)  #73 (line in Coconut source)
        if _coconut.isinstance(found, Right):  #74 (line in Coconut source)
            return Left(f"line {i}: expected a JSON object")  #74 (line in Coconut source)
        if _coconut.isinstance(found, Left):  #75 (line in Coconut source)
            problem = _coconut_sentinel  #75 (line in Coconut source)
            return Left(f"line {i}: {problem}")  #75 (line in Coconut source)


        raise _coconut.NotImplementedError  #71 (line in Coconut source)
else:  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    @_coconut_match_params('2 i, found', {"i": 'int', "found": 'Either[str, Value]', "return": 'Either[str, Record]'})  #71 (line in Coconut source)
    def _as_record(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #71 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #71 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #71 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #71 (line in Coconut source)
        if not TYPE_CHECKING:  #71 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #71 (line in Coconut source)
        if not _coconut_match_check_0:  #73 (line in Coconut source)
            if not TYPE_CHECKING:  #73 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))) if _coconut_match_args_len == 2 else False  #73 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #73 (line in Coconut source)
                if _coconut_match_args_len == 2:  #73 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #73 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #73 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #73 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #73 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_match_temp_0[0]  #73 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_2, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object)):  #73 (line in Coconut source)
                                _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Object, 'Object', 1)  # type: _coconut_matched_fields  #73 (line in Coconut source)
                                if _coconut_match_temp_3 is not None:  #73 (line in Coconut source)
                                    _coconut_match_set_name_items = _coconut_match_temp_3[0]  #73 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #73 (line in Coconut source)
                                        _coconut_match_check_0 = True  #73 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #73 (line in Coconut source)
                                    _coconut_match_check_0 = None  #73 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_2, Object, 'Object', 1, ())  #73 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #73 (line in Coconut source)
                            _coconut_match_check_0 = None  #73 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_1, Right, 'Right', 1, ())  #73 (line in Coconut source)
                if _coconut_match_check_0:  #73 (line in Coconut source)
                    items = _coconut_match_set_name_items  #73 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(items)  #73 (line in Coconut source)

        if not _coconut_match_check_0:  #74 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #74 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("i" not in _coconut_match_kwargs):  #74 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_args[0]  #74 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1]  #74 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #74 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_4 else _coconut_match_temp_4  # type: _coconut_matched_fields  #74 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #74 (line in Coconut source)
                            if not _coconut_match_kwargs:  #74 (line in Coconut source)
                                _coconut_match_check_0 = True  #74 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #74 (line in Coconut source)
                            _coconut_match_check_0 = None  #74 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Right, 'Right', 1, ())  #74 (line in Coconut source)
                if _coconut_match_check_0:  #74 (line in Coconut source)
                    i = _coconut_match_set_name_i  #74 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(f"line {i}: expected a JSON object")  #74 (line in Coconut source)

        if not _coconut_match_check_0:  #75 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("i" not in _coconut_match_kwargs):  #75 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_args[0]  #75 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #75 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Left, 'Left', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #75 (line in Coconut source)
                        _coconut_match_set_name_problem = _coconut_match_temp_7[0]  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_0 = True  #75 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #75 (line in Coconut source)
                        _coconut_match_check_0 = None  #75 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Left, 'Left', 1, ())  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)
                i = _coconut_match_set_name_i  #75 (line in Coconut source)
                problem = _coconut_match_set_name_problem  #75 (line in Coconut source)

                return _coconut_tail_call_of(Left)(f"line {i}: {problem}")  #75 (line in Coconut source)



        if not _coconut_match_check_0:  #71 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_record', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #71 (line in Coconut source)




@_coconut_tco  #78 (line in Coconut source)
def _record(i: int, line: str) -> Either[str, Record]:  #78 (line in Coconut source)
    return _coconut_tail_call_of(_as_record)(i, eitherDecode(Value, line))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_record)  #78 (line in Coconut source)


if TYPE_CHECKING:  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    def _objects_of(value: Value) -> Either[str, _coconut.typing.Sequence[Record]]:  #82 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
        if _coconut.isinstance(value, Array):  #84 (line in Coconut source)
            _coconut_case_elems_0 = _coconut.data_fields_tuple(_coconut.fields_of(Array)(value))[0]  #84 (line in Coconut source)
            if not _coconut_case_elems_0:  #84 (line in Coconut source)
                return Left("Top-level JSON array is empty")  #84 (line in Coconut source)
        if _coconut.isinstance(value, Array):  #85 (line in Coconut source)
            _coconut_case_elems_1 = _coconut_sentinel  #85 (line in Coconut source)
            wrong = [i for i, x in enumerate(_coconut_case_elems_1, 1) if not (isinstance)(x, Object)]  #86 (line in Coconut source)
            return (  #87 (line in Coconut source)
                Left(f"Expected a JSON object at row {wrong[0]}") if wrong  #88 (line in Coconut source)
                else Right([x.items for x in _coconut_case_elems_1 if (isinstance)(x, Object)]))  #89 (line in Coconut source)
        return Left("Top-level JSON value must be a JSON array of objects")  #91 (line in Coconut source)


else:  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    @_coconut_match_params('1 value', {"value": 'Value', "return": 'Either[str, _coconut.typing.Sequence[Record]]'})  #82 (line in Coconut source)
    def _objects_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #82 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #82 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #82 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #82 (line in Coconut source)
        if not TYPE_CHECKING:  #82 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_sentinel  #82 (line in Coconut source)
        if not _coconut_match_check_1:  #84 (line in Coconut source)
            if _coconut_match_args_len == 1:  #84 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array)):  #84 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_9, Array, 'Array', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #84 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_8[0]  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_1 = True  #84 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #84 (line in Coconut source)
                        _coconut_match_check_1 = None  #84 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_9, Array, 'Array', 1, ())  #84 (line in Coconut source)
            if _coconut_match_check_1:  #84 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #84 (line in Coconut source)
                if not elems:  #84 (line in Coconut source)

                    return _coconut_tail_call_of(Left)("Top-level JSON array is empty")  #84 (line in Coconut source)
                else:  #84 (line in Coconut source)
                    _coconut_match_check_1 = False  #84 (line in Coconut source)

        if not _coconut_match_check_1:  #85 (line in Coconut source)
            if _coconut_match_args_len == 1:  #85 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #85 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_8 is _coconut_match_temp_10 or _coconut.isinstance(_coconut_match_temp_10, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array))):  #85 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Array, 'Array', 1) if TYPE_CHECKING or _coconut_match_temp_8 is not _coconut_match_temp_10 else _coconut_match_temp_10  # type: _coconut_matched_fields  #85 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #85 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_11[0]  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_1 = True  #85 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #85 (line in Coconut source)
                        _coconut_match_check_1 = None  #85 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_10, Array, 'Array', 1, ())  #85 (line in Coconut source)
            if _coconut_match_check_1:  #85 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #85 (line in Coconut source)

                wrong = [i for i, x in enumerate(elems, 1) if not (isinstance)(x, Object)]  #86 (line in Coconut source)
                if wrong:  #88 (line in Coconut source)
                    return _coconut_tail_call_of(Left)(f"Expected a JSON object at row {wrong[0]}")  #88 (line in Coconut source)
                return _coconut_tail_call_of(Right)([x.items for x in elems if (isinstance)(x, Object)])  #89 (line in Coconut source)

        if not _coconut_match_check_1:  #91 (line in Coconut source)
            if _coconut_match_args_len == 1:  #91 (line in Coconut source)
                if not _coconut_match_kwargs:  #91 (line in Coconut source)
                    _coconut_match_check_1 = True  #91 (line in Coconut source)
            if _coconut_match_check_1:  #91 (line in Coconut source)

                return _coconut_tail_call_of(Left)("Top-level JSON value must be a JSON array of objects")  #91 (line in Coconut source)



        if not _coconut_match_check_1:  #82 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _objects_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #82 (line in Coconut source)




@_coconut_tco  #94 (line in Coconut source)
def _from_objects(rows: _coconut.typing.Sequence[Record]) -> DataFrame:  #94 (line in Coconut source)
    names = dict.fromkeys((key for row in rows for key in sorted(row)))  #95 (line in Coconut source)
    if names:  #98 (line in Coconut source)
        return _coconut_tail_call_of(fromColumns)([(name, _column([row.get(name) for row in rows])) for name in names])  #97 (line in Coconut source)
    return _coconut_tail_call_of(DataFrame)(_coconut_frozendict(), len(rows))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_objects)  #94 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def _column(cells: _coconut.typing.Sequence[_coconut.typing.Optional[Value]]) -> Column:  #102 (line in Coconut source)
    """The values of a key in each object, as Python's if they're all alike."""  #103 (line in Coconut source)
    present = [x for x in cells if x is not None and not (isinstance)(x, Null)]  #104 (line in Coconut source)
    values: _coconut.typing.Sequence[Maybe[Value]] = [  #105 (line in Coconut source)
        nothing if x is None or (isinstance)(x, Null) else Just(x) for x in cells]  #106 (line in Coconut source)
    plain = [x.__fmap__(_plain) for x in values]  #108 (line in Coconut source)
    alike = (  #109 (line in Coconut source)
        len(set(_coconut.map(type, present))) == 1  #110 (line in Coconut source)
        and not (isinstance)(present[0], Object)  #111 (line in Coconut source)
        and all(map(_exact, present)))  #112 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(  #114 (line in Coconut source)
        (plain if alike else values) if len(present) < len(cells)  #115 (line in Coconut source)
        else [x.x for x in (plain if alike else values) if (isinstance)(x, Just)])  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_column)  #102 (line in Coconut source)


if TYPE_CHECKING:  #120 (line in Coconut source)
    def _exact(value: Value) -> bool:  #120 (line in Coconut source)
        """Whether a value stays the same as Python's, whose numbers are floats."""  #120 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, Number, 'Number', 1)  # type: _coconut_matched_fields  #123 (line in Coconut source)
        if _coconut.isinstance(value, Number):  #123 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(Number)(value))[0]  #123 (line in Coconut source)
            return (float(n) == n) if abs(n) <= _sys.float_info.max else False  #123 (line in Coconut source)
        return True  #124 (line in Coconut source)


else:  #120 (line in Coconut source)
    @_coconut_match_params('1 value', {"value": 'Value', "return": 'bool'})  #120 (line in Coconut source)
    def _exact(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #120 (line in Coconut source)
        """Whether a value stays the same as Python's, whose numbers are floats."""  #120 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #120 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #120 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #120 (line in Coconut source)
        if not _coconut_match_check_2:  #123 (line in Coconut source)
            if _coconut_match_args_len == 1:  #123 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #123 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Number if TYPE_CHECKING or _coconut_type(Number) is _coconut_type else _coconut_checkable(Number)):  #123 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Number, 'Number', 1)  # type: _coconut_matched_fields  #123 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #123 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_13[0]  #123 (line in Coconut source)
                        if not _coconut_match_kwargs:  #123 (line in Coconut source)
                            _coconut_match_check_2 = True  #123 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #123 (line in Coconut source)
                        _coconut_match_check_2 = None  #123 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_12, Number, 'Number', 1, ())  #123 (line in Coconut source)
            if _coconut_match_check_2:  #123 (line in Coconut source)
                n = _coconut_match_set_name_n  #123 (line in Coconut source)

                return (float(n) == n) if abs(n) <= _sys.float_info.max else False  #123 (line in Coconut source)

        if not _coconut_match_check_2:  #124 (line in Coconut source)
            if _coconut_match_args_len == 1:  #124 (line in Coconut source)
                if not _coconut_match_kwargs:  #124 (line in Coconut source)
                    _coconut_match_check_2 = True  #124 (line in Coconut source)
            if _coconut_match_check_2:  #124 (line in Coconut source)

                return True  #124 (line in Coconut source)



        if not _coconut_match_check_2:  #120 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _exact', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #120 (line in Coconut source)




if TYPE_CHECKING:  #127 (line in Coconut source)
    def _plain(value: Value) -> T.Any:  #127 (line in Coconut source)

        _coconut_case_fields_7 = _coconut_match_fields(None, String, 'String', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Number, 'Number', 1)  # type: _coconut_matched_fields  #130 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Bool, 'Bool', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #132 (line in Coconut source)
        if _coconut.isinstance(value, String):  #129 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(String)(value))[0]  #129 (line in Coconut source)
            return text  #129 (line in Coconut source)
        if _coconut.isinstance(value, Number):  #130 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(Number)(value))[0]  #130 (line in Coconut source)
            return float(n)  #130 (line in Coconut source)
        if _coconut.isinstance(value, Bool):  #131 (line in Coconut source)
            b = _coconut.data_fields_tuple(_coconut.fields_of(Bool)(value))[0]  #131 (line in Coconut source)
            return b  #131 (line in Coconut source)
        if _coconut.isinstance(value, Array):  #132 (line in Coconut source)
            elems = _coconut.data_fields_tuple(_coconut.fields_of(Array)(value))[0]  #132 (line in Coconut source)
            return list(elems)  #132 (line in Coconut source)
        x = value  #133 (line in Coconut source)
        return x  #133 (line in Coconut source)


else:  #127 (line in Coconut source)
    @_coconut_match_params('1 value', {"value": 'Value', "return": 'T.Any'})  #127 (line in Coconut source)
    def _plain(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #127 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #127 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #127 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #127 (line in Coconut source)
        if not _coconut_match_check_3:  #129 (line in Coconut source)
            if _coconut_match_args_len == 1:  #129 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #129 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, String if TYPE_CHECKING or _coconut_type(String) is _coconut_type else _coconut_checkable(String)):  #129 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, String, 'String', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #129 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_15[0]  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_3 = True  #129 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #129 (line in Coconut source)
                        _coconut_match_check_3 = None  #129 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_14, String, 'String', 1, ())  #129 (line in Coconut source)
            if _coconut_match_check_3:  #129 (line in Coconut source)
                text = _coconut_match_set_name_text  #129 (line in Coconut source)

                return text  #129 (line in Coconut source)

        if not _coconut_match_check_3:  #130 (line in Coconut source)
            if _coconut_match_args_len == 1:  #130 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #130 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Number if TYPE_CHECKING or _coconut_type(Number) is _coconut_type else _coconut_checkable(Number)):  #130 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Number, 'Number', 1)  # type: _coconut_matched_fields  #130 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #130 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_17[0]  #130 (line in Coconut source)
                        if not _coconut_match_kwargs:  #130 (line in Coconut source)
                            _coconut_match_check_3 = True  #130 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #130 (line in Coconut source)
                        _coconut_match_check_3 = None  #130 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_16, Number, 'Number', 1, ())  #130 (line in Coconut source)
            if _coconut_match_check_3:  #130 (line in Coconut source)
                n = _coconut_match_set_name_n  #130 (line in Coconut source)

                return float(n)  #130 (line in Coconut source)

        if not _coconut_match_check_3:  #131 (line in Coconut source)
            if _coconut_match_args_len == 1:  #131 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Bool if TYPE_CHECKING or _coconut_type(Bool) is _coconut_type else _coconut_checkable(Bool)):  #131 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Bool, 'Bool', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #131 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_19[0]  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_3 = True  #131 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #131 (line in Coconut source)
                        _coconut_match_check_3 = None  #131 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_18, Bool, 'Bool', 1, ())  #131 (line in Coconut source)
            if _coconut_match_check_3:  #131 (line in Coconut source)
                b = _coconut_match_set_name_b  #131 (line in Coconut source)

                return b  #131 (line in Coconut source)

        if not _coconut_match_check_3:  #132 (line in Coconut source)
            if _coconut_match_args_len == 1:  #132 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #132 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array)):  #132 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Array, 'Array', 1)  # type: _coconut_matched_fields  #132 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #132 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_21[0]  #132 (line in Coconut source)
                        if not _coconut_match_kwargs:  #132 (line in Coconut source)
                            _coconut_match_check_3 = True  #132 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #132 (line in Coconut source)
                        _coconut_match_check_3 = None  #132 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_20, Array, 'Array', 1, ())  #132 (line in Coconut source)
            if _coconut_match_check_3:  #132 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #132 (line in Coconut source)

                return list(elems)  #132 (line in Coconut source)

        if not _coconut_match_check_3:  #133 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #133 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_22  #133 (line in Coconut source)
                if not _coconut_match_kwargs:  #133 (line in Coconut source)
                    _coconut_match_check_3 = True  #133 (line in Coconut source)
            if _coconut_match_check_3:  #133 (line in Coconut source)
                x = _coconut_match_set_name_x  #133 (line in Coconut source)

                return x  #133 (line in Coconut source)



        if not _coconut_match_check_3:  #127 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _plain', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #127 (line in Coconut source)




__all__ = [  #136 (line in Coconut source)
    "readJSON",  #137 (line in Coconut source)
    "readJSONEither",  #138 (line in Coconut source)
    "readLines",  #139 (line in Coconut source)
    "Record"]  #140 (line in Coconut source)
