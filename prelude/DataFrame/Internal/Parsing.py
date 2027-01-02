#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd3196a82

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/DataFrame/Internal/Parsing.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
DataFrame.Internal.Parsing: reading the values of text.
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


import re as _re  #4 (line in Coconut source)
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
from prelude.base.classes import asTypeOf  #6 (line in Coconut source)
from prelude.base.types import Just  #7 (line in Coconut source)
from prelude.base.types import Maybe  #7 (line in Coconut source)
from prelude.base.types import nothing  #7 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #8 (line in Coconut source)
from prelude.Data.Time.Format import defaultTimeLocale  #9 (line in Coconut source)
from prelude.Data.Time.Format import parseTimeM  #9 (line in Coconut source)
from prelude.Text.Read import readMaybe  #10 (line in Coconut source)

#: the texts that stand for a missing value
MISSING: T.AbstractSet[str] = _coconut.frozenset(["Nothing", "NULL", "", " ", "nan", "null", "N/A", "NaN", "NAN", "NA"])  #13 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #13 (line in Coconut source)


def isNullish(text: str) -> bool:  #18 (line in Coconut source)
    """
    isNullish :: Text -> Bool
    """  #21 (line in Coconut source)
    return text in MISSING  #22 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNullish)  #18 (line in Coconut source)


@_coconut_tco  #25 (line in Coconut source)
def readBool(text: str) -> Maybe[bool]:  #25 (line in Coconut source)
    """
    readBool :: Text -> Maybe Bool
    """  #28 (line in Coconut source)
    if text in ("True", "true", "TRUE"):  #30 (line in Coconut source)
        return _coconut_tail_call_of(Just)(True)  #30 (line in Coconut source)
    if text in ("False", "false", "FALSE"):  #31 (line in Coconut source)
        return _coconut_tail_call_of(Just)(False)  #31 (line in Coconut source)
    return nothing  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readBool)  #25 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def readInt(text: str) -> Maybe[int]:  #36 (line in Coconut source)
    """
    readInt :: Text -> Maybe Int
    """  #39 (line in Coconut source)
    if _re.fullmatch(r"[+-]?[0-9]+", text.strip()):  #42 (line in Coconut source)
        return _coconut_tail_call_of(Just)(int(text))  #41 (line in Coconut source)
    return nothing  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readInt)  #36 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def readDouble(text: str) -> Maybe[float]:  #46 (line in Coconut source)
    """
    readDouble :: Text -> Maybe Double
    """  #49 (line in Coconut source)
    if _re.fullmatch(  #52 (line in Coconut source)
            r"[+-]?[0-9]+(\.[0-9]+)?([eE][+-]?[0-9]+)?", text.strip()):  #53 (line in Coconut source)
        return _coconut_tail_call_of(Just)(float(text))  #51 (line in Coconut source)
    return nothing  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readDouble)  #46 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def parseTimeOpt(dateFormat: str, text: str) -> Maybe[Day]:  #59 (line in Coconut source)
    """
    parseTimeOpt :: DateFormat -> Text -> Maybe Day
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(readTime)(Day, dateFormat, text)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTimeOpt)  #59 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def readTime(tp: T.Any, dateFormat: str, text: str) -> Maybe[T.Any]:  #66 (line in Coconut source)
    """A time of any type, in a format such as %Y-%m-%d, with space around it or not."""  #67 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(parseTimeM(tp, True, defaultTimeLocale, dateFormat, text), nothing)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTime)  #66 (line in Coconut source)


if TYPE_CHECKING:  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    def parseAs(tp: T.Any, text: str) -> Maybe[T.Any]:  #71 (line in Coconut source)
        """Text as a value of a type."""  #71 (line in Coconut source)

        _coconut_case_item_0 = tp  #74 (line in Coconut source)
        if _coconut.bool():  #74 (line in Coconut source)
            return Just(text)  #74 (line in Coconut source)
        _coconut_case_item_1 = tp  #75 (line in Coconut source)
        if _coconut.bool():  #75 (line in Coconut source)
            return readBool(text)  #75 (line in Coconut source)
        _coconut_case_item_2 = tp  #76 (line in Coconut source)
        if _coconut.bool():  #76 (line in Coconut source)
            return readInt(text)  #76 (line in Coconut source)
        _coconut_case_item_3 = tp  #77 (line in Coconut source)
        if _coconut.bool():  #77 (line in Coconut source)
            return readDouble(text)  #77 (line in Coconut source)
        _coconut_case_item_4 = tp  #78 (line in Coconut source)
        if _coconut.bool():  #78 (line in Coconut source)
            return parseTimeOpt("%Y-%m-%d", text)  #78 (line in Coconut source)
        return readMaybe(text, tp)  #79 (line in Coconut source)


else:  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    @_coconut_match_params('0 tp, text', {"tp": 'T.Any', "text": 'str', "return": 'Maybe[T.Any]'})  #71 (line in Coconut source)
    def parseAs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #71 (line in Coconut source)
        """Text as a value of a type."""  #71 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #71 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #71 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #71 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #71 (line in Coconut source)
        if not _coconut_match_check_0:  #74 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #74 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("text" in _coconut_match_kwargs)):  #74 (line in Coconut source)
                if _coconut_match_args[0] == str:  #74 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("text")  #74 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_0  #74 (line in Coconut source)
                    if not _coconut_match_kwargs:  #74 (line in Coconut source)
                        _coconut_match_check_0 = True  #74 (line in Coconut source)
            if _coconut_match_check_0:  #74 (line in Coconut source)
                text = _coconut_match_set_name_text  #74 (line in Coconut source)

                return _coconut_tail_call_of(Just)(text)  #74 (line in Coconut source)

        if not _coconut_match_check_0:  #75 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #75 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("text" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #75 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("text")  #75 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_1  #75 (line in Coconut source)
                    if not _coconut_match_kwargs:  #75 (line in Coconut source)
                        _coconut_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)
                text = _coconut_match_set_name_text  #75 (line in Coconut source)

                return _coconut_tail_call_of(readBool)(text)  #75 (line in Coconut source)

        if not _coconut_match_check_0:  #76 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("text" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                if _coconut_match_args[0] == int:  #76 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("text")  #76 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_2  #76 (line in Coconut source)
                    if not _coconut_match_kwargs:  #76 (line in Coconut source)
                        _coconut_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)
                text = _coconut_match_set_name_text  #76 (line in Coconut source)

                return _coconut_tail_call_of(readInt)(text)  #76 (line in Coconut source)

        if not _coconut_match_check_0:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #77 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("text" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                if _coconut_match_args[0] == float:  #77 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("text")  #77 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_3  #77 (line in Coconut source)
                    if not _coconut_match_kwargs:  #77 (line in Coconut source)
                        _coconut_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)
                text = _coconut_match_set_name_text  #77 (line in Coconut source)

                return _coconut_tail_call_of(readDouble)(text)  #77 (line in Coconut source)

        if not _coconut_match_check_0:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #78 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("text" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                if _coconut_match_args[0] == Day:  #78 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("text")  #78 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_4  #78 (line in Coconut source)
                    if not _coconut_match_kwargs:  #78 (line in Coconut source)
                        _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                text = _coconut_match_set_name_text  #78 (line in Coconut source)

                return _coconut_tail_call_of(parseTimeOpt)("%Y-%m-%d", text)  #78 (line in Coconut source)

        if not _coconut_match_check_0:  #79 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #79 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("text" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #79 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("text")  #79 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_5  #79 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_6  #79 (line in Coconut source)
                if not _coconut_match_kwargs:  #79 (line in Coconut source)
                    _coconut_match_check_0 = True  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #79 (line in Coconut source)
                text = _coconut_match_set_name_text  #79 (line in Coconut source)

                return _coconut_tail_call_of(readMaybe)(text, tp)  #79 (line in Coconut source)



        if _coconut_match_check_0 is False:  #71 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def parseAs', _coconut_match_args, _coconut_match_kwargs)  #71 (line in Coconut source)




__all__ = [  #82 (line in Coconut source)
    "isNullish",  #83 (line in Coconut source)
    "MISSING",  #84 (line in Coconut source)
    "parseAs",  #85 (line in Coconut source)
    "parseTimeOpt",  #86 (line in Coconut source)
    "readBool",  #87 (line in Coconut source)
    "readDouble",  #88 (line in Coconut source)
    "readInt",  #89 (line in Coconut source)
    "readTime"]  #90 (line in Coconut source)
