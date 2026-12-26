#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe466a911

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/RIO/Prelude/Display.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
RIO.Prelude.Display: showing things to people, as log messages do. A
Utf8Builder is a str.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
import numbers as _numbers  #7 (line in Coconut source)

from prelude.base.classes import noInstance  #9 (line in Coconut source)
from prelude.base.instances import defines  #10 (line in Coconut source)
from prelude.base.instances import method  #10 (line in Coconut source)
from prelude.base.show import show  #11 (line in Coconut source)
from prelude.Control.Exception import displayException  #12 (line in Coconut source)
from prelude.System.Process.Typed import ProcessConfig  #13 (line in Coconut source)
from prelude.System.Process.Typed import setEnvInherit  #13 (line in Coconut source)
from prelude.UnliftIO.IO.File import writeBinaryFile  #14 (line in Coconut source)

if TYPE_CHECKING:  #16 (line in Coconut source)
    Utf8Builder = _coconut.TypeAliasType("Utf8Builder", 'str')  # type: _coconut.typing.TypeAlias  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    Utf8Builder = _coconut_type_alias('Utf8Builder', 'str', _coconut.globals())  #16 (line in Coconut source)



if TYPE_CHECKING:  #19 (line in Coconut source)
    @_coconut_tco  #19 (line in Coconut source)
    def display(x: T.Any) -> Utf8Builder:  #19 (line in Coconut source)
        """
    class Display a where
        display :: a -> Utf8Builder
        textDisplay :: a -> Text
    -- something as a person would write it: a str is itself, and a type of
    --  yours says how with a __display__ method. (For what a programmer
    --  would write, there's displayShow)
    """  #19 (line in Coconut source)

        _coconut_case_x_0 = x  #29 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__display__"):  #29 (line in Coconut source)
            return method(_coconut_case_x_0, "__display__")()  #29 (line in Coconut source)
        if _coconut.isinstance(x, str):  #30 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #30 (line in Coconut source)
            return str(_coconut_case_x_1)  #30 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(BaseException, _coconut.typing.cast(BaseException, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #31 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #31 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #31 (line in Coconut source)
            return displayException(_coconut_case_x_2)  #31 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(ProcessConfig, _coconut.typing.cast(ProcessConfig, None))  # type: ignore  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #32 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  # type: ignore  #32 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  # type: ignore  #32 (line in Coconut source)
            return show(setEnvInherit(_coconut_case_x_3))  # type: ignore  #32 (line in Coconut source)
        _coconut_case_item_0 = x  #33 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_numbers.Number, _coconut.typing.cast(_numbers.Number, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #33 (line in Coconut source)
        if _coconut.bool():  #33 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #33 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_2)  #33 (line in Coconut source)
            if not (isinstance)(_coconut_case_x_4, bool):  #33 (line in Coconut source)
                return str(_coconut_case_x_4)  #33 (line in Coconut source)
        _coconut_case_x_5 = _coconut_sentinel  #34 (line in Coconut source)
        return noInstance("Display", _coconut_case_x_5)  #34 (line in Coconut source)


else:  #19 (line in Coconut source)
    @_coconut_tco  #19 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Utf8Builder'})  #19 (line in Coconut source)
    def display(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #19 (line in Coconut source)
        """
    class Display a where
        display :: a -> Utf8Builder
        textDisplay :: a -> Text
    -- something as a person would write it: a str is itself, and a type of
    --  yours says how with a __display__ method. (For what a programmer
    --  would write, there's displayShow)
    """  #19 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #19 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #19 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #19 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #19 (line in Coconut source)
        if not _coconut_match_check_0:  #29 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #29 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #29 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #29 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #29 (line in Coconut source)
                if not _coconut_match_kwargs:  #29 (line in Coconut source)
                    _coconut_match_check_0 = True  #29 (line in Coconut source)
            if _coconut_match_check_0:  #29 (line in Coconut source)
                x = _coconut_match_set_name_x  #29 (line in Coconut source)
                if (defines)(x, "__display__"):  #29 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__display__"))()  #29 (line in Coconut source)
                else:  #29 (line in Coconut source)
                    _coconut_match_check_0 = False  #29 (line in Coconut source)

        if not _coconut_match_check_0:  #30 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #30 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #30 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #30 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, str):  #30 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #30 (line in Coconut source)
                    if not _coconut_match_kwargs:  #30 (line in Coconut source)
                        _coconut_match_check_0 = True  #30 (line in Coconut source)
            if _coconut_match_check_0:  #30 (line in Coconut source)
                x = _coconut_match_set_name_x  #30 (line in Coconut source)

                return str(x)  #30 (line in Coconut source)

        if not _coconut_match_check_0:  #31 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #31 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #31 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #31 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, BaseException):  #31 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #31 (line in Coconut source)
                    if not _coconut_match_kwargs:  #31 (line in Coconut source)
                        _coconut_match_check_0 = True  #31 (line in Coconut source)
            if _coconut_match_check_0:  #31 (line in Coconut source)
                x = _coconut_match_set_name_x  #31 (line in Coconut source)

                return _coconut_tail_call_of(displayException)(x)  #31 (line in Coconut source)

        if not _coconut_match_check_0:  # type: ignore  #32 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #32 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #32 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #32 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, ProcessConfig):  # type: ignore  #32 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  # type: ignore  #32 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #32 (line in Coconut source)
                        _coconut_match_check_0 = True  # type: ignore  #32 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #32 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #32 (line in Coconut source)

                return _coconut_tail_call_of(show)(setEnvInherit(x))  # type: ignore  #32 (line in Coconut source)

        if not _coconut_match_check_0:  #33 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #33 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #33 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #33 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, _numbers.Number):  #33 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #33 (line in Coconut source)
                    if not _coconut_match_kwargs:  #33 (line in Coconut source)
                        _coconut_match_check_0 = True  #33 (line in Coconut source)
            if _coconut_match_check_0:  #33 (line in Coconut source)
                x = _coconut_match_set_name_x  #33 (line in Coconut source)
                if not (isinstance)(x, bool):  #33 (line in Coconut source)

                    return str(x)  #33 (line in Coconut source)
                else:  #33 (line in Coconut source)
                    _coconut_match_check_0 = False  #33 (line in Coconut source)

        if not _coconut_match_check_0:  #34 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #34 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #34 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #34 (line in Coconut source)
                if not _coconut_match_kwargs:  #34 (line in Coconut source)
                    _coconut_match_check_0 = True  #34 (line in Coconut source)
            if _coconut_match_check_0:  #34 (line in Coconut source)
                x = _coconut_match_set_name_x  #34 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Display", x)  #34 (line in Coconut source)



        if _coconut_match_check_0 is False:  #19 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def display', _coconut_match_args, _coconut_match_kwargs)  #19 (line in Coconut source)




textDisplay = display  #37 (line in Coconut source)


@_coconut_tco  #40 (line in Coconut source)
def displayShow(x: T.Any) -> Utf8Builder:  #40 (line in Coconut source)
    """
    displayShow :: Show a => a -> Utf8Builder
    """  #43 (line in Coconut source)
    return _coconut_tail_call_of(show)(x)  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayShow)  #40 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def displayBytesUtf8(bs: bytes) -> Utf8Builder:  #47 (line in Coconut source)
    """
    displayBytesUtf8 :: ByteString -> Utf8Builder
    -- text in UTF-8 (whatever isn't becomes replacement characters)
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of(bs.decode)(errors="replace")  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayBytesUtf8)  #47 (line in Coconut source)


def utf8BuilderToText(builder: Utf8Builder) -> str:  #55 (line in Coconut source)
    """
    utf8BuilderToText :: Utf8Builder -> Text
    """  #58 (line in Coconut source)
    return builder  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(utf8BuilderToText)  #55 (line in Coconut source)


utf8BuilderToLazyText = utf8BuilderToText  #62 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def writeFileUtf8Builder(path: str, builder: Utf8Builder) -> T.Any:  #65 (line in Coconut source)
    """
    writeFileUtf8Builder :: MonadIO m => FilePath -> Utf8Builder -> m ()
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(writeBinaryFile)(path, builder.encode())  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeFileUtf8Builder)  #65 (line in Coconut source)


__all__ = [  #72 (line in Coconut source)
    "display",  #73 (line in Coconut source)
    "textDisplay",  #74 (line in Coconut source)
    "displayShow",  #75 (line in Coconut source)
    "displayBytesUtf8",  #76 (line in Coconut source)
    "utf8BuilderToText",  #77 (line in Coconut source)
    "utf8BuilderToLazyText",  #78 (line in Coconut source)
    "writeFileUtf8Builder",  #79 (line in Coconut source)
    "Utf8Builder"]  #80 (line in Coconut source)
