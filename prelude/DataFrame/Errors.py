#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcf0ee2b6

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/DataFrame/Errors.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
DataFrame.Errors: what goes wrong with data frames.

import prelude.DataFrame as D
df = D.fromColumns([("price", [1.5, 2.5])])
D.select(["prise"], df)
# ColumnsNotFoundException: Column not found: prise for operation select
#     Did you mean price?
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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


from prelude.Data.Maybe import Just  #10 (line in Coconut source)
from prelude.Data.Maybe import Maybe  #10 (line in Coconut source)
from prelude.Data.Maybe import Nothing  #10 (line in Coconut source)
from prelude.Data.Maybe import nothing  #10 (line in Coconut source)
from prelude.Data.Text.Metrics import levenshtein  #11 (line in Coconut source)


class DataFrameException(Exception):  #14 (line in Coconut source)
    """
    data DataFrameException
    """  #17 (line in Coconut source)


class TypeMismatchException(DataFrameException):  #20 (line in Coconut source)
    """
    TypeMismatchException :: TypeErrorContext a b -> DataFrameException
    -- a column was used as one type (userType), but holds another (expectedType)
    """  #24 (line in Coconut source)

    def __init__(  #26 (line in Coconut source)
        self,  #27 (line in Coconut source)
        userType: str,  #28 (line in Coconut source)
        expectedType: str,  #29 (line in Coconut source)
        errorColumnName: Maybe[str]=nothing,  #30 (line in Coconut source)
        callingFunctionName: Maybe[str]=nothing  #31 (line in Coconut source)
        ) -> None:  #32 (line in Coconut source)
        super().__init__(  #33 (line in Coconut source)
            "\n\n[Error]: Type Mismatch"  #34 (line in Coconut source)
            + "\n\tWhile running your code I tried to get a column of type: "  #35 (line in Coconut source)
            + f'"{userType}" but the column in the dataframe was actually of type: '  #36 (line in Coconut source)
            + f'"{expectedType}"'  #37 (line in Coconut source)
            + _call_point(errorColumnName, callingFunctionName))  #38 (line in Coconut source)
        self.userType = userType  #40 (line in Coconut source)
        self.expectedType = expectedType  #41 (line in Coconut source)
        self.errorColumnName = errorColumnName  #42 (line in Coconut source)
        self.callingFunctionName = callingFunctionName  #43 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #43 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #43 (line in Coconut source)

class ColumnsNotFoundException(DataFrameException):  #46 (line in Coconut source)
    """
    ColumnsNotFoundException :: [Text] -> Text -> [Text] -> DataFrameException
    -- the names that weren't found, by which operation, and the columns there are
    """  #50 (line in Coconut source)

    def __init__(self, missing: _coconut.typing.Sequence[str], callPoint: str, available: _coconut.typing.Sequence[str]) -> None:  #52 (line in Coconut source)
        super().__init__(  #53 (line in Coconut source)
            "\n\n[ERROR] "  #54 (line in Coconut source)
            + ("Column" if len(missing) == 1 else "Columns")  #55 (line in Coconut source)
            + " not found: "  #56 (line in Coconut source)
            + ", ".join(missing)  #57 (line in Coconut source)
            + f" for operation {callPoint}"  #58 (line in Coconut source)
            + _suggestions(missing, available)  #59 (line in Coconut source)
            + "\n\n")  #60 (line in Coconut source)
        self.missing = missing  #62 (line in Coconut source)
        self.callPoint = callPoint  #63 (line in Coconut source)
        self.available = available  #64 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #64 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #64 (line in Coconut source)

class EmptyDataSetException(DataFrameException):  #67 (line in Coconut source)
    """
    EmptyDataSetException :: Text -> DataFrameException
    """  #70 (line in Coconut source)

    def __init__(self, callPoint: str) -> None:  #72 (line in Coconut source)
        super().__init__(  #73 (line in Coconut source)
            f"\n\n[ERROR] {callPoint} cannot be called on empty data sets")  #74 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #73 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #73 (line in Coconut source)

class NonColumnReferenceException(DataFrameException):  #78 (line in Coconut source)
    """
    NonColumnReferenceException :: Text -> DataFrameException
    """  #81 (line in Coconut source)

    def __init__(self, expr: str) -> None:  #83 (line in Coconut source)
        super().__init__(f"Expression must be a column reference in: {expr}")  #84 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #84 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #84 (line in Coconut source)

class UnaggregatedException(DataFrameException):  #87 (line in Coconut source)
    """
    UnaggregatedException :: Text -> DataFrameException
    -- the expression has several values for each group
    """  #91 (line in Coconut source)

    def __init__(self, expr: str) -> None:  #93 (line in Coconut source)
        super().__init__(f"Expression is not fully aggregated: {expr}")  #94 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #94 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #94 (line in Coconut source)

class WrongQuantileNumberException(DataFrameException):  #97 (line in Coconut source)
    """
    WrongQuantileNumberException :: Int -> DataFrameException
    """  #100 (line in Coconut source)

    def __init__(self, q: int) -> None:  #102 (line in Coconut source)
        super().__init__(  #103 (line in Coconut source)
            "\n\n[ERROR] Quantile number q should satisfy q >= 2, "  #104 (line in Coconut source)
            + f"but here q is {q}")  #105 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #103 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #103 (line in Coconut source)

class WrongQuantileIndexException(DataFrameException):  #109 (line in Coconut source)
    """
    WrongQuantileIndexException :: Vector Int -> Int -> DataFrameException
    """  #112 (line in Coconut source)

    def __init__(self, indexes: _coconut.typing.Sequence[int], q: int) -> None:  #114 (line in Coconut source)
        super().__init__(  #115 (line in Coconut source)
            "\n\n[ERROR] For quantile number q, each quantile index i should "  #116 (line in Coconut source)
            + f"satisfy 0 <= i <= q, but here q is {q} and indexes are "  #117 (line in Coconut source)
            + "["  #118 (line in Coconut source)
            + ",".join(_coconut.map(str, indexes))  #119 (line in Coconut source)
            + "]")  #120 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #115 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #115 (line in Coconut source)

if TYPE_CHECKING:  #124 (line in Coconut source)
    def _call_point(column: Maybe[str], function: Maybe[str]) -> str:  #124 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #124 (line in Coconut source)
            if _coconut.isinstance(column, _coconut.unhandled_data_type(Just, 1)[0] or Just) and _coconut.isinstance(column, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #124 (line in Coconut source)
                pass  #124 (line in Coconut source)
            elif _coconut.isinstance(column, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #124 (line in Coconut source)
                _coconut.match_unhandled(column)  #124 (line in Coconut source)
                if _coconut.isinstance(function, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(function, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #124 (line in Coconut source)
                    pass  #124 (line in Coconut source)
                else:  #124 (line in Coconut source)
                    _coconut.match_must_be_total(function)  #124 (line in Coconut source)
            elif _coconut.isinstance(column, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #124 (line in Coconut source)
                _coconut.match_unhandled(column)  #124 (line in Coconut source)
                if _coconut.isinstance(function, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(function, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #124 (line in Coconut source)
                    pass  #124 (line in Coconut source)
                else:  #124 (line in Coconut source)
                    _coconut.match_must_be_total(function)  #124 (line in Coconut source)
            else:  #124 (line in Coconut source)
                _coconut.match_must_be_total(column)  #124 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #126 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #128 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #128 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #130 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #130 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #131 (line in Coconut source)
        if _coconut.isinstance(column, Just) and _coconut.isinstance(function, Just):  #126 (line in Coconut source)
            _coconut_case_column_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(column))[0]  #126 (line in Coconut source)
            _coconut_case_function_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(function))[0]  #126 (line in Coconut source)
            return f"\n\tThis happened when calling function {_coconut_case_function_0} on {_coconut_case_column_0}"  #127 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #128 (line in Coconut source)
        if _coconut.is_instance(column, _coconut_case_instance_0) and _coconut.isinstance(function, Just):  #128 (line in Coconut source)
            _coconut_case_function_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(function))[0]  #128 (line in Coconut source)
            return f"\n\tThis happened when calling function {_coconut_case_function_1}"  #129 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #130 (line in Coconut source)
        if _coconut.isinstance(column, Just) and _coconut.is_instance(function, _coconut_case_instance_1):  #130 (line in Coconut source)
            _coconut_case_column_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(column))[0]  #130 (line in Coconut source)
            return f"\n\tOn {_coconut_case_column_1}\n\n"  #130 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #131 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #131 (line in Coconut source)
        if _coconut.is_instance(column, _coconut_case_instance_2) and _coconut.is_instance(function, _coconut_case_instance_3):  #131 (line in Coconut source)
            return ""  #131 (line in Coconut source)


        raise _coconut.NotImplementedError  #124 (line in Coconut source)
else:  #124 (line in Coconut source)
    @_coconut_match_params('2 column, function', {"column": 'Maybe[str]', "function": 'Maybe[str]', "return": 'str'})  #124 (line in Coconut source)
    def _call_point(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #124 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #124 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #124 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #124 (line in Coconut source)
        if not TYPE_CHECKING:  #124 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_temp_1 = _coconut_match_temp_2 = _coconut_match_temp_3 = _coconut_sentinel  #124 (line in Coconut source)
        if not _coconut_match_check_0:  #126 (line in Coconut source)
            if not TYPE_CHECKING:  #126 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 2 else False  #126 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #126 (line in Coconut source)
                if _coconut_match_args_len == 2:  #126 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #126 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #126 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)))) and (_coconut.isinstance(_coconut_match_temp_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #126 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #126 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #126 (line in Coconut source)
                        if (_coconut_match_temp_1 is not None) and (_coconut_match_temp_0 is not None):  #126 (line in Coconut source)
                            _coconut_match_set_name_column = _coconut_match_temp_1[0]  #126 (line in Coconut source)
                            _coconut_match_set_name_function = _coconut_match_temp_0[0]  #126 (line in Coconut source)
                            if not _coconut_match_kwargs:  #126 (line in Coconut source)
                                _coconut_match_check_0 = True  #126 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #126 (line in Coconut source)
                            _coconut_match_check_0 = None  #126 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #126 (line in Coconut source)
                if _coconut_match_check_0:  #126 (line in Coconut source)
                    column = _coconut_match_set_name_column  #126 (line in Coconut source)
                    function = _coconut_match_set_name_function  #126 (line in Coconut source)

                    return f"\n\tThis happened when calling function {function} on {column}"  #127 (line in Coconut source)

        if not _coconut_match_check_0:  #128 (line in Coconut source)
            if not TYPE_CHECKING:  #128 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))) if _coconut_match_args_len == 2 else False  #128 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #128 (line in Coconut source)
                if _coconut_match_args_len == 2:  #128 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #128 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1]  #128 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_6, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)))) and ((not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_match_temp_7 or _coconut.isinstance(_coconut_match_temp_7, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)))):  #128 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #128 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_7 else _coconut_match_temp_7  # type: _coconut_matched_fields  #128 (line in Coconut source)
                        if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_8 is not None):  #128 (line in Coconut source)
                            _coconut_match_set_name_function = _coconut_match_temp_8[0]  #128 (line in Coconut source)
                            if not _coconut_match_kwargs:  #128 (line in Coconut source)
                                _coconut_match_check_0 = True  #128 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #128 (line in Coconut source)
                            _coconut_match_check_0 = None  #128 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_6, Nothing, 'Nothing', 0, ())  #128 (line in Coconut source)
                if _coconut_match_check_0:  #128 (line in Coconut source)
                    function = _coconut_match_set_name_function  #128 (line in Coconut source)

                    return f"\n\tThis happened when calling function {function}"  #129 (line in Coconut source)

        if not _coconut_match_check_0:  #130 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #130 (line in Coconut source)
                if _coconut_match_args_len == 2:  #130 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #130 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1]  #130 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_9, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)))) and (_coconut.isinstance(_coconut_match_temp_10, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))):  #130 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_9, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_match_temp_9 else _coconut_match_temp_9  # type: _coconut_matched_fields  #130 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_10, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #130 (line in Coconut source)
                        if (_coconut_match_temp_11 is not None) and (_coconut_match_temp_3 is not None):  #130 (line in Coconut source)
                            _coconut_match_set_name_column = _coconut_match_temp_11[0]  #130 (line in Coconut source)
                            if not _coconut_match_kwargs:  #130 (line in Coconut source)
                                _coconut_match_check_0 = True  #130 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #130 (line in Coconut source)
                            _coconut_match_check_0 = None  #130 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_9, Just, 'Just', 1, ())  #130 (line in Coconut source)
                if _coconut_match_check_0:  #130 (line in Coconut source)
                    column = _coconut_match_set_name_column  #130 (line in Coconut source)

                    return f"\n\tOn {column}\n\n"  #130 (line in Coconut source)

        if not _coconut_match_check_0:  #131 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #131 (line in Coconut source)
                if _coconut_match_args_len == 2:  #131 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #131 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1]  #131 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_12, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)))) and ((not TYPE_CHECKING and _coconut_match_temp_3 is _coconut_match_temp_13 or _coconut.isinstance(_coconut_match_temp_13, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)))):  #131 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, Nothing, 'Nothing', 0) if TYPE_CHECKING or _coconut_match_temp_2 is not _coconut_match_temp_12 else _coconut_match_temp_12  # type: _coconut_matched_fields  #131 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_13, Nothing, 'Nothing', 0) if TYPE_CHECKING or _coconut_match_temp_3 is not _coconut_match_temp_13 else _coconut_match_temp_13  # type: _coconut_matched_fields  #131 (line in Coconut source)
                        if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_15 is not None):  #131 (line in Coconut source)
                            if not _coconut_match_kwargs:  #131 (line in Coconut source)
                                _coconut_match_check_0 = True  #131 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #131 (line in Coconut source)
                            _coconut_match_check_0 = None  #131 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_12, Nothing, 'Nothing', 0, ())  #131 (line in Coconut source)
                if _coconut_match_check_0:  #131 (line in Coconut source)

                    return ""  #131 (line in Coconut source)



        if not _coconut_match_check_0:  #124 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _call_point', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #124 (line in Coconut source)




if TYPE_CHECKING:  #134 (line in Coconut source)
    def _suggestions(missing: _coconut.typing.Sequence[str], available: _coconut.typing.Sequence[str]) -> str:  #134 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((available,)))  #136 (line in Coconut source)
        if _coconut.isinstance(available, _coconut.abc.Sequence) and not _coconut.isinstance(available, (_coconut.str, _coconut.bytes)) and _coconut.len(available) == 0 and _coconut.bool():  #136 (line in Coconut source)
            return ""  #136 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((missing,)))  #137 (line in Coconut source)
        if _coconut.isinstance(missing, _coconut.abc.Sequence) and not _coconut.isinstance(missing, (_coconut.str, _coconut.bytes)) and _coconut.len(missing) == 1:  #137 (line in Coconut source)
            _coconut_case_name_0 = missing[0]  # pyright: ignore[reportGeneralTypeIssues]  #137 (line in Coconut source)
            return f"\n\tDid you mean {guessColumnName(_coconut_case_name_0, available)}?"  #138 (line in Coconut source)
        names = missing  #139 (line in Coconut source)
        return "\n\tDid you mean [" + ", ".join(  #140 (line in Coconut source)
            [f'"{guessColumnName(name, available)}"' for name in names]  #141 (line in Coconut source)
            ) + "]?"  #142 (line in Coconut source)


else:  #134 (line in Coconut source)
    @_coconut_match_params('1 missing, available', {"missing": '_coconut.typing.Sequence[str]', "available": '_coconut.typing.Sequence[str]', "return": 'str'})  #134 (line in Coconut source)
    def _suggestions(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #134 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #134 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #134 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #134 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #134 (line in Coconut source)
        if not _coconut_match_check_1:  #136 (line in Coconut source)
            if _coconut_match_args_len == 2:  #136 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[1], (list, tuple)):  #136 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1]  #136 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 0):  #136 (line in Coconut source)
                        if not _coconut_match_kwargs:  #136 (line in Coconut source)
                            _coconut_match_check_1 = True  #136 (line in Coconut source)
            if _coconut_match_check_1:  #136 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #136 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [] `isinstance` (list, tuple))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #136 (line in Coconut source)

                return ""  #136 (line in Coconut source)

        if not _coconut_match_check_1:  #137 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #137 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("available" in _coconut_match_kwargs)):  #137 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #137 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("available")  #137 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 1):  #137 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_17[0]  #137 (line in Coconut source)
                    _coconut_match_set_name_available = _coconut_match_temp_18  #137 (line in Coconut source)
                    if not _coconut_match_kwargs:  #137 (line in Coconut source)
                        _coconut_match_check_1 = True  #137 (line in Coconut source)
            if _coconut_match_check_1:  #137 (line in Coconut source)
                name = _coconut_match_set_name_name  #137 (line in Coconut source)
                available = _coconut_match_set_name_available  #137 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #137 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([name], available)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #137 (line in Coconut source)

                return f"\n\tDid you mean {guessColumnName(name, available)}?"  #138 (line in Coconut source)

        if not _coconut_match_check_1:  #139 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #139 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("names" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("available" in _coconut_match_kwargs)):  #139 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("names")  #139 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("available")  #139 (line in Coconut source)
                _coconut_match_set_name_names = _coconut_match_temp_19  #139 (line in Coconut source)
                _coconut_match_set_name_available = _coconut_match_temp_20  #139 (line in Coconut source)
                if not _coconut_match_kwargs:  #139 (line in Coconut source)
                    _coconut_match_check_1 = True  #139 (line in Coconut source)
            if _coconut_match_check_1:  #139 (line in Coconut source)
                names = _coconut_match_set_name_names  #139 (line in Coconut source)
                available = _coconut_match_set_name_available  #139 (line in Coconut source)

                return "\n\tDid you mean [" + ", ".join(  #140 (line in Coconut source)
                    [f'"{guessColumnName(name, available)}"' for name in names]  #141 (line in Coconut source)
                    ) + "]?"  #142 (line in Coconut source)



        if _coconut_match_check_1 is False:  #134 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _suggestions', _coconut_match_args, _coconut_match_kwargs)  #134 (line in Coconut source)




def guessColumnName(name: str, available: _coconut.typing.Sequence[str]) -> str:  #145 (line in Coconut source)
    """
    guessColumnName :: Text -> [Text] -> Text
    -- the column whose name is closest to what was written
    """  #149 (line in Coconut source)
    return min(((levenshtein(name, other), other) for other in available), default=(0, ""))[1]  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(guessColumnName)  #145 (line in Coconut source)


__all__ = [  #153 (line in Coconut source)
    "ColumnsNotFoundException",  #154 (line in Coconut source)
    "DataFrameException",  #155 (line in Coconut source)
    "EmptyDataSetException",  #156 (line in Coconut source)
    "guessColumnName",  #157 (line in Coconut source)
    "NonColumnReferenceException",  #158 (line in Coconut source)
    "TypeMismatchException",  #159 (line in Coconut source)
    "UnaggregatedException",  #160 (line in Coconut source)
    "WrongQuantileIndexException",  #161 (line in Coconut source)
    "WrongQuantileNumberException"]  #162 (line in Coconut source)
