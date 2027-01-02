#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4d1c5c19

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Copilot/Compile/C99.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Copilot.Compile.C99: a specification as C (the copilot-c99 package), which needs no
memory but its own static variables, and always as much time for a step.

compile("heater", spec) writes three files: heater.h, to include where it's used;
heater_types.h, with the structs; and heater.c. The program that's watched has the
external variables, and a function for each trigger. It calls step() again and again.

What a step does is what Copilot.Interpret says it does (which the tests check, by compiling
random specifications), except that C leaves it open what happens when numbers of
32 or 64 bits with a sign become too large: compile with -fwrapv if that can happen,
so that they wrap around. Haskell's C differs in some other places too: there,
(-7) % 3 is -1, and numbers of 8 or 16 bits don't wrap around before they're
used in something else.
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.base.classes import pure  #19 (line in Coconut source)
from prelude.base.do_notation import do  #20 (line in Coconut source)
from prelude.base.foldable import traverse  #21 (line in Coconut source)
from prelude.base.io import IO  #22 (line in Coconut source)
from prelude.base.io import writeFile  #22 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)
from prelude.base.types import Unit  #23 (line in Coconut source)
from prelude.Control.Monad.State import get  #24 (line in Coconut source)
from prelude.Control.Monad.State import modify  #24 (line in Coconut source)
from prelude.Control.Monad.State import put  #24 (line in Coconut source)
from prelude.Control.Monad.State import runState  #24 (line in Coconut source)
from prelude.Control.Monad.State import State  #24 (line in Coconut source)
from prelude.Copilot import Core as _C  #25 (line in Coconut source)
from prelude.Copilot.Core import badUsage  #26 (line in Coconut source)
from prelude.Copilot.Core import CopilotError  #26 (line in Coconut source)
from prelude.Copilot.Core import Float  #26 (line in Coconut source)
from prelude.Copilot.Core import impossible  #26 (line in Coconut source)
from prelude.Copilot.Core import isArray  #26 (line in Coconut source)
from prelude.Copilot.Core import isFloating  #26 (line in Coconut source)
from prelude.Copilot.Core import isIntegral  #26 (line in Coconut source)
from prelude.Copilot.Core import isStruct  #26 (line in Coconut source)
from prelude.Copilot.Core import Spec  #26 (line in Coconut source)
from prelude.Copilot.Core import Stream  #26 (line in Coconut source)
from prelude.Copilot.Core import Trigger  #26 (line in Coconut source)
from prelude.Copilot.Core import typeSize  #26 (line in Coconut source)
from prelude.Copilot.Core import UExpr  #26 (line in Coconut source)
from prelude.Data.Int import Int16  #41 (line in Coconut source)
from prelude.Data.Int import Int32  #41 (line in Coconut source)
from prelude.Data.Int import Int64  #41 (line in Coconut source)
from prelude.Data.Int import Int8  #41 (line in Coconut source)
from prelude.Data.Word import Word16  #42 (line in Coconut source)
from prelude.Data.Word import Word32  #42 (line in Coconut source)
from prelude.Data.Word import Word64  #42 (line in Coconut source)
from prelude.Data.Word import Word8  #42 (line in Coconut source)
from prelude.Language.C99 import Simple as _A  #43 (line in Coconut source)
from prelude.System.Directory import createDirectoryIfMissing  #44 (line in Coconut source)
from prelude.System.FilePath import joinPath  #45 (line in Coconut source)
from prelude.Text.PrettyPrint import render  #46 (line in Coconut source)


class CSettings(_coconut.NamedTuple("CSettings", [("cSettingsStepFunctionName", 'str'), ("cSettingsOutputDirectory", 'str')])):  #49 (line in Coconut source)
    """
    data CSettings = CSettings
      { cSettingsStepFunctionName :: String, cSettingsOutputDirectory :: FilePath }
    """  #56 (line in Coconut source)


    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('cSettingsStepFunctionName', 'cSettingsOutputDirectory')  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        cSettingsStepFunctionName: str  #49 (line in Coconut source)
        cSettingsOutputDirectory: str  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cSettingsStepFunctionName, cSettingsOutputDirectory,) = _coconut.data_field_getters(2)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    def __new__(cls,  #49 (line in Coconut source)
        cSettingsStepFunctionName: str="step",  #50 (line in Coconut source)
        cSettingsOutputDirectory: str="."):  #51 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (cSettingsStepFunctionName, cSettingsOutputDirectory))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #49 (line in Coconut source)
        _field_defaults = {"cSettingsStepFunctionName": __new__.__defaults__[0], "cSettingsOutputDirectory": __new__.__defaults__[1]}  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cSettingsStepFunctionName', 'cSettingsOutputDirectory'))  #49 (line in Coconut source)

def mkDefaultCSettings() -> CSettings:  #59 (line in Coconut source)
    """
    mkDefaultCSettings :: CSettings
    """  #62 (line in Coconut source)
    return CSettings()  #63 (line in Coconut source)


# Names:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkDefaultCSettings)  #59 (line in Coconut source)


def _stream_name(number: int) -> str:  #69 (line in Coconut source)
    return f"s{number}"  #69 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stream_name)  #69 (line in Coconut source)


def _index_name(number: int) -> str:  #70 (line in Coconut source)
    return f"s{number}_idx"  #70 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_index_name)  #70 (line in Coconut source)


def _get_name(number: int) -> str:  #71 (line in Coconut source)
    return f"s{number}_get"  #71 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_name)  #71 (line in Coconut source)


def _gen_name(number: int) -> str:  #72 (line in Coconut source)
    return f"s{number}_gen"  #72 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gen_name)  #72 (line in Coconut source)


def _copy_name(name: str) -> str:  #73 (line in Coconut source)
    return f"{name}_cpy"  #73 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_copy_name)  #73 (line in Coconut source)


def _guard_name(name: str) -> str:  #74 (line in Coconut source)
    return f"{name}_guard"  #74 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_guard_name)  #74 (line in Coconut source)


def _arg_name(name: str, n: int) -> str:  #75 (line in Coconut source)
    return f"{name}_arg{n}"  #75 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arg_name)  #75 (line in Coconut source)


def _temp_name(name: str, n: int) -> str:  #76 (line in Coconut source)
    return f"{name}_arg_temp{n}"  #76 (line in Coconut source)


# Types:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_temp_name)  #76 (line in Coconut source)


_TYPES = {  #82 (line in Coconut source)
    bool: "bool", Int8: "int8_t", Int16: "int16_t", Int32: "int32_t", Int64: "int64_t",  #83 (line in Coconut source)
    Word8: "uint8_t", Word16: "uint16_t", Word32: "uint32_t", Word64: "uint64_t"}  #84 (line in Coconut source)


if TYPE_CHECKING:  #88 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    def _type(tp: T.Any) -> _A.AnyType:  #88 (line in Coconut source)

        _coconut_case_tp_0 = tp  #90 (line in Coconut source)
        if _coconut_case_tp_0 is Float:  #90 (line in Coconut source)
            return _A.TypeSpec(_A.Float())  #90 (line in Coconut source)
        _coconut_case_tp_1 = tp  #91 (line in Coconut source)
        if _coconut_case_tp_1 is float:  #91 (line in Coconut source)
            return _A.TypeSpec(_A.Double())  #91 (line in Coconut source)
        _coconut_case_tp_2 = tp  #92 (line in Coconut source)
        if isArray(_coconut_case_tp_2):  #92 (line in Coconut source)
            _coconut_where_size_0, _coconut_where_element_0 = _C.arrayParts(_coconut_case_tp_2)  #93 (line in Coconut source)
            return _A.Array(_type(_coconut_where_element_0), Just(_A.LitInt(_coconut_where_size_0)))  #92 (line in Coconut source)

        _coconut_case_tp_3 = _coconut_sentinel  #94 (line in Coconut source)
        if isStruct(_coconut_case_tp_3):  #94 (line in Coconut source)
            if not _C.structFields(_coconut_case_tp_3):  #95 (line in Coconut source)
                raise CopilotError(f"{_C.typeName(_coconut_case_tp_3)} has no fields, which C doesn't allow")  #96 (line in Coconut source)
            return _A.TypeSpec(_A.Struct(_C.typeName(_coconut_case_tp_3)))  #94 (line in Coconut source)

        _coconut_case_tp_4 = _coconut_sentinel  #97 (line in Coconut source)
        return _A.TypeSpec(_A.TypedefName(_TYPES[_coconut_case_tp_4]))  #97 (line in Coconut source)


else:  #88 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'T.Any', "return": '_A.AnyType'})  #88 (line in Coconut source)
    def _type(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #88 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #88 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #88 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #88 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #88 (line in Coconut source)
        if not _coconut_match_check_0:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #90 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #90 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_0  #90 (line in Coconut source)
                if not _coconut_match_kwargs:  #90 (line in Coconut source)
                    _coconut_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #90 (line in Coconut source)
                if tp is Float:  #90 (line in Coconut source)

                    return _coconut_tail_call_of(_A.TypeSpec)(_A.Float())  #90 (line in Coconut source)
                else:  #90 (line in Coconut source)
                    _coconut_match_check_0 = False  #90 (line in Coconut source)

        if not _coconut_match_check_0:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #91 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #91 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_1  #91 (line in Coconut source)
                if not _coconut_match_kwargs:  #91 (line in Coconut source)
                    _coconut_match_check_0 = True  #91 (line in Coconut source)
            if _coconut_match_check_0:  #91 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #91 (line in Coconut source)
                if tp is float:  #91 (line in Coconut source)

                    return _coconut_tail_call_of(_A.TypeSpec)(_A.Double())  #91 (line in Coconut source)
                else:  #91 (line in Coconut source)
                    _coconut_match_check_0 = False  #91 (line in Coconut source)

        if not _coconut_match_check_0:  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #92 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #92 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #92 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_2  #92 (line in Coconut source)
                if not _coconut_match_kwargs:  #92 (line in Coconut source)
                    _coconut_match_check_0 = True  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #92 (line in Coconut source)
                if isArray(tp):  #92 (line in Coconut source)

                    _coconut_where_size_0, _coconut_where_element_0 = _C.arrayParts(tp)  #93 (line in Coconut source)
                    return _coconut_tail_call_of(_A.Array)(_type(_coconut_where_element_0), Just(_A.LitInt(_coconut_where_size_0)))  #92 (line in Coconut source)

                else:  #92 (line in Coconut source)
                    _coconut_match_check_0 = False  #92 (line in Coconut source)

        if not _coconut_match_check_0:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #94 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #94 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_3  #94 (line in Coconut source)
                if not _coconut_match_kwargs:  #94 (line in Coconut source)
                    _coconut_match_check_0 = True  #94 (line in Coconut source)
            if _coconut_match_check_0:  #94 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #94 (line in Coconut source)
                if isStruct(tp):  #94 (line in Coconut source)

                    if not _C.structFields(tp):  #95 (line in Coconut source)
                        raise CopilotError(f"{_C.typeName(tp)} has no fields, which C doesn't allow")  #96 (line in Coconut source)
                    return _coconut_tail_call_of(_A.TypeSpec)(_A.Struct(_C.typeName(tp)))  #94 (line in Coconut source)

                else:  #94 (line in Coconut source)
                    _coconut_match_check_0 = False  #94 (line in Coconut source)

        if not _coconut_match_check_0:  #97 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #97 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #97 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_4  #97 (line in Coconut source)
                if not _coconut_match_kwargs:  #97 (line in Coconut source)
                    _coconut_match_check_0 = True  #97 (line in Coconut source)
            if _coconut_match_check_0:  #97 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #97 (line in Coconut source)

                return _coconut_tail_call_of(_A.TypeSpec)(_A.TypedefName(_TYPES[tp]))  #97 (line in Coconut source)



        if _coconut_match_check_0 is False:  #88 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _type', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)




_SIZE_T = _A.TypeSpec(_A.TypedefName("size_t"))  #100 (line in Coconut source)
_VOID = _A.TypeSpec(_A.Void())  #101 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def _element_type(tp: T.Any) -> T.Any:  #104 (line in Coconut source)
    """What an array has in it, if what it has are arrays as well."""  #105 (line in Coconut source)
    while True:  #104 (line in Coconut source)
        if isArray(tp):  #106 (line in Coconut source)
            try:  #106 (line in Coconut source)
                _coconut_tre_check_0 = _element_type is _coconut_recursive_func_0  #106 (line in Coconut source)
            except _coconut.NameError:  #106 (line in Coconut source)
                _coconut_tre_check_0 = False  #106 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #106 (line in Coconut source)
                (tp,) = (_C.arrayParts(tp)[1],)  #106 (line in Coconut source)
                continue  #106 (line in Coconut source)
            else:  #106 (line in Coconut source)
                return _coconut_tail_call_of(_element_type)(_C.arrayParts(tp)[1])  #106 (line in Coconut source)
        return tp  #106 (line in Coconut source)
        return None  #104 (line in Coconut source)


_coconut_recursive_func_0 = _element_type  #104 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_element_type)  #104 (line in Coconut source)


def _is_signed(tp: T.Any) -> bool:  #109 (line in Coconut source)
    return tp in (Int8, Int16, Int32, Int64)  #109 (line in Coconut source)


# Pieces of C:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_signed)  #109 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def _call(name: str, *args: _A.Expr) -> _A.Expr:  #115 (line in Coconut source)
    return _coconut_tail_call_of(_A.Funcall)(_A.Ident_(name), args)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call)  #115 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def _assign(to: _A.Expr, value: _A.Expr) -> _A.Stmt:  #118 (line in Coconut source)
    return _coconut_tail_call_of(_A.ExprStmt)(  #118 (line in Coconut source)
        _A.AssignOp("=", to, value))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_assign)  #118 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def _store(tp: T.Any, to: _A.Expr, value: _A.Expr) -> _A.Stmt:  #123 (line in Coconut source)
    """An assignment, which copies the elements of arrays."""  #124 (line in Coconut source)
    if not isArray(tp):  #126 (line in Coconut source)
        return _coconut_tail_call_of(_assign)(to, value)  #126 (line in Coconut source)
    return _coconut_tail_call_of(_A.ExprStmt)(_call(  #127 (line in Coconut source)
            "memcpy",  #128 (line in Coconut source)
            to,  #129 (line in Coconut source)
            value,  #130 (line in Coconut source)
            _A.LitInt(typeSize(tp)) * _A.SizeOfType(_type(_element_type(tp)))))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_store)  #123 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def _variable(  #136 (line in Coconut source)
    tp: _A.AnyType,  #137 (line in Coconut source)
    name: str,  #138 (line in Coconut source)
    init: T.Any=nothing,  #139 (line in Coconut source)
    storage: T.Any=nothing  #140 (line in Coconut source)
    ) -> _A.Decln:  #141 (line in Coconut source)
    return _coconut_tail_call_of(_A.VarDecln)(storage, tp, name, init)  #142 (line in Coconut source)


# Values:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_variable)  #136 (line in Coconut source)


if TYPE_CHECKING:  #148 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    def _constant(tp: T.Any, x: T.Any) -> _A.Expr:  #148 (line in Coconut source)

        _coconut_case_tp_5 = tp  #150 (line in Coconut source)
        _coconut_case_x_0 = x  #150 (line in Coconut source)
        if _coconut_case_tp_5 is bool:  #150 (line in Coconut source)
            return _A.LitBool(_coconut_case_x_0)  #150 (line in Coconut source)
        _coconut_case_tp_6 = tp  #151 (line in Coconut source)
        _coconut_case_x_1 = x  #151 (line in Coconut source)
        if isIntegral(_coconut_case_tp_6):  #151 (line in Coconut source)
            return _A.Cast(_type(_coconut_case_tp_6), _whole(int(_coconut_case_x_1), _coconut_case_tp_6))  #151 (line in Coconut source)
        _coconut_case_tp_7 = _coconut_sentinel  #152 (line in Coconut source)
        _coconut_case_x_2 = x  #152 (line in Coconut source)
        if isFloating(_coconut_case_tp_7):  #152 (line in Coconut source)
            return _A.Cast(_type(_coconut_case_tp_7), _number(_coconut_case_tp_7, _coconut_case_x_2))  #152 (line in Coconut source)
        _coconut_case_tp_8 = _coconut_sentinel  #153 (line in Coconut source)
        return _A.InitVal(_type(_coconut_case_tp_8), _items(_coconut_case_tp_8, x))  #153 (line in Coconut source)


else:  #148 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    @_coconut_match_params('0 tp, x', {"tp": 'T.Any', "x": 'T.Any', "return": '_A.Expr'})  #148 (line in Coconut source)
    def _constant(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #148 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #148 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #148 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #148 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #148 (line in Coconut source)
        if not _coconut_match_check_1:  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #150 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #150 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #150 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #150 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_5  #150 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  #150 (line in Coconut source)
                if not _coconut_match_kwargs:  #150 (line in Coconut source)
                    _coconut_match_check_1 = True  #150 (line in Coconut source)
            if _coconut_match_check_1:  #150 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #150 (line in Coconut source)
                x = _coconut_match_set_name_x  #150 (line in Coconut source)
                if tp is bool:  #150 (line in Coconut source)

                    return _coconut_tail_call_of(_A.LitBool)(x)  #150 (line in Coconut source)
                else:  #150 (line in Coconut source)
                    _coconut_match_check_1 = False  #150 (line in Coconut source)

        if not _coconut_match_check_1:  #151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #151 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #151 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #151 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_7  #151 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_8  #151 (line in Coconut source)
                if not _coconut_match_kwargs:  #151 (line in Coconut source)
                    _coconut_match_check_1 = True  #151 (line in Coconut source)
            if _coconut_match_check_1:  #151 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #151 (line in Coconut source)
                x = _coconut_match_set_name_x  #151 (line in Coconut source)
                if isIntegral(tp):  #151 (line in Coconut source)

                    return _coconut_tail_call_of(_A.Cast)(_type(tp), _whole(int(x), tp))  #151 (line in Coconut source)
                else:  #151 (line in Coconut source)
                    _coconut_match_check_1 = False  #151 (line in Coconut source)

        if not _coconut_match_check_1:  #152 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #152 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #152 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #152 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #152 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_9  #152 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #152 (line in Coconut source)
                if not _coconut_match_kwargs:  #152 (line in Coconut source)
                    _coconut_match_check_1 = True  #152 (line in Coconut source)
            if _coconut_match_check_1:  #152 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #152 (line in Coconut source)
                x = _coconut_match_set_name_x  #152 (line in Coconut source)
                if isFloating(tp):  #152 (line in Coconut source)

                    return _coconut_tail_call_of(_A.Cast)(_type(tp), _number(tp, x))  #152 (line in Coconut source)
                else:  #152 (line in Coconut source)
                    _coconut_match_check_1 = False  #152 (line in Coconut source)

        if not _coconut_match_check_1:  #153 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #153 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #153 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #153 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #153 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_11  #153 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12  #153 (line in Coconut source)
                if not _coconut_match_kwargs:  #153 (line in Coconut source)
                    _coconut_match_check_1 = True  #153 (line in Coconut source)
            if _coconut_match_check_1:  #153 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #153 (line in Coconut source)
                x = _coconut_match_set_name_x  #153 (line in Coconut source)

                return _coconut_tail_call_of(_A.InitVal)(_type(tp), _items(tp, x))  #153 (line in Coconut source)



        if _coconut_match_check_1 is False:  #148 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _constant', _coconut_match_args, _coconut_match_kwargs)  #148 (line in Coconut source)




@_coconut_tco  #156 (line in Coconut source)
def _whole(x: int, tp: T.Any) -> _A.Expr:  #156 (line in Coconut source)
    """A number, which C reads as an int, so the smallest one of all has to be calculated."""  #157 (line in Coconut source)
    if x == -2**63:  #159 (line in Coconut source)
        return _A.LitInt(x + 1) - _A.LitInt(1)  #159 (line in Coconut source)
    if x >= 2**63:  #160 (line in Coconut source)
        return _coconut_tail_call_of(_A.Ident_)(f"{x}U")  #160 (line in Coconut source)
    return _coconut_tail_call_of(_A.LitInt)(x)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_whole)  #156 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def _number(tp: T.Any, x: float) -> _A.Expr:  #165 (line in Coconut source)
    if (isinstance)(x, Float):  #166 (line in Coconut source)
        return _coconut_tail_call_of(_A.LitFloat)(x._shortest())  #166 (line in Coconut source)
    return _coconut_tail_call_of(_A.LitDouble)(float(x))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #165 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def _plain(tp: T.Any, x: int) -> _A.Expr:  #169 (line in Coconut source)
    """A number that needs no cast."""  #170 (line in Coconut source)
    if isFloating(tp):  #171 (line in Coconut source)
        return _coconut_tail_call_of(_number)(tp, tp(x))  #171 (line in Coconut source)
    return _coconut_tail_call_of(_A.LitInt)(x)  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #169 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def _init(tp: T.Any, x: T.Any) -> _A.Init:  #174 (line in Coconut source)
    if isArray(tp) or isStruct(tp):  #176 (line in Coconut source)
        return _coconut_tail_call_of(_A.InitList)(_items(tp, x))  #175 (line in Coconut source)
    return _coconut_tail_call_of(_A.InitExpr)(_constant(tp, x))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_init)  #174 (line in Coconut source)


if TYPE_CHECKING:  #181 (line in Coconut source)
    def _items(tp: T.Any, x: T.Any) -> _coconut.typing.Sequence[_A.InitItem]:  #181 (line in Coconut source)

        _coconut_case_tp_9 = tp  #183 (line in Coconut source)
        _coconut_case_x_3 = x  #183 (line in Coconut source)
        if isArray(_coconut_case_tp_9):  #183 (line in Coconut source)
            _coconut_where_element_1 = _C.arrayParts(_coconut_case_tp_9)[1]  #186 (line in Coconut source)
            return [_A.InitItem(nothing, _init(_coconut_where_element_1, y)) for y in _coconut_case_x_3]  #184 (line in Coconut source)

        return [_A.InitItem(nothing, _init(tp, y)) for tp, _, y in _C.toValues(x)]  #187 (line in Coconut source)


# Expressions. Some need statements before them, and variables:


else:  #181 (line in Coconut source)
    @_coconut_match_params('0 tp, x', {"tp": 'T.Any', "x": 'T.Any', "return": '_coconut.typing.Sequence[_A.InitItem]'})  #181 (line in Coconut source)
    def _items(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #181 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #181 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #181 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #181 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #181 (line in Coconut source)
        if not _coconut_match_check_2:  #183 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #183 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #183 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #183 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_13  #183 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_14  #183 (line in Coconut source)
                if not _coconut_match_kwargs:  #183 (line in Coconut source)
                    _coconut_match_check_2 = True  #183 (line in Coconut source)
            if _coconut_match_check_2:  #183 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #183 (line in Coconut source)
                x = _coconut_match_set_name_x  #183 (line in Coconut source)
                if isArray(tp):  #183 (line in Coconut source)

                    _coconut_where_element_1 = _C.arrayParts(tp)[1]  #186 (line in Coconut source)
                    return [_A.InitItem(nothing, _init(_coconut_where_element_1, y)) for y in x]  #184 (line in Coconut source)

                else:  #183 (line in Coconut source)
                    _coconut_match_check_2 = False  #183 (line in Coconut source)

        if not _coconut_match_check_2:  #187 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #187 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #187 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #187 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_15  #187 (line in Coconut source)
                if not _coconut_match_kwargs:  #187 (line in Coconut source)
                    _coconut_match_check_2 = True  #187 (line in Coconut source)
            if _coconut_match_check_2:  #187 (line in Coconut source)
                x = _coconut_match_set_name_x  #187 (line in Coconut source)

                return [_A.InitItem(nothing, _init(tp, y)) for tp, _, y in _C.toValues(x)]  #187 (line in Coconut source)






        if _coconut_match_check_2 is False:  #181 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _items', _coconut_match_args, _coconut_match_kwargs)  #181 (line in Coconut source)




class _Code(_coconut.NamedTuple("_Code", [("counter", 'int'), ("declns", '_coconut.typing.Sequence[_A.Decln]'), ("stmts", '_coconut.typing.Sequence[_A.Stmt]'), ("nested", 'bool')])):  #193 (line in Coconut source)
    """
    A number for the next variable, the variables that there are, and the statements, which
    are nested if they're only for some of the steps.
    """  #202 (line in Coconut source)


    __slots__ = ()  #193 (line in Coconut source)
    _coconut_is_data = True  #193 (line in Coconut source)
    __match_args__ = ('counter', 'declns', 'stmts', 'nested')  #193 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #193 (line in Coconut source)
    def __eq__(self, other):  #193 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #193 (line in Coconut source)
    def __hash__(self):  #193 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #193 (line in Coconut source)
    if not TYPE_CHECKING:  #193 (line in Coconut source)
        counter: int  #193 (line in Coconut source)
        declns: _coconut.typing.Sequence[_A.Decln]  #193 (line in Coconut source)
        stmts: _coconut.typing.Sequence[_A.Stmt]  #193 (line in Coconut source)
        nested: bool  #193 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #193 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #193 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #193 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #193 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #193 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (counter, declns, stmts, nested,) = _coconut.data_field_getters(4)  #193 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #193 (line in Coconut source)
    def __new__(cls,  #193 (line in Coconut source)
        counter: int=0,  #194 (line in Coconut source)
        declns: _coconut.typing.Sequence[_A.Decln]=(),  #195 (line in Coconut source)
        stmts: _coconut.typing.Sequence[_A.Stmt]=(),  #196 (line in Coconut source)
        nested: bool=False):  #197 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (counter, declns, stmts, nested))  #193 (line in Coconut source)
    if not TYPE_CHECKING:  #193 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #193 (line in Coconut source)
        _field_defaults = {"counter": __new__.__defaults__[0], "declns": __new__.__defaults__[1], "stmts": __new__.__defaults__[2], "nested": __new__.__defaults__[3]}  #193 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('counter', 'declns', 'stmts', 'nested'))  #193 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #205 (line in Coconut source)
if TYPE_CHECKING:  #205 (line in Coconut source)
    _Coded = _coconut.TypeAliasType("_Coded", 'State[_Code, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #205 (line in Coconut source)
else:  #205 (line in Coconut source)
    _Coded = _coconut_type_alias('_Coded', 'State[_Code, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #205 (line in Coconut source)



@_coconut_tco  #208 (line in Coconut source)
def _declare(*declns: _A.Decln) -> _Coded[Unit]:  #208 (line in Coconut source)
    return _coconut_tail_call_of(modify)(lambda code: code._replace(declns=[*code.declns, *declns]))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_declare)  #208 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def _do(*stmts: _A.Stmt) -> _Coded[Unit]:  #212 (line in Coconut source)
    return _coconut_tail_call_of(modify)(lambda code: code._replace(stmts=[*code.stmts, *stmts]))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_do)  #212 (line in Coconut source)


@do  #216 (line in Coconut source)
@_coconut_lazy_annotated  #217 (line in Coconut source)
async def _new_variable(tp: T.Any) -> _Coded[_A.Expr]:  #217 (line in Coconut source)
    code = await get  #218 (line in Coconut source)
    name = f"_v{code.counter}"  #219 (line in Coconut source)
    await put(code._replace(counter=code.counter + 1))  #220 (line in Coconut source)
    await _declare(_variable(_type(tp), name))  #221 (line in Coconut source)
    return pure(_A.Ident_(name))  #222 (line in Coconut source)



if TYPE_CHECKING:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    def _expr(expr: _C.Expr) -> _Coded[_A.Expr]:  #225 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, _C.Const, '_C.Const', 2)  # type: _coconut_matched_fields  #227 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, _C.Local, '_C.Local', 5)  # type: _coconut_matched_fields  #228 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, _C.Var, '_C.Var', 2)  # type: _coconut_matched_fields  #229 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, _C.Drop, '_C.Drop', 3)  # type: _coconut_matched_fields  #230 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, _C.ExternVar, '_C.ExternVar', 3)  # type: _coconut_matched_fields  #231 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, _C.Label, '_C.Label', 3)  # type: _coconut_matched_fields  #232 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, _C.Op1, '_C.Op1', 2)  # type: _coconut_matched_fields  #233 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, _C.Op2, '_C.Op2', 3)  # type: _coconut_matched_fields  #234 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, _C.UpdateField, '_C.UpdateField', 3)  # type: _coconut_matched_fields  #234 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, _C.Op2, '_C.Op2', 3)  # type: _coconut_matched_fields  #237 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, _C.And, '_C.And', 0)  # type: _coconut_matched_fields  #237 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, _C.Op2, '_C.Op2', 3)  # type: _coconut_matched_fields  #238 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, _C.Or, '_C.Or', 0)  # type: _coconut_matched_fields  #238 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, _C.Op2, '_C.Op2', 3)  # type: _coconut_matched_fields  #239 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, _C.Op3, '_C.Op3', 4)  # type: _coconut_matched_fields  #240 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, _C.UpdateArray, '_C.UpdateArray', 1)  # type: _coconut_matched_fields  #240 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, _C.Op3, '_C.Op3', 4)  # type: _coconut_matched_fields  #245 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, _C.Mux, '_C.Mux', 1)  # type: _coconut_matched_fields  #245 (line in Coconut source)
        if _coconut.isinstance(expr, _C.Const):  #227 (line in Coconut source)
            _coconut_case_tp_10 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Const)(expr))[0]  #227 (line in Coconut source)
            _coconut_case_x_4 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Const)(expr))[1]  #227 (line in Coconut source)
            return pure(_constant(_coconut_case_tp_10, _coconut_case_x_4))  #227 (line in Coconut source)
        if _coconut.isinstance(expr, _C.Local):  #228 (line in Coconut source)
            _coconut_case_tp_11 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Local)(expr))[0]  #228 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Local)(expr))[2]  #228 (line in Coconut source)
            bound = _coconut.data_fields_tuple(_coconut.fields_of(_C.Local)(expr))[3]  #228 (line in Coconut source)
            body = _coconut.data_fields_tuple(_coconut.fields_of(_C.Local)(expr))[4]  #228 (line in Coconut source)
            return _local(_coconut_case_tp_11, _coconut_case_name_0, bound, body)  #228 (line in Coconut source)
        if _coconut.isinstance(expr, _C.Var):  #229 (line in Coconut source)
            _coconut_case_name_1 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Var)(expr))[1]  #229 (line in Coconut source)
            return pure(_A.Ident_(_coconut_case_name_1))  #229 (line in Coconut source)
        if _coconut.isinstance(expr, _C.Drop):  #230 (line in Coconut source)
            amount = _coconut.data_fields_tuple(_coconut.fields_of(_C.Drop)(expr))[1]  #230 (line in Coconut source)
            number = _coconut.data_fields_tuple(_coconut.fields_of(_C.Drop)(expr))[2]  #230 (line in Coconut source)
            return pure(_call(_get_name(number), _A.LitInt(amount)))  #230 (line in Coconut source)
        if _coconut.isinstance(expr, _C.ExternVar):  #231 (line in Coconut source)
            _coconut_case_name_2 = _coconut.data_fields_tuple(_coconut.fields_of(_C.ExternVar)(expr))[1]  #231 (line in Coconut source)
            return pure(_A.Ident_(_copy_name(_coconut_case_name_2)))  #231 (line in Coconut source)
        if _coconut.isinstance(expr, _C.Label):  #232 (line in Coconut source)
            _coconut_case_x_5 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Label)(expr))[2]  #232 (line in Coconut source)
            return _expr(_coconut_case_x_5)  #232 (line in Coconut source)
        if _coconut.isinstance(expr, _C.Op1):  #233 (line in Coconut source)
            _coconut_case_op_0 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op1)(expr))[0]  #233 (line in Coconut source)
            _coconut_case_x_6 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op1)(expr))[1]  #233 (line in Coconut source)
            return _expr(_coconut_case_x_6).__fmap__(_coconut_partial(_op1, _coconut_case_op_0))  #233 (line in Coconut source)
        if _coconut.isinstance(expr, _C.Op2) and _coconut.bool():  #234 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op2)(expr))[0]  #234 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _C.UpdateField)  #234 (line in Coconut source)
            _coconut_case_tp_12 = _coconut.data_fields_tuple(_coconut.fields_of(_C.UpdateField)(_coconut_case_item_0))[0]  #234 (line in Coconut source)
            field = _coconut.data_fields_tuple(_coconut.fields_of(_C.UpdateField)(_coconut_case_item_0))[1]  #234 (line in Coconut source)
            _coconut_case_name_3 = _coconut.data_fields_tuple(_coconut.fields_of(_C.UpdateField)(_coconut_case_item_0))[2]  #234 (line in Coconut source)
            _coconut_case_x_7 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op2)(expr))[1]  #234 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op2)(expr))[2]  #234 (line in Coconut source)
            return (_updated(_coconut_case_tp_12, field, _coconut_case_x_7, [_coconut_case_y_0,], lambda to, _: _A.Dot(to, _coconut_case_name_3)))  #235 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_C.And, _coconut.typing.cast(_C.And, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #237 (line in Coconut source)
        if _coconut.isinstance(expr, _C.Op2) and _coconut.bool():  #237 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op2)(expr))[0]  #237 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_0)  #237 (line in Coconut source)
            _coconut_case_x_8 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op2)(expr))[1]  #237 (line in Coconut source)
            _coconut_case_y_1 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op2)(expr))[2]  #237 (line in Coconut source)
            return _and(_coconut_case_x_8, _coconut_case_y_1)  #237 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_C.Or, _coconut.typing.cast(_C.Or, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #238 (line in Coconut source)
        if _coconut.isinstance(expr, _C.Op2) and _coconut.bool():  #238 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op2)(expr))[0]  #238 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_1)  #238 (line in Coconut source)
            _coconut_case_x_9 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op2)(expr))[1]  #238 (line in Coconut source)
            _coconut_case_y_2 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op2)(expr))[2]  #238 (line in Coconut source)
            return _or(_coconut_case_x_9, _coconut_case_y_2)  #238 (line in Coconut source)
        if _coconut.isinstance(expr, _C.Op2):  #239 (line in Coconut source)
            _coconut_case_op_1 = _coconut_sentinel  #239 (line in Coconut source)
            _coconut_case_x_10 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op2)(expr))[1]  #239 (line in Coconut source)
            _coconut_case_y_3 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op2)(expr))[2]  #239 (line in Coconut source)
            return _op2_of(_coconut_case_op_1, _coconut_case_x_10, _coconut_case_y_3)  #239 (line in Coconut source)
        if _coconut.isinstance(expr, _C.Op3) and _coconut.bool():  #240 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op3)(expr))[0]  #240 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _C.UpdateArray)  #240 (line in Coconut source)
            _coconut_case_tp_13 = _coconut.data_fields_tuple(_coconut.fields_of(_C.UpdateArray)(_coconut_case_item_3))[0]  #240 (line in Coconut source)
            _coconut_case_x_11 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op3)(expr))[1]  #240 (line in Coconut source)
            i = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op3)(expr))[2]  #240 (line in Coconut source)
            _coconut_case_y_4 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op3)(expr))[3]  #240 (line in Coconut source)
            return (_updated(  #241 (line in Coconut source)
                    _coconut_case_tp_13, _C.arrayParts(_coconut_case_tp_13)[1], _coconut_case_x_11, [i, _coconut_case_y_4], lambda to, found: _A.Index(to, found[0])))  #242 (line in Coconut source)
        if _coconut.isinstance(expr, _C.Op3) and _coconut.bool():  #245 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op3)(expr))[0]  #245 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _C.Mux)  #245 (line in Coconut source)
            _coconut_case_tp_14 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Mux)(_coconut_case_item_4))[0]  #245 (line in Coconut source)
            test = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op3)(expr))[1]  #245 (line in Coconut source)
            _coconut_case_x_12 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op3)(expr))[2]  #245 (line in Coconut source)
            _coconut_case_y_5 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op3)(expr))[3]  #245 (line in Coconut source)
            return _mux(_coconut_case_tp_14, test, _coconut_case_x_12, _coconut_case_y_5)  #245 (line in Coconut source)
        return impossible("_expr", "copilot-c99")  #246 (line in Coconut source)


else:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    @_coconut_match_params('1 expr', {"expr": '_C.Expr', "return": '_Coded[_A.Expr]'})  #225 (line in Coconut source)
    def _expr(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #225 (line in Coconut source)

        while True:  #225 (line in Coconut source)
            _coconut_match_check_3 = False  # type: _coconut.bool  #225 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #225 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #225 (line in Coconut source)
            if not TYPE_CHECKING:  #225 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_temp_17 = _coconut_sentinel  #225 (line in Coconut source)
            if not _coconut_match_check_3:  #227 (line in Coconut source)
                if _coconut_match_args_len == 1:  #227 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #227 (line in Coconut source)
                    if _coconut_isinstance(_coconut_match_temp_18, _C.Const):  #227 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, _C.Const, '_C.Const', 2)  # type: _coconut_matched_fields  #227 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #227 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_19[0]  #227 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_19[1]  #227 (line in Coconut source)
                            if not _coconut_match_kwargs:  #227 (line in Coconut source)
                                _coconut_match_check_3 = True  #227 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #227 (line in Coconut source)
                            _coconut_match_check_3 = None  #227 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_18, _C.Const, '_C.Const', 2, ())  #227 (line in Coconut source)
                if _coconut_match_check_3:  #227 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #227 (line in Coconut source)
                    x = _coconut_match_set_name_x  #227 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(_constant(tp, x))  #227 (line in Coconut source)

            if not _coconut_match_check_3:  #228 (line in Coconut source)
                if _coconut_match_args_len == 1:  #228 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #228 (line in Coconut source)
                    if _coconut_isinstance(_coconut_match_temp_20, _C.Local):  #228 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, _C.Local, '_C.Local', 5)  # type: _coconut_matched_fields  #228 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #228 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_21[0]  #228 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_21[2]  #228 (line in Coconut source)
                            _coconut_match_set_name_bound = _coconut_match_temp_21[3]  #228 (line in Coconut source)
                            _coconut_match_set_name_body = _coconut_match_temp_21[4]  #228 (line in Coconut source)
                            if not _coconut_match_kwargs:  #228 (line in Coconut source)
                                _coconut_match_check_3 = True  #228 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #228 (line in Coconut source)
                            _coconut_match_check_3 = None  #228 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_20, _C.Local, '_C.Local', 5, ())  #228 (line in Coconut source)
                if _coconut_match_check_3:  #228 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #228 (line in Coconut source)
                    name = _coconut_match_set_name_name  #228 (line in Coconut source)
                    bound = _coconut_match_set_name_bound  #228 (line in Coconut source)
                    body = _coconut_match_set_name_body  #228 (line in Coconut source)

                    return _coconut_tail_call_of(_local)(tp, name, bound, body)  #228 (line in Coconut source)

            if not _coconut_match_check_3:  #229 (line in Coconut source)
                if _coconut_match_args_len == 1:  #229 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #229 (line in Coconut source)
                    if _coconut_isinstance(_coconut_match_temp_22, _C.Var):  #229 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, _C.Var, '_C.Var', 2)  # type: _coconut_matched_fields  #229 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #229 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_23[1]  #229 (line in Coconut source)
                            if not _coconut_match_kwargs:  #229 (line in Coconut source)
                                _coconut_match_check_3 = True  #229 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #229 (line in Coconut source)
                            _coconut_match_check_3 = None  #229 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_22, _C.Var, '_C.Var', 2, ())  #229 (line in Coconut source)
                if _coconut_match_check_3:  #229 (line in Coconut source)
                    name = _coconut_match_set_name_name  #229 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(_A.Ident_(name))  #229 (line in Coconut source)

            if not _coconut_match_check_3:  #230 (line in Coconut source)
                if _coconut_match_args_len == 1:  #230 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #230 (line in Coconut source)
                    if _coconut_isinstance(_coconut_match_temp_24, _C.Drop):  #230 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, _C.Drop, '_C.Drop', 3)  # type: _coconut_matched_fields  #230 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #230 (line in Coconut source)
                            _coconut_match_set_name_amount = _coconut_match_temp_25[1]  #230 (line in Coconut source)
                            _coconut_match_set_name_number = _coconut_match_temp_25[2]  #230 (line in Coconut source)
                            if not _coconut_match_kwargs:  #230 (line in Coconut source)
                                _coconut_match_check_3 = True  #230 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #230 (line in Coconut source)
                            _coconut_match_check_3 = None  #230 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_24, _C.Drop, '_C.Drop', 3, ())  #230 (line in Coconut source)
                if _coconut_match_check_3:  #230 (line in Coconut source)
                    amount = _coconut_match_set_name_amount  #230 (line in Coconut source)
                    number = _coconut_match_set_name_number  #230 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(_call(_get_name(number), _A.LitInt(amount)))  #230 (line in Coconut source)

            if not _coconut_match_check_3:  #231 (line in Coconut source)
                if _coconut_match_args_len == 1:  #231 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #231 (line in Coconut source)
                    if _coconut_isinstance(_coconut_match_temp_26, _C.ExternVar):  #231 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, _C.ExternVar, '_C.ExternVar', 3)  # type: _coconut_matched_fields  #231 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #231 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_27[1]  #231 (line in Coconut source)
                            if not _coconut_match_kwargs:  #231 (line in Coconut source)
                                _coconut_match_check_3 = True  #231 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #231 (line in Coconut source)
                            _coconut_match_check_3 = None  #231 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_26, _C.ExternVar, '_C.ExternVar', 3, ())  #231 (line in Coconut source)
                if _coconut_match_check_3:  #231 (line in Coconut source)
                    name = _coconut_match_set_name_name  #231 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(_A.Ident_(_copy_name(name)))  #231 (line in Coconut source)

            if not _coconut_match_check_3:  #232 (line in Coconut source)
                if _coconut_match_args_len == 1:  #232 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0]  #232 (line in Coconut source)
                    if _coconut_isinstance(_coconut_match_temp_28, _C.Label):  #232 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, _C.Label, '_C.Label', 3)  # type: _coconut_matched_fields  #232 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #232 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_29[2]  #232 (line in Coconut source)
                            if not _coconut_match_kwargs:  #232 (line in Coconut source)
                                _coconut_match_check_3 = True  #232 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #232 (line in Coconut source)
                            _coconut_match_check_3 = None  #232 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_28, _C.Label, '_C.Label', 3, ())  #232 (line in Coconut source)
                if _coconut_match_check_3:  #232 (line in Coconut source)
                    x = _coconut_match_set_name_x  #232 (line in Coconut source)

                    try:  #232 (line in Coconut source)
                        _coconut_tre_check_0 = _expr is _coconut_recursive_func_1  #232 (line in Coconut source)
                    except _coconut.NameError:  #232 (line in Coconut source)
                        _coconut_tre_check_0 = False  #232 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #232 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (x,), {}  #232 (line in Coconut source)
                        continue  #232 (line in Coconut source)
                    else:  #232 (line in Coconut source)
                        return _coconut_tail_call_of(_expr)(x)  #232 (line in Coconut source)


            if not _coconut_match_check_3:  #233 (line in Coconut source)
                if _coconut_match_args_len == 1:  #233 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #233 (line in Coconut source)
                    if _coconut_isinstance(_coconut_match_temp_30, _C.Op1):  #233 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, _C.Op1, '_C.Op1', 2)  # type: _coconut_matched_fields  #233 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #233 (line in Coconut source)
                            _coconut_match_set_name_op = _coconut_match_temp_31[0]  #233 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_31[1]  #233 (line in Coconut source)
                            if not _coconut_match_kwargs:  #233 (line in Coconut source)
                                _coconut_match_check_3 = True  #233 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #233 (line in Coconut source)
                            _coconut_match_check_3 = None  #233 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_30, _C.Op1, '_C.Op1', 2, ())  #233 (line in Coconut source)
                if _coconut_match_check_3:  #233 (line in Coconut source)
                    op = _coconut_match_set_name_op  #233 (line in Coconut source)
                    x = _coconut_match_set_name_x  #233 (line in Coconut source)

                    return _coconut_tail_call_of(_expr(x).__fmap__)(_coconut_partial(_op1, op))  #233 (line in Coconut source)

            if not _coconut_match_check_3:  #234 (line in Coconut source)
                if not TYPE_CHECKING:  #234 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut_isinstance(_coconut_match_args[0], _C.Op2)) if _coconut_match_args_len == 1 else False  #234 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #234 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #234 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_args[0]  #234 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut_isinstance(_coconut_match_temp_32, _C.Op2)):  #234 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_32, _C.Op2, '_C.Op2', 3)  # type: _coconut_matched_fields  #234 (line in Coconut source)
                            if _coconut_match_temp_16 is not None:  #234 (line in Coconut source)
                                _coconut_match_temp_33 = _coconut_match_temp_16[0]  #234 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_16[1]  #234 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_16[2]  #234 (line in Coconut source)
                                if _coconut_isinstance(_coconut_match_temp_33, _C.UpdateField):  #234 (line in Coconut source)
                                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, _C.UpdateField, '_C.UpdateField', 3)  # type: _coconut_matched_fields  #234 (line in Coconut source)
                                    if _coconut_match_temp_34 is not None:  #234 (line in Coconut source)
                                        _coconut_match_set_name_tp = _coconut_match_temp_34[0]  #234 (line in Coconut source)
                                        _coconut_match_set_name_field = _coconut_match_temp_34[1]  #234 (line in Coconut source)
                                        _coconut_match_set_name_name = _coconut_match_temp_34[2]  #234 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #234 (line in Coconut source)
                                            _coconut_match_check_3 = True  #234 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #234 (line in Coconut source)
                                        _coconut_match_check_3 = None  #234 (line in Coconut source)
                                        _coconut_match_left_out_0 = (_coconut_match_temp_33, _C.UpdateField, '_C.UpdateField', 3, ())  #234 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #234 (line in Coconut source)
                                _coconut_match_check_3 = None  #234 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_32, _C.Op2, '_C.Op2', 3, ())  #234 (line in Coconut source)
                    if _coconut_match_check_3:  #234 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #234 (line in Coconut source)
                        field = _coconut_match_set_name_field  #234 (line in Coconut source)
                        name = _coconut_match_set_name_name  #234 (line in Coconut source)
                        x = _coconut_match_set_name_x  #234 (line in Coconut source)
                        y = _coconut_match_set_name_y  #234 (line in Coconut source)

                        return _coconut_tail_call_of(_updated)(tp, field, x, [y,], lambda to, _: _A.Dot(to, name))  #235 (line in Coconut source)

            if not _coconut_match_check_3:  #237 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #237 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #237 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_args[0]  #237 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut_isinstance(_coconut_match_temp_35, _C.Op2)):  #237 (line in Coconut source)
                            _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, _C.Op2, '_C.Op2', 3) if TYPE_CHECKING or _coconut_match_temp_16 is not _coconut_match_temp_35 else _coconut_match_temp_35  # type: _coconut_matched_fields  #237 (line in Coconut source)
                            if _coconut_match_temp_36 is not None:  #237 (line in Coconut source)
                                _coconut_match_temp_37 = _coconut_match_temp_36[0]  #237 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_36[1]  #237 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_36[2]  #237 (line in Coconut source)
                                if _coconut_isinstance(_coconut_match_temp_37, _C.And):  #237 (line in Coconut source)
                                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, _C.And, '_C.And', 0)  # type: _coconut_matched_fields  #237 (line in Coconut source)
                                    if _coconut_match_temp_38 is not None:  #237 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #237 (line in Coconut source)
                                            _coconut_match_check_3 = True  #237 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #237 (line in Coconut source)
                                        _coconut_match_check_3 = None  #237 (line in Coconut source)
                                        _coconut_match_left_out_0 = (_coconut_match_temp_37, _C.And, '_C.And', 0, ())  #237 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #237 (line in Coconut source)
                                _coconut_match_check_3 = None  #237 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_35, _C.Op2, '_C.Op2', 3, ())  #237 (line in Coconut source)
                    if _coconut_match_check_3:  #237 (line in Coconut source)
                        x = _coconut_match_set_name_x  #237 (line in Coconut source)
                        y = _coconut_match_set_name_y  #237 (line in Coconut source)

                        return _coconut_tail_call_of(_and)(x, y)  #237 (line in Coconut source)

            if not _coconut_match_check_3:  #238 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #238 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #238 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_args[0]  #238 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut_isinstance(_coconut_match_temp_39, _C.Op2)):  #238 (line in Coconut source)
                            _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, _C.Op2, '_C.Op2', 3) if TYPE_CHECKING or _coconut_match_temp_16 is not _coconut_match_temp_39 else _coconut_match_temp_39  # type: _coconut_matched_fields  #238 (line in Coconut source)
                            if _coconut_match_temp_40 is not None:  #238 (line in Coconut source)
                                _coconut_match_temp_41 = _coconut_match_temp_40[0]  #238 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_40[1]  #238 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_40[2]  #238 (line in Coconut source)
                                if _coconut_isinstance(_coconut_match_temp_41, _C.Or):  #238 (line in Coconut source)
                                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, _C.Or, '_C.Or', 0)  # type: _coconut_matched_fields  #238 (line in Coconut source)
                                    if _coconut_match_temp_42 is not None:  #238 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #238 (line in Coconut source)
                                            _coconut_match_check_3 = True  #238 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_42 is None:  #238 (line in Coconut source)
                                        _coconut_match_check_3 = None  #238 (line in Coconut source)
                                        _coconut_match_left_out_0 = (_coconut_match_temp_41, _C.Or, '_C.Or', 0, ())  #238 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_40 is None:  #238 (line in Coconut source)
                                _coconut_match_check_3 = None  #238 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_39, _C.Op2, '_C.Op2', 3, ())  #238 (line in Coconut source)
                    if _coconut_match_check_3:  #238 (line in Coconut source)
                        x = _coconut_match_set_name_x  #238 (line in Coconut source)
                        y = _coconut_match_set_name_y  #238 (line in Coconut source)

                        return _coconut_tail_call_of(_or)(x, y)  #238 (line in Coconut source)

            if not _coconut_match_check_3:  #239 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #239 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #239 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_args[0]  #239 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut_isinstance(_coconut_match_temp_43, _C.Op2)):  #239 (line in Coconut source)
                            _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, _C.Op2, '_C.Op2', 3) if TYPE_CHECKING or _coconut_match_temp_16 is not _coconut_match_temp_43 else _coconut_match_temp_43  # type: _coconut_matched_fields  #239 (line in Coconut source)
                            if _coconut_match_temp_44 is not None:  #239 (line in Coconut source)
                                _coconut_match_set_name_op = _coconut_match_temp_44[0]  #239 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_44[1]  #239 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_44[2]  #239 (line in Coconut source)
                                if not _coconut_match_kwargs:  #239 (line in Coconut source)
                                    _coconut_match_check_3 = True  #239 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_44 is None:  #239 (line in Coconut source)
                                _coconut_match_check_3 = None  #239 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_43, _C.Op2, '_C.Op2', 3, ())  #239 (line in Coconut source)
                    if _coconut_match_check_3:  #239 (line in Coconut source)
                        op = _coconut_match_set_name_op  #239 (line in Coconut source)
                        x = _coconut_match_set_name_x  #239 (line in Coconut source)
                        y = _coconut_match_set_name_y  #239 (line in Coconut source)

                        return _coconut_tail_call_of(_op2_of)(op, x, y)  #239 (line in Coconut source)

            if not _coconut_match_check_3:  #240 (line in Coconut source)
                if not TYPE_CHECKING:  #240 (line in Coconut source)
                    _coconut_case_fact_1 = (_coconut_isinstance(_coconut_match_args[0], _C.Op3)) if _coconut_match_args_len == 1 else False  #240 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1:  #240 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #240 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_args[0]  #240 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut_isinstance(_coconut_match_temp_45, _C.Op3)):  #240 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_45, _C.Op3, '_C.Op3', 4)  # type: _coconut_matched_fields  #240 (line in Coconut source)
                            if _coconut_match_temp_17 is not None:  #240 (line in Coconut source)
                                _coconut_match_temp_46 = _coconut_match_temp_17[0]  #240 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_17[1]  #240 (line in Coconut source)
                                _coconut_match_set_name_i = _coconut_match_temp_17[2]  #240 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_17[3]  #240 (line in Coconut source)
                                if _coconut_isinstance(_coconut_match_temp_46, _C.UpdateArray):  #240 (line in Coconut source)
                                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, _C.UpdateArray, '_C.UpdateArray', 1)  # type: _coconut_matched_fields  #240 (line in Coconut source)
                                    if _coconut_match_temp_47 is not None:  #240 (line in Coconut source)
                                        _coconut_match_set_name_tp = _coconut_match_temp_47[0]  #240 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #240 (line in Coconut source)
                                            _coconut_match_check_3 = True  #240 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_47 is None:  #240 (line in Coconut source)
                                        _coconut_match_check_3 = None  #240 (line in Coconut source)
                                        _coconut_match_left_out_0 = (_coconut_match_temp_46, _C.UpdateArray, '_C.UpdateArray', 1, ())  #240 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #240 (line in Coconut source)
                                _coconut_match_check_3 = None  #240 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_45, _C.Op3, '_C.Op3', 4, ())  #240 (line in Coconut source)
                    if _coconut_match_check_3:  #240 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #240 (line in Coconut source)
                        x = _coconut_match_set_name_x  #240 (line in Coconut source)
                        i = _coconut_match_set_name_i  #240 (line in Coconut source)
                        y = _coconut_match_set_name_y  #240 (line in Coconut source)

                        return _coconut_tail_call_of(_updated)(  #241 (line in Coconut source)
                                tp, _C.arrayParts(tp)[1], x, [i, y], lambda to, found: _A.Index(to, found[0]))  #242 (line in Coconut source)

            if not _coconut_match_check_3:  #245 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1:  #245 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #245 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_args[0]  #245 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut_isinstance(_coconut_match_temp_48, _C.Op3)):  #245 (line in Coconut source)
                            _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_48, _C.Op3, '_C.Op3', 4) if TYPE_CHECKING or _coconut_match_temp_17 is not _coconut_match_temp_48 else _coconut_match_temp_48  # type: _coconut_matched_fields  #245 (line in Coconut source)
                            if _coconut_match_temp_49 is not None:  #245 (line in Coconut source)
                                _coconut_match_temp_50 = _coconut_match_temp_49[0]  #245 (line in Coconut source)
                                _coconut_match_set_name_test = _coconut_match_temp_49[1]  #245 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_49[2]  #245 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_49[3]  #245 (line in Coconut source)
                                if _coconut_isinstance(_coconut_match_temp_50, _C.Mux):  #245 (line in Coconut source)
                                    _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, _C.Mux, '_C.Mux', 1)  # type: _coconut_matched_fields  #245 (line in Coconut source)
                                    if _coconut_match_temp_51 is not None:  #245 (line in Coconut source)
                                        _coconut_match_set_name_tp = _coconut_match_temp_51[0]  #245 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #245 (line in Coconut source)
                                            _coconut_match_check_3 = True  #245 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_51 is None:  #245 (line in Coconut source)
                                        _coconut_match_check_3 = None  #245 (line in Coconut source)
                                        _coconut_match_left_out_0 = (_coconut_match_temp_50, _C.Mux, '_C.Mux', 1, ())  #245 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_49 is None:  #245 (line in Coconut source)
                                _coconut_match_check_3 = None  #245 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_48, _C.Op3, '_C.Op3', 4, ())  #245 (line in Coconut source)
                    if _coconut_match_check_3:  #245 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #245 (line in Coconut source)
                        test = _coconut_match_set_name_test  #245 (line in Coconut source)
                        x = _coconut_match_set_name_x  #245 (line in Coconut source)
                        y = _coconut_match_set_name_y  #245 (line in Coconut source)

                        return _coconut_tail_call_of(_mux)(tp, test, x, y)  #245 (line in Coconut source)

            if not _coconut_match_check_3:  #246 (line in Coconut source)
                if _coconut_match_args_len == 1:  #246 (line in Coconut source)
                    if not _coconut_match_kwargs:  #246 (line in Coconut source)
                        _coconut_match_check_3 = True  #246 (line in Coconut source)
                if _coconut_match_check_3:  #246 (line in Coconut source)

                    return _coconut_tail_call_of(impossible)("_expr", "copilot-c99")  #246 (line in Coconut source)



            if not _coconut_match_check_3:  #225 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _expr', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_0)  #225 (line in Coconut source)
            return None  #225 (line in Coconut source)

    _coconut_recursive_func_1 = _expr  #225 (line in Coconut source)



@do  #249 (line in Coconut source)
@_coconut_lazy_annotated  #250 (line in Coconut source)
async def _op2_of(op: _C.AnyOp2, x: _C.Expr, y: _C.Expr) -> _Coded[_A.Expr]:  #250 (line in Coconut source)
    a = await _expr(x)  #251 (line in Coconut source)
    b = await _expr(y)  #252 (line in Coconut source)
    return pure(_op2(op, a, b))  #253 (line in Coconut source)



@do  #256 (line in Coconut source)
@_coconut_lazy_annotated  #257 (line in Coconut source)
async def _local(tp: T.Any, name: str, bound: _C.Expr, body: _C.Expr) -> _Coded[_A.Expr]:  #257 (line in Coconut source)
    value = await _expr(bound)  #258 (line in Coconut source)
    code = await get  #259 (line in Coconut source)
    if code.stmts or code.nested:  #260 (line in Coconut source)
        # (an initializer would be there before the statements that it needs)
        await _declare(_variable(_A.decay(_type(tp)), name))  #262 (line in Coconut source)
        await _do(_assign(_A.Ident_(name), value))  #263 (line in Coconut source)
    else:  #264 (line in Coconut source)
        await _declare(_variable(_A.decay(_type(tp)), name, Just(_A.InitExpr(value))))  #265 (line in Coconut source)
    return _expr(body)  #266 (line in Coconut source)



@do  #269 (line in Coconut source)
@_coconut_lazy_annotated  #270 (line in Coconut source)
async def _updated(  #270 (line in Coconut source)
    tp: T.Any,  #271 (line in Coconut source)
    part: T.Any,  #272 (line in Coconut source)
    x: _C.Expr,  #273 (line in Coconut source)
    others: _coconut.typing.Sequence[_C.Expr],  #274 (line in Coconut source)
    place: _coconut.typing.Callable[[_A.Expr, _coconut.typing.Sequence[_A.Expr]], _A.Expr]  #275 (line in Coconut source)
    ) -> _Coded[_A.Expr]:  #276 (line in Coconut source)
    """A copy of a struct or an array, with another value at one place."""  #277 (line in Coconut source)
    old = await _expr(x)  #278 (line in Coconut source)
    found = await traverse(_expr, list(others))  #279 (line in Coconut source)
    to = await _new_variable(tp)  #280 (line in Coconut source)
    await _do(_store(tp, to, old), _store(part, place(to, found), found[-1]))  #281 (line in Coconut source)
    return pure(to)  #282 (line in Coconut source)



@do  #285 (line in Coconut source)
@_coconut_lazy_annotated  #286 (line in Coconut source)
async def _branch(expr: _C.Expr) -> _Coded[(_coconut.typing.Tuple[_A.Expr, _coconut.typing.Sequence[_A.Stmt]])]:  #286 (line in Coconut source)
    """An expression that may not be needed, and the statements that it needs."""  #287 (line in Coconut source)
    before = await get  #288 (line in Coconut source)
    await put(before._replace(stmts=[], nested=True))  #289 (line in Coconut source)
    value = await _expr(expr)  #290 (line in Coconut source)
    after = await get  #291 (line in Coconut source)
    await put(after._replace(stmts=before.stmts, nested=before.nested))  #292 (line in Coconut source)
    return pure((value, after.stmts))  #293 (line in Coconut source)



@do  #296 (line in Coconut source)
@_coconut_lazy_annotated  #297 (line in Coconut source)
async def _mux(tp: T.Any, test: _C.Expr, x: _C.Expr, y: _C.Expr) -> _Coded[_A.Expr]:  #297 (line in Coconut source)
    cond = await _expr(test)  #298 (line in Coconut source)
    a, before_a = await _branch(x)  #299 (line in Coconut source)
    b, before_b = await _branch(y)  #300 (line in Coconut source)
    if not before_a and not before_b:  #301 (line in Coconut source)
        return pure(_A.Cond(cond, a, b))  #302 (line in Coconut source)
    to = await _new_variable(tp)  #303 (line in Coconut source)
    await _do(_A.IfElse(  #304 (line in Coconut source)
        cond,  #305 (line in Coconut source)
        [*before_a, _store(tp, to, a)],  #306 (line in Coconut source)
        [*before_b, _store(tp, to, b)]))  #307 (line in Coconut source)
    return pure(to)  #309 (line in Coconut source)



@do  #312 (line in Coconut source)
@_coconut_lazy_annotated  #313 (line in Coconut source)
async def _and(x: _C.Expr, y: _C.Expr) -> _Coded[_A.Expr]:  #313 (line in Coconut source)
    a = await _expr(x)  #314 (line in Coconut source)
    b, before = await _branch(y)  #315 (line in Coconut source)
    if not before:  #316 (line in Coconut source)
        return pure(_A.BinaryOp("&&", a, b))  #317 (line in Coconut source)
    to = await _new_variable(bool)  #318 (line in Coconut source)
    await _do(_assign(to, a), _A.If(to, [*before, _assign(to, b)]))  #319 (line in Coconut source)
    return pure(to)  #320 (line in Coconut source)



@do  #323 (line in Coconut source)
@_coconut_lazy_annotated  #324 (line in Coconut source)
async def _or(x: _C.Expr, y: _C.Expr) -> _Coded[_A.Expr]:  #324 (line in Coconut source)
    a = await _expr(x)  #325 (line in Coconut source)
    b, before = await _branch(y)  #326 (line in Coconut source)
    if not before:  #327 (line in Coconut source)
        return pure(_A.BinaryOp("||", a, b))  #328 (line in Coconut source)
    to = await _new_variable(bool)  #329 (line in Coconut source)
    await _do(_assign(to, a), _A.If(_A.UnaryOp("!", to), [*before, _assign(to, b)]))  #330 (line in Coconut source)
    return pure(to)  #331 (line in Coconut source)



_MATH = {  #334 (line in Coconut source)
    _C.Exp: "exp",  #335 (line in Coconut source)
    _C.Sqrt: "sqrt",  #336 (line in Coconut source)
    _C.Log: "log",  #337 (line in Coconut source)
    _C.Sin: "sin",  #338 (line in Coconut source)
    _C.Tan: "tan",  #339 (line in Coconut source)
    _C.Cos: "cos",  #340 (line in Coconut source)
    _C.Asin: "asin", _C.Atan: "atan", _C.Acos: "acos", _C.Sinh: "sinh", _C.Tanh: "tanh",  #341 (line in Coconut source)
    _C.Cosh: "cosh", _C.Asinh: "asinh", _C.Atanh: "atanh", _C.Acosh: "acosh",  #342 (line in Coconut source)
    _C.Ceiling: "ceil", _C.Floor: "floor", _C.Pow: "pow", _C.Atan2: "atan2"}  #343 (line in Coconut source)


@_coconut_tco  #347 (line in Coconut source)
def _math(tp: T.Any, name: str, *args: _A.Expr) -> _A.Expr:  #347 (line in Coconut source)
    return _coconut_tail_call_of(_call)(name + "f" if tp is Float else name, *args)  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_math)  #347 (line in Coconut source)


@_coconut_tco  #351 (line in Coconut source)
def _narrowed(tp: T.Any, x: _A.Expr) -> _A.Expr:  #351 (line in Coconut source)
    """The result of arithmetic, which C does on ints if numbers are smaller than that."""  #352 (line in Coconut source)
    if tp in (Int8, Int16, Word8, Word16):  #353 (line in Coconut source)
        return _coconut_tail_call_of(_A.Cast)(_type(tp), x)  #353 (line in Coconut source)
    return x  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_narrowed)  #351 (line in Coconut source)


if TYPE_CHECKING:  #356 (line in Coconut source)
    @_coconut_tco  #356 (line in Coconut source)
    def _op1(op: _C.AnyOp1, x: _A.Expr) -> _A.Expr:  #356 (line in Coconut source)

        _coconut_case_fields_18 = _coconut_match_fields(None, _C.Not, '_C.Not', 0)  # type: _coconut_matched_fields  #358 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, _C.Abs, '_C.Abs', 1)  # type: _coconut_matched_fields  #359 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, _C.Abs, '_C.Abs', 1)  # type: _coconut_matched_fields  #360 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, _C.Abs, '_C.Abs', 1)  # type: _coconut_matched_fields  #364 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, _C.Sign, '_C.Sign', 1)  # type: _coconut_matched_fields  #365 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, _C.Recip, '_C.Recip', 1)  # type: _coconut_matched_fields  #372 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, _C.BwNot, '_C.BwNot', 1)  # type: _coconut_matched_fields  #373 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, _C.Cast, '_C.Cast', 2)  # type: _coconut_matched_fields  #374 (line in Coconut source)
        _coconut_case_fields_26 = _coconut_match_fields(None, _C.GetField, '_C.GetField', 3)  # type: _coconut_matched_fields  #375 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_C.Not, _coconut.typing.cast(_C.Not, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #358 (line in Coconut source)
        if _coconut.is_instance(op, _coconut_case_instance_2):  #358 (line in Coconut source)
            return _A.UnaryOp("!", x)  #358 (line in Coconut source)
        if _coconut.isinstance(op, _C.Abs):  #359 (line in Coconut source)
            _coconut_case_tp_15 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Abs)(op))[0]  #359 (line in Coconut source)
            if isFloating(_coconut_case_tp_15):  #359 (line in Coconut source)
                return _math(_coconut_case_tp_15, "fabs", x)  #359 (line in Coconut source)
        if _coconut.isinstance(op, _C.Abs):  #360 (line in Coconut source)
            _coconut_case_tp_16 = _coconut_sentinel  #360 (line in Coconut source)
            if _is_signed(_coconut_case_tp_16):  #360 (line in Coconut source)
                _coconut_where_sign_0 = _A.BinaryOp(">>", x, _A.LitInt(_coconut_case_tp_16._bits - 1))  #363 (line in Coconut source)
                return _narrowed(  #360 (line in Coconut source)
                    _coconut_case_tp_16, _A.BinaryOp("^", x + _coconut_where_sign_0, _coconut_where_sign_0))  #361 (line in Coconut source)

        if _coconut.isinstance(op, _C.Abs):  #364 (line in Coconut source)
            return x  #364 (line in Coconut source)
        if _coconut.isinstance(op, _C.Sign):  #365 (line in Coconut source)
            _coconut_case_tp_17 = _coconut_sentinel  #365 (line in Coconut source)
            return _A.Cond(  #365 (line in Coconut source)
                _A.BinaryOp(">", x, _plain(_coconut_case_tp_17, 0)),  #366 (line in Coconut source)
                _plain(_coconut_case_tp_17, 1),  #367 (line in Coconut source)
                _A.Cond(_A.BinaryOp("<", x, _plain(_coconut_case_tp_17, 0)), _plain(_coconut_case_tp_17, -1), x)  #368 (line in Coconut source)
                if isFloating(_coconut_case_tp_17) or _is_signed(_coconut_case_tp_17)  #369 (line in Coconut source)
                else x)  #370 (line in Coconut source)
        if _coconut.isinstance(op, _C.Recip):  #372 (line in Coconut source)
            _coconut_case_tp_18 = _coconut_sentinel  #372 (line in Coconut source)
            return _A.BinaryOp("/", _plain(_coconut_case_tp_18, 1), x)  #372 (line in Coconut source)
        if _coconut.isinstance(op, _C.BwNot):  #373 (line in Coconut source)
            _coconut_case_tp_19 = _coconut_sentinel  #373 (line in Coconut source)
            return _narrowed(_coconut_case_tp_19, _A.UnaryOp("~", x))  #373 (line in Coconut source)
        if _coconut.isinstance(op, _C.Cast):  #374 (line in Coconut source)
            _coconut_case_tp_20 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Cast)(op))[1]  #374 (line in Coconut source)
            return _A.Cast(_type(_coconut_case_tp_20), x)  #374 (line in Coconut source)
        if _coconut.isinstance(op, _C.GetField):  #375 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(_C.GetField)(op))[2]  #375 (line in Coconut source)
            return _A.Dot(x, name)  #375 (line in Coconut source)
        return _math(T.cast(T.Any, op).opType, _MATH[type(op)], x)  #376 (line in Coconut source)


else:  #356 (line in Coconut source)
    @_coconut_tco  #356 (line in Coconut source)
    @_coconut_match_params('0 op, x', {"op": '_C.AnyOp1', "x": '_A.Expr', "return": '_A.Expr'})  #356 (line in Coconut source)
    def _op1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #356 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #356 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #356 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #356 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #356 (line in Coconut source)
        if not TYPE_CHECKING:  #356 (line in Coconut source)
            _coconut_match_temp_52 = _coconut_sentinel  #356 (line in Coconut source)
        if not _coconut_match_check_4:  #358 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #358 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #358 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0]  #358 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #358 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_53, _C.Not):  #358 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_53, _C.Not, '_C.Not', 0)  # type: _coconut_matched_fields  #358 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_54  #358 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #358 (line in Coconut source)
                        if not _coconut_match_kwargs:  #358 (line in Coconut source)
                            _coconut_match_check_4 = True  #358 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_55 is None:  #358 (line in Coconut source)
                        _coconut_match_check_4 = None  #358 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_53, _C.Not, '_C.Not', 0, ())  #358 (line in Coconut source)
            if _coconut_match_check_4:  #358 (line in Coconut source)
                x = _coconut_match_set_name_x  #358 (line in Coconut source)

                return _coconut_tail_call_of(_A.UnaryOp)("!", x)  #358 (line in Coconut source)

        if not _coconut_match_check_4:  #359 (line in Coconut source)
            if not TYPE_CHECKING:  #359 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut_isinstance(_coconut_match_args[0], _C.Abs)) if 1 <= _coconut_match_args_len <= 2 else False  #359 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #359 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #359 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #359 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[0]  #359 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #359 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut_isinstance(_coconut_match_temp_56, _C.Abs)):  #359 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_56, _C.Abs, '_C.Abs', 1)  # type: _coconut_matched_fields  #359 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_57  #359 (line in Coconut source)
                        if _coconut_match_temp_52 is not None:  #359 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_52[0]  #359 (line in Coconut source)
                            if not _coconut_match_kwargs:  #359 (line in Coconut source)
                                _coconut_match_check_4 = True  #359 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_52 is None:  #359 (line in Coconut source)
                            _coconut_match_check_4 = None  #359 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_56, _C.Abs, '_C.Abs', 1, ())  #359 (line in Coconut source)
                if _coconut_match_check_4:  #359 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #359 (line in Coconut source)
                    x = _coconut_match_set_name_x  #359 (line in Coconut source)
                    if isFloating(tp):  #359 (line in Coconut source)

                        return _coconut_tail_call_of(_math)(tp, "fabs", x)  #359 (line in Coconut source)
                    else:  #359 (line in Coconut source)
                        _coconut_match_check_4 = False  #359 (line in Coconut source)
                        if not TYPE_CHECKING:  #359 (line in Coconut source)
                            _coconut_case_fact_2 = (_coconut_isinstance(_coconut_match_args[0], _C.Abs)) if 1 <= _coconut_match_args_len <= 2 else False  #359 (line in Coconut source)

        if not _coconut_match_check_4:  #360 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #360 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #360 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #360 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[0]  #360 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #360 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut_isinstance(_coconut_match_temp_58, _C.Abs)):  #360 (line in Coconut source)
                        _coconut_match_temp_60 = _coconut_match_fields(_coconut_match_temp_58, _C.Abs, '_C.Abs', 1) if TYPE_CHECKING or _coconut_match_temp_52 is not _coconut_match_temp_58 else _coconut_match_temp_58  # type: _coconut_matched_fields  #360 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_59  #360 (line in Coconut source)
                        if _coconut_match_temp_60 is not None:  #360 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_60[0]  #360 (line in Coconut source)
                            if not _coconut_match_kwargs:  #360 (line in Coconut source)
                                _coconut_match_check_4 = True  #360 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_60 is None:  #360 (line in Coconut source)
                            _coconut_match_check_4 = None  #360 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_58, _C.Abs, '_C.Abs', 1, ())  #360 (line in Coconut source)
                if _coconut_match_check_4:  #360 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #360 (line in Coconut source)
                    x = _coconut_match_set_name_x  #360 (line in Coconut source)
                    if _is_signed(tp):  #360 (line in Coconut source)

                        _coconut_where_sign_0 = _A.BinaryOp(">>", x, _A.LitInt(tp._bits - 1))  #363 (line in Coconut source)
                        return _coconut_tail_call_of(_narrowed)(  #360 (line in Coconut source)
                            tp, _A.BinaryOp("^", x + _coconut_where_sign_0, _coconut_where_sign_0))  #361 (line in Coconut source)

                    else:  #360 (line in Coconut source)
                        _coconut_match_check_4 = False  #360 (line in Coconut source)
                        if not TYPE_CHECKING:  #360 (line in Coconut source)
                            _coconut_case_fact_2 = (_coconut_isinstance(_coconut_match_args[0], _C.Abs)) if 1 <= _coconut_match_args_len <= 2 else False  #360 (line in Coconut source)

        if not _coconut_match_check_4:  #364 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #364 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #364 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #364 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[0]  #364 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #364 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut_isinstance(_coconut_match_temp_61, _C.Abs)):  #364 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_fields(_coconut_match_temp_61, _C.Abs, '_C.Abs', 1) if TYPE_CHECKING or _coconut_match_temp_52 is not _coconut_match_temp_61 else _coconut_match_temp_61  # type: _coconut_matched_fields  #364 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_62  #364 (line in Coconut source)
                        if _coconut_match_temp_63 is not None:  #364 (line in Coconut source)
                            if not _coconut_match_kwargs:  #364 (line in Coconut source)
                                _coconut_match_check_4 = True  #364 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_63 is None:  #364 (line in Coconut source)
                            _coconut_match_check_4 = None  #364 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_61, _C.Abs, '_C.Abs', 1, ())  #364 (line in Coconut source)
                if _coconut_match_check_4:  #364 (line in Coconut source)
                    x = _coconut_match_set_name_x  #364 (line in Coconut source)

                    return x  #364 (line in Coconut source)

        if not _coconut_match_check_4:  #365 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #365 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #365 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0]  #365 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #365 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_64, _C.Sign):  #365 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_fields(_coconut_match_temp_64, _C.Sign, '_C.Sign', 1)  # type: _coconut_matched_fields  #365 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_65  #365 (line in Coconut source)
                    if _coconut_match_temp_66 is not None:  #365 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_66[0]  #365 (line in Coconut source)
                        if not _coconut_match_kwargs:  #365 (line in Coconut source)
                            _coconut_match_check_4 = True  #365 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_66 is None:  #365 (line in Coconut source)
                        _coconut_match_check_4 = None  #365 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_64, _C.Sign, '_C.Sign', 1, ())  #365 (line in Coconut source)
            if _coconut_match_check_4:  #365 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #365 (line in Coconut source)
                x = _coconut_match_set_name_x  #365 (line in Coconut source)

                return _coconut_tail_call_of(_A.Cond)(  #365 (line in Coconut source)
                    _A.BinaryOp(">", x, _plain(tp, 0)),  #366 (line in Coconut source)
                    _plain(tp, 1),  #367 (line in Coconut source)
                    _A.Cond(_A.BinaryOp("<", x, _plain(tp, 0)), _plain(tp, -1), x)  #368 (line in Coconut source)
                    if isFloating(tp) or _is_signed(tp)  #369 (line in Coconut source)
                    else x)  #370 (line in Coconut source)

        if not _coconut_match_check_4:  #372 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #372 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #372 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0]  #372 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #372 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_67, _C.Recip):  #372 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_fields(_coconut_match_temp_67, _C.Recip, '_C.Recip', 1)  # type: _coconut_matched_fields  #372 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_68  #372 (line in Coconut source)
                    if _coconut_match_temp_69 is not None:  #372 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_69[0]  #372 (line in Coconut source)
                        if not _coconut_match_kwargs:  #372 (line in Coconut source)
                            _coconut_match_check_4 = True  #372 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_69 is None:  #372 (line in Coconut source)
                        _coconut_match_check_4 = None  #372 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_67, _C.Recip, '_C.Recip', 1, ())  #372 (line in Coconut source)
            if _coconut_match_check_4:  #372 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #372 (line in Coconut source)
                x = _coconut_match_set_name_x  #372 (line in Coconut source)

                return _coconut_tail_call_of(_A.BinaryOp)("/", _plain(tp, 1), x)  #372 (line in Coconut source)

        if not _coconut_match_check_4:  #373 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #373 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #373 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0]  #373 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #373 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_70, _C.BwNot):  #373 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_fields(_coconut_match_temp_70, _C.BwNot, '_C.BwNot', 1)  # type: _coconut_matched_fields  #373 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_71  #373 (line in Coconut source)
                    if _coconut_match_temp_72 is not None:  #373 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_72[0]  #373 (line in Coconut source)
                        if not _coconut_match_kwargs:  #373 (line in Coconut source)
                            _coconut_match_check_4 = True  #373 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_72 is None:  #373 (line in Coconut source)
                        _coconut_match_check_4 = None  #373 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_70, _C.BwNot, '_C.BwNot', 1, ())  #373 (line in Coconut source)
            if _coconut_match_check_4:  #373 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #373 (line in Coconut source)
                x = _coconut_match_set_name_x  #373 (line in Coconut source)

                return _coconut_tail_call_of(_narrowed)(tp, _A.UnaryOp("~", x))  #373 (line in Coconut source)

        if not _coconut_match_check_4:  #374 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #374 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #374 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0]  #374 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #374 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_73, _C.Cast):  #374 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_fields(_coconut_match_temp_73, _C.Cast, '_C.Cast', 2)  # type: _coconut_matched_fields  #374 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_74  #374 (line in Coconut source)
                    if _coconut_match_temp_75 is not None:  #374 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_75[1]  #374 (line in Coconut source)
                        if not _coconut_match_kwargs:  #374 (line in Coconut source)
                            _coconut_match_check_4 = True  #374 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_75 is None:  #374 (line in Coconut source)
                        _coconut_match_check_4 = None  #374 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_73, _C.Cast, '_C.Cast', 2, ())  #374 (line in Coconut source)
            if _coconut_match_check_4:  #374 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #374 (line in Coconut source)
                x = _coconut_match_set_name_x  #374 (line in Coconut source)

                return _coconut_tail_call_of(_A.Cast)(_type(tp), x)  #374 (line in Coconut source)

        if not _coconut_match_check_4:  #375 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #375 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #375 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0]  #375 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #375 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_76, _C.GetField):  #375 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_fields(_coconut_match_temp_76, _C.GetField, '_C.GetField', 3)  # type: _coconut_matched_fields  #375 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_77  #375 (line in Coconut source)
                    if _coconut_match_temp_78 is not None:  #375 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_78[2]  #375 (line in Coconut source)
                        if not _coconut_match_kwargs:  #375 (line in Coconut source)
                            _coconut_match_check_4 = True  #375 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_78 is None:  #375 (line in Coconut source)
                        _coconut_match_check_4 = None  #375 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_76, _C.GetField, '_C.GetField', 3, ())  #375 (line in Coconut source)
            if _coconut_match_check_4:  #375 (line in Coconut source)
                name = _coconut_match_set_name_name  #375 (line in Coconut source)
                x = _coconut_match_set_name_x  #375 (line in Coconut source)

                return _coconut_tail_call_of(_A.Dot)(x, name)  #375 (line in Coconut source)

        if not _coconut_match_check_4:  #376 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #376 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #376 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #376 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #376 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_79  #376 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_80  #376 (line in Coconut source)
                if not _coconut_match_kwargs:  #376 (line in Coconut source)
                    _coconut_match_check_4 = True  #376 (line in Coconut source)
            if _coconut_match_check_4:  #376 (line in Coconut source)
                op = _coconut_match_set_name_op  #376 (line in Coconut source)
                x = _coconut_match_set_name_x  #376 (line in Coconut source)

                return _coconut_tail_call_of(_math)(T.cast(T.Any, op).opType, _MATH[type(op)], x)  #376 (line in Coconut source)



        if not _coconut_match_check_4:  #356 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _op1', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_1)  #356 (line in Coconut source)




_SYMBOLS = {  #379 (line in Coconut source)
    _C.Add: "+",  #380 (line in Coconut source)
    _C.Sub: "-",  #381 (line in Coconut source)
    _C.Mul: "*",  #382 (line in Coconut source)
    _C.Div: "/",  #383 (line in Coconut source)
    _C.Mod: "%",  #384 (line in Coconut source)
    _C.Fdiv: "/",  #385 (line in Coconut source)
    _C.Eq: "==",  #386 (line in Coconut source)
    _C.Ne: "!=", _C.Le: "<=", _C.Ge: ">=", _C.Lt: "<", _C.Gt: ">", _C.BwAnd: "&",  #387 (line in Coconut source)
    _C.BwOr: "|", _C.BwXor: "^", _C.BwShiftL: "<<", _C.BwShiftR: ">>"}  #388 (line in Coconut source)


if TYPE_CHECKING:  #392 (line in Coconut source)
    @_coconut_tco  #392 (line in Coconut source)
    def _op2(op: _C.AnyOp2, x: _A.Expr, y: _A.Expr) -> _A.Expr:  #392 (line in Coconut source)

        _coconut_case_fields_27 = _coconut_match_fields(None, _C.Pow, '_C.Pow', 1)  # type: _coconut_matched_fields  #394 (line in Coconut source)
        _coconut_case_fields_28 = _coconut_match_fields(None, _C.Atan2, '_C.Atan2', 1)  # type: _coconut_matched_fields  #395 (line in Coconut source)
        _coconut_case_fields_29 = _coconut_match_fields(None, _C.Logb, '_C.Logb', 1)  # type: _coconut_matched_fields  #396 (line in Coconut source)
        _coconut_case_fields_30 = _coconut_match_fields(None, _C.Index, '_C.Index', 1)  # type: _coconut_matched_fields  #397 (line in Coconut source)
        _coconut_case_fields_31 = _coconut_match_fields(None, _C.Div, '_C.Div', 1)  # type: _coconut_matched_fields  #398 (line in Coconut source)
        _coconut_case_fields_32 = _coconut_match_fields(None, _C.Mod, '_C.Mod', 1)  # type: _coconut_matched_fields  #401 (line in Coconut source)
        _coconut_case_fields_33 = _coconut_match_fields(None, _C.BwShiftL, '_C.BwShiftL', 2)  # type: _coconut_matched_fields  #402 (line in Coconut source)
        _coconut_case_fields_34 = _coconut_match_fields(None, _C.BwShiftR, '_C.BwShiftR', 2)  # type: _coconut_matched_fields  #403 (line in Coconut source)
        _coconut_case_fields_35 = _coconut_match_fields(None, _C.Add, '_C.Add', 1)  # type: _coconut_matched_fields  #406 (line in Coconut source)
        _coconut_case_fields_36 = _coconut_match_fields(None, _C.Sub, '_C.Sub', 1)  # type: _coconut_matched_fields  #406 (line in Coconut source)
        _coconut_case_fields_37 = _coconut_match_fields(None, _C.Mul, '_C.Mul', 1)  # type: _coconut_matched_fields  #406 (line in Coconut source)
        if _coconut.isinstance(op, _C.Pow):  #394 (line in Coconut source)
            _coconut_case_tp_21 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Pow)(op))[0]  #394 (line in Coconut source)
            return _math(_coconut_case_tp_21, "pow", x, y)  #394 (line in Coconut source)
        if _coconut.isinstance(op, _C.Atan2):  #395 (line in Coconut source)
            _coconut_case_tp_22 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Atan2)(op))[0]  #395 (line in Coconut source)
            return _math(_coconut_case_tp_22, "atan2", x, y)  #395 (line in Coconut source)
        if _coconut.isinstance(op, _C.Logb):  #396 (line in Coconut source)
            _coconut_case_tp_23 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Logb)(op))[0]  #396 (line in Coconut source)
            return _A.BinaryOp("/", _math(_coconut_case_tp_23, "log", y), _math(_coconut_case_tp_23, "log", x))  #396 (line in Coconut source)
        if _coconut.isinstance(op, _C.Index):  #397 (line in Coconut source)
            return _A.Index(x, y)  #397 (line in Coconut source)
        if _coconut.isinstance(op, _C.Div):  #398 (line in Coconut source)
            _coconut_case_tp_24 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Div)(op))[0]  #398 (line in Coconut source)
            if _is_signed(_coconut_case_tp_24) and not _is_safe(y):  #398 (line in Coconut source)
                return _call(  #398 (line in Coconut source)
                    _helper("div", _coconut_case_tp_24), x, y)  #399 (line in Coconut source)
        if _coconut.isinstance(op, _C.Mod):  #401 (line in Coconut source)
            _coconut_case_tp_25 = _coconut_case_y_6 = _coconut_sentinel  #401 (line in Coconut source)
            if _is_signed(_coconut_case_tp_25):  #401 (line in Coconut source)
                return _call(_helper("mod", _coconut_case_tp_25), x, _coconut_case_y_6)  #401 (line in Coconut source)
        if _coconut.isinstance(op, _C.BwShiftL):  #402 (line in Coconut source)
            _coconut_case_tp_26 = _coconut_case_y_7 = _coconut_sentinel  #402 (line in Coconut source)
            return _shifted(_coconut_case_tp_26, x, _coconut_case_y_7, "<<", _A.LitInt(0))  #402 (line in Coconut source)
        if _coconut.isinstance(op, _C.BwShiftR):  #403 (line in Coconut source)
            _coconut_case_tp_27 = _coconut_case_y_8 = _coconut_sentinel  #403 (line in Coconut source)
            return _shifted(_coconut_case_tp_27, x, _coconut_case_y_8, ">>", (  #403 (line in Coconut source)
                _A.BinaryOp(">>", x, _A.LitInt(_coconut_case_tp_27._bits - 1)) if _is_signed(_coconut_case_tp_27) else _A.LitInt(0)))  #404 (line in Coconut source)
        if (_coconut.isinstance(op, _C.Add) or _coconut.isinstance(op, _C.Sub) or _coconut.isinstance(op, _C.Mul)):  #406 (line in Coconut source)
            known = _coconut_case_tp_28 = _coconut_case_y_9 = _coconut_sentinel  #406 (line in Coconut source)
            return (_narrowed(_coconut_case_tp_28, _A.BinaryOp(_SYMBOLS[type(known)], x, _coconut_case_y_9)))  #407 (line in Coconut source)
        _coconut_case_y_10 = _coconut_sentinel  #409 (line in Coconut source)
        return _A.BinaryOp(_SYMBOLS[type(op)], x, _coconut_case_y_10)  #409 (line in Coconut source)


else:  #392 (line in Coconut source)
    @_coconut_tco  #392 (line in Coconut source)
    @_coconut_match_params('0 op, x, y', {"op": '_C.AnyOp2', "x": '_A.Expr', "y": '_A.Expr', "return": '_A.Expr'})  #392 (line in Coconut source)
    def _op2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #392 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #392 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #392 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #392 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #392 (line in Coconut source)
        if not _coconut_match_check_5:  #394 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #394 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #394 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[0]  #394 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #394 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #394 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_81, _C.Pow):  #394 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_fields(_coconut_match_temp_81, _C.Pow, '_C.Pow', 1)  # type: _coconut_matched_fields  #394 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_82  #394 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_83  #394 (line in Coconut source)
                    if _coconut_match_temp_84 is not None:  #394 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_84[0]  #394 (line in Coconut source)
                        if not _coconut_match_kwargs:  #394 (line in Coconut source)
                            _coconut_match_check_5 = True  #394 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_84 is None:  #394 (line in Coconut source)
                        _coconut_match_check_5 = None  #394 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_81, _C.Pow, '_C.Pow', 1, ())  #394 (line in Coconut source)
            if _coconut_match_check_5:  #394 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #394 (line in Coconut source)
                x = _coconut_match_set_name_x  #394 (line in Coconut source)
                y = _coconut_match_set_name_y  #394 (line in Coconut source)

                return _coconut_tail_call_of(_math)(tp, "pow", x, y)  #394 (line in Coconut source)

        if not _coconut_match_check_5:  #395 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #395 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #395 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[0]  #395 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #395 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #395 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_85, _C.Atan2):  #395 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut_match_fields(_coconut_match_temp_85, _C.Atan2, '_C.Atan2', 1)  # type: _coconut_matched_fields  #395 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_86  #395 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_87  #395 (line in Coconut source)
                    if _coconut_match_temp_88 is not None:  #395 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_88[0]  #395 (line in Coconut source)
                        if not _coconut_match_kwargs:  #395 (line in Coconut source)
                            _coconut_match_check_5 = True  #395 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_88 is None:  #395 (line in Coconut source)
                        _coconut_match_check_5 = None  #395 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_85, _C.Atan2, '_C.Atan2', 1, ())  #395 (line in Coconut source)
            if _coconut_match_check_5:  #395 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #395 (line in Coconut source)
                x = _coconut_match_set_name_x  #395 (line in Coconut source)
                y = _coconut_match_set_name_y  #395 (line in Coconut source)

                return _coconut_tail_call_of(_math)(tp, "atan2", x, y)  #395 (line in Coconut source)

        if not _coconut_match_check_5:  #396 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #396 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #396 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[0]  #396 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #396 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #396 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_89, _C.Logb):  #396 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_fields(_coconut_match_temp_89, _C.Logb, '_C.Logb', 1)  # type: _coconut_matched_fields  #396 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_90  #396 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_91  #396 (line in Coconut source)
                    if _coconut_match_temp_92 is not None:  #396 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_92[0]  #396 (line in Coconut source)
                        if not _coconut_match_kwargs:  #396 (line in Coconut source)
                            _coconut_match_check_5 = True  #396 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_92 is None:  #396 (line in Coconut source)
                        _coconut_match_check_5 = None  #396 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_89, _C.Logb, '_C.Logb', 1, ())  #396 (line in Coconut source)
            if _coconut_match_check_5:  #396 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #396 (line in Coconut source)
                x = _coconut_match_set_name_x  #396 (line in Coconut source)
                y = _coconut_match_set_name_y  #396 (line in Coconut source)

                return _coconut_tail_call_of(_A.BinaryOp)("/", _math(tp, "log", y), _math(tp, "log", x))  #396 (line in Coconut source)

        if not _coconut_match_check_5:  #397 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #397 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #397 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[0]  #397 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #397 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #397 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_93, _C.Index):  #397 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_match_fields(_coconut_match_temp_93, _C.Index, '_C.Index', 1)  # type: _coconut_matched_fields  #397 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_94  #397 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_95  #397 (line in Coconut source)
                    if _coconut_match_temp_96 is not None:  #397 (line in Coconut source)
                        if not _coconut_match_kwargs:  #397 (line in Coconut source)
                            _coconut_match_check_5 = True  #397 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_96 is None:  #397 (line in Coconut source)
                        _coconut_match_check_5 = None  #397 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_93, _C.Index, '_C.Index', 1, ())  #397 (line in Coconut source)
            if _coconut_match_check_5:  #397 (line in Coconut source)
                x = _coconut_match_set_name_x  #397 (line in Coconut source)
                y = _coconut_match_set_name_y  #397 (line in Coconut source)

                return _coconut_tail_call_of(_A.Index)(x, y)  #397 (line in Coconut source)

        if not _coconut_match_check_5:  #398 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #398 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #398 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[0]  #398 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #398 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #398 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_97, _C.Div):  #398 (line in Coconut source)
                    _coconut_match_temp_100 = _coconut_match_fields(_coconut_match_temp_97, _C.Div, '_C.Div', 1)  # type: _coconut_matched_fields  #398 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_98  #398 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_99  #398 (line in Coconut source)
                    if _coconut_match_temp_100 is not None:  #398 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_100[0]  #398 (line in Coconut source)
                        if not _coconut_match_kwargs:  #398 (line in Coconut source)
                            _coconut_match_check_5 = True  #398 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_100 is None:  #398 (line in Coconut source)
                        _coconut_match_check_5 = None  #398 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_97, _C.Div, '_C.Div', 1, ())  #398 (line in Coconut source)
            if _coconut_match_check_5:  #398 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #398 (line in Coconut source)
                x = _coconut_match_set_name_x  #398 (line in Coconut source)
                y = _coconut_match_set_name_y  #398 (line in Coconut source)
                if _is_signed(tp) and not _is_safe(y):  #398 (line in Coconut source)

                    return _coconut_tail_call_of(_call)(  #398 (line in Coconut source)
                        _helper("div", tp), x, y)  #399 (line in Coconut source)
                else:  #398 (line in Coconut source)
                    _coconut_match_check_5 = False  #398 (line in Coconut source)

        if not _coconut_match_check_5:  #401 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #401 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #401 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[0]  #401 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #401 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #401 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_101, _C.Mod):  #401 (line in Coconut source)
                    _coconut_match_temp_104 = _coconut_match_fields(_coconut_match_temp_101, _C.Mod, '_C.Mod', 1)  # type: _coconut_matched_fields  #401 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_102  #401 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_103  #401 (line in Coconut source)
                    if _coconut_match_temp_104 is not None:  #401 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_104[0]  #401 (line in Coconut source)
                        if not _coconut_match_kwargs:  #401 (line in Coconut source)
                            _coconut_match_check_5 = True  #401 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_104 is None:  #401 (line in Coconut source)
                        _coconut_match_check_5 = None  #401 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_101, _C.Mod, '_C.Mod', 1, ())  #401 (line in Coconut source)
            if _coconut_match_check_5:  #401 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #401 (line in Coconut source)
                x = _coconut_match_set_name_x  #401 (line in Coconut source)
                y = _coconut_match_set_name_y  #401 (line in Coconut source)
                if _is_signed(tp):  #401 (line in Coconut source)

                    return _coconut_tail_call_of(_call)(_helper("mod", tp), x, y)  #401 (line in Coconut source)
                else:  #401 (line in Coconut source)
                    _coconut_match_check_5 = False  #401 (line in Coconut source)

        if not _coconut_match_check_5:  #402 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #402 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #402 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[0]  #402 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #402 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #402 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_105, _C.BwShiftL):  #402 (line in Coconut source)
                    _coconut_match_temp_108 = _coconut_match_fields(_coconut_match_temp_105, _C.BwShiftL, '_C.BwShiftL', 2)  # type: _coconut_matched_fields  #402 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_106  #402 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_107  #402 (line in Coconut source)
                    if _coconut_match_temp_108 is not None:  #402 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_108[0]  #402 (line in Coconut source)
                        if not _coconut_match_kwargs:  #402 (line in Coconut source)
                            _coconut_match_check_5 = True  #402 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_108 is None:  #402 (line in Coconut source)
                        _coconut_match_check_5 = None  #402 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_105, _C.BwShiftL, '_C.BwShiftL', 2, ())  #402 (line in Coconut source)
            if _coconut_match_check_5:  #402 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #402 (line in Coconut source)
                x = _coconut_match_set_name_x  #402 (line in Coconut source)
                y = _coconut_match_set_name_y  #402 (line in Coconut source)

                return _coconut_tail_call_of(_shifted)(tp, x, y, "<<", _A.LitInt(0))  #402 (line in Coconut source)

        if not _coconut_match_check_5:  #403 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #403 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #403 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[0]  #403 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #403 (line in Coconut source)
                _coconut_match_temp_111 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #403 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_109, _C.BwShiftR):  #403 (line in Coconut source)
                    _coconut_match_temp_112 = _coconut_match_fields(_coconut_match_temp_109, _C.BwShiftR, '_C.BwShiftR', 2)  # type: _coconut_matched_fields  #403 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_110  #403 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_111  #403 (line in Coconut source)
                    if _coconut_match_temp_112 is not None:  #403 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_112[0]  #403 (line in Coconut source)
                        if not _coconut_match_kwargs:  #403 (line in Coconut source)
                            _coconut_match_check_5 = True  #403 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_112 is None:  #403 (line in Coconut source)
                        _coconut_match_check_5 = None  #403 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_109, _C.BwShiftR, '_C.BwShiftR', 2, ())  #403 (line in Coconut source)
            if _coconut_match_check_5:  #403 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #403 (line in Coconut source)
                x = _coconut_match_set_name_x  #403 (line in Coconut source)
                y = _coconut_match_set_name_y  #403 (line in Coconut source)

                return _coconut_tail_call_of(_shifted)(tp, x, y, ">>", (  #403 (line in Coconut source)
                    _A.BinaryOp(">>", x, _A.LitInt(tp._bits - 1)) if _is_signed(tp) else _A.LitInt(0)))  #404 (line in Coconut source)

        if not _coconut_match_check_5:  #406 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #406 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("known" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #406 (line in Coconut source)
                _coconut_match_temp_113 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("known")  #406 (line in Coconut source)
                _coconut_match_temp_114 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #406 (line in Coconut source)
                _coconut_match_temp_115 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #406 (line in Coconut source)
                _coconut_match_set_name_known = _coconut_match_temp_113  #406 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_114  #406 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_115  #406 (line in Coconut source)
                if not _coconut_match_kwargs:  #406 (line in Coconut source)
                    _coconut_match_check_5 = True  #406 (line in Coconut source)
            if _coconut_match_check_5:  #406 (line in Coconut source)
                _coconut_match_check_5 = False  #406 (line in Coconut source)
                if not _coconut_match_check_5:  #406 (line in Coconut source)
                    if _coconut_isinstance(_coconut_match_temp_113, _C.Add):  #406 (line in Coconut source)
                        _coconut_match_temp_116 = _coconut_match_fields(_coconut_match_temp_113, _C.Add, '_C.Add', 1)  # type: _coconut_matched_fields  #406 (line in Coconut source)
                        if _coconut_match_temp_116 is not None:  #406 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_116[0]  #406 (line in Coconut source)
                            _coconut_match_check_5 = True  #406 (line in Coconut source)
                    if _coconut_match_check_5:  #406 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #406 (line in Coconut source)

                if not _coconut_match_check_5:  #406 (line in Coconut source)
                    _coconut_match_temp_117 = _coconut_match_temp_113  #406 (line in Coconut source)
                    if _coconut_isinstance(_coconut_match_temp_117, _C.Sub):  #406 (line in Coconut source)
                        _coconut_match_temp_118 = _coconut_match_fields(_coconut_match_temp_117, _C.Sub, '_C.Sub', 1)  # type: _coconut_matched_fields  #406 (line in Coconut source)
                        if _coconut_match_temp_118 is not None:  #406 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_118[0]  #406 (line in Coconut source)
                            _coconut_match_check_5 = True  #406 (line in Coconut source)
                    if _coconut_match_check_5:  #406 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #406 (line in Coconut source)

                if not _coconut_match_check_5:  #406 (line in Coconut source)
                    _coconut_match_temp_119 = _coconut_match_temp_113  #406 (line in Coconut source)
                    if _coconut_isinstance(_coconut_match_temp_119, _C.Mul):  #406 (line in Coconut source)
                        _coconut_match_temp_120 = _coconut_match_fields(_coconut_match_temp_119, _C.Mul, '_C.Mul', 1)  # type: _coconut_matched_fields  #406 (line in Coconut source)
                        if _coconut_match_temp_120 is not None:  #406 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_120[0]  #406 (line in Coconut source)
                            _coconut_match_check_5 = True  #406 (line in Coconut source)
                    if _coconut_match_check_5:  #406 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #406 (line in Coconut source)

            if _coconut_match_check_5:  #406 (line in Coconut source)
                known = _coconut_match_set_name_known  #406 (line in Coconut source)
                x = _coconut_match_set_name_x  #406 (line in Coconut source)
                y = _coconut_match_set_name_y  #406 (line in Coconut source)

                return _coconut_tail_call_of(_narrowed)(tp, _A.BinaryOp(_SYMBOLS[type(known)], x, y))  #407 (line in Coconut source)

        if not _coconut_match_check_5:  #409 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #409 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #409 (line in Coconut source)
                _coconut_match_temp_121 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #409 (line in Coconut source)
                _coconut_match_temp_122 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #409 (line in Coconut source)
                _coconut_match_temp_123 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #409 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_121  #409 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_122  #409 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_123  #409 (line in Coconut source)
                if not _coconut_match_kwargs:  #409 (line in Coconut source)
                    _coconut_match_check_5 = True  #409 (line in Coconut source)
            if _coconut_match_check_5:  #409 (line in Coconut source)
                op = _coconut_match_set_name_op  #409 (line in Coconut source)
                x = _coconut_match_set_name_x  #409 (line in Coconut source)
                y = _coconut_match_set_name_y  #409 (line in Coconut source)

                return _coconut_tail_call_of(_A.BinaryOp)(_SYMBOLS[type(op)], x, y)  #409 (line in Coconut source)



        if not _coconut_match_check_5:  #392 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _op2', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_2)  #392 (line in Coconut source)




if TYPE_CHECKING:  #412 (line in Coconut source)
    def _is_safe(y: _A.Expr) -> bool:  #412 (line in Coconut source)
        """Whether numbers can be divided by this without anything that C doesn't define."""  #412 (line in Coconut source)

        _coconut_case_fields_38 = _coconut_match_fields(None, _A.Cast, '_A.Cast', 2)  # type: _coconut_matched_fields  #415 (line in Coconut source)
        _coconut_case_fields_39 = _coconut_match_fields(None, _A.LitInt, '_A.LitInt', 1)  # type: _coconut_matched_fields  #415 (line in Coconut source)
        if _coconut.isinstance(y, _A.Cast) and _coconut.bool():  #415 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(_A.Cast)(y))[1]  #415 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _A.LitInt)  #415 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(_A.LitInt)(_coconut_case_item_5))[0]  #415 (line in Coconut source)
            return n not in (0, -1)  #415 (line in Coconut source)
        return False  #416 (line in Coconut source)


else:  #412 (line in Coconut source)
    @_coconut_match_params('1 y', {"y": '_A.Expr', "return": 'bool'})  #412 (line in Coconut source)
    def _is_safe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #412 (line in Coconut source)
        """Whether numbers can be divided by this without anything that C doesn't define."""  #412 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #412 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #412 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #412 (line in Coconut source)
        if not _coconut_match_check_6:  #415 (line in Coconut source)
            if _coconut_match_args_len == 1:  #415 (line in Coconut source)
                _coconut_match_temp_124 = _coconut_match_args[0]  #415 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_124, _A.Cast):  #415 (line in Coconut source)
                    _coconut_match_temp_125 = _coconut_match_fields(_coconut_match_temp_124, _A.Cast, '_A.Cast', 2)  # type: _coconut_matched_fields  #415 (line in Coconut source)
                    if _coconut_match_temp_125 is not None:  #415 (line in Coconut source)
                        _coconut_match_temp_126 = _coconut_match_temp_125[1]  #415 (line in Coconut source)
                        if _coconut_isinstance(_coconut_match_temp_126, _A.LitInt):  #415 (line in Coconut source)
                            _coconut_match_temp_127 = _coconut_match_fields(_coconut_match_temp_126, _A.LitInt, '_A.LitInt', 1)  # type: _coconut_matched_fields  #415 (line in Coconut source)
                            if _coconut_match_temp_127 is not None:  #415 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_match_temp_127[0]  #415 (line in Coconut source)
                                if not _coconut_match_kwargs:  #415 (line in Coconut source)
                                    _coconut_match_check_6 = True  #415 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_127 is None:  #415 (line in Coconut source)
                                _coconut_match_check_6 = None  #415 (line in Coconut source)
                                _coconut_match_left_out_3 = (_coconut_match_temp_126, _A.LitInt, '_A.LitInt', 1, ())  #415 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_125 is None:  #415 (line in Coconut source)
                        _coconut_match_check_6 = None  #415 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_124, _A.Cast, '_A.Cast', 2, ())  #415 (line in Coconut source)
            if _coconut_match_check_6:  #415 (line in Coconut source)
                n = _coconut_match_set_name_n  #415 (line in Coconut source)

                return n not in (0, -1)  #415 (line in Coconut source)

        if not _coconut_match_check_6:  #416 (line in Coconut source)
            if _coconut_match_args_len == 1:  #416 (line in Coconut source)
                if not _coconut_match_kwargs:  #416 (line in Coconut source)
                    _coconut_match_check_6 = True  #416 (line in Coconut source)
            if _coconut_match_check_6:  #416 (line in Coconut source)

                return False  #416 (line in Coconut source)



        if not _coconut_match_check_6:  #412 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_safe', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_3)  #412 (line in Coconut source)




@_coconut_tco  #419 (line in Coconut source)
def _shifted(tp: T.Any, x: _A.Expr, y: _A.Expr, op: str, beyond: _A.Expr) -> _A.Expr:  #419 (line in Coconut source)
    """A shift, by any number of bits: C only defines it if that's less than the number has."""  #420 (line in Coconut source)
    _coconut_where_by_0 = _known(y)  #426 (line in Coconut source)
    _coconut_where_shifted_0 = (  #427 (line in Coconut source)
        _narrowed(tp, _A.BinaryOp(op, x, y)) if op == "<<" else _A.BinaryOp(op, x, y))  #428 (line in Coconut source)


    if _coconut_where_by_0 is not None and 0 <= _coconut_where_by_0 < tp._bits:  #424 (line in Coconut source)
        return _coconut_where_shifted_0  #424 (line in Coconut source)
    if _coconut_where_by_0 is not None:  #424 (line in Coconut source)
        return beyond  #424 (line in Coconut source)
    return _coconut_tail_call_of(_A.Cond)(_A.BinaryOp("<", y, _A.LitInt(tp._bits)), _coconut_where_shifted_0, beyond)  #424 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shifted)  #419 (line in Coconut source)


if TYPE_CHECKING:  #432 (line in Coconut source)
    def _known(x: _A.Expr) -> _coconut.typing.Optional[int]:  #432 (line in Coconut source)

        _coconut_case_fields_40 = _coconut_match_fields(None, _A.Cast, '_A.Cast', 2)  # type: _coconut_matched_fields  #434 (line in Coconut source)
        _coconut_case_fields_41 = _coconut_match_fields(None, _A.LitInt, '_A.LitInt', 1)  # type: _coconut_matched_fields  #434 (line in Coconut source)
        if _coconut.isinstance(x, _A.Cast) and _coconut.bool():  #434 (line in Coconut source)
            _coconut_case_item_6 = _coconut.data_fields_tuple(_coconut.fields_of(_A.Cast)(x))[1]  #434 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _A.LitInt)  #434 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(_A.LitInt)(_coconut_case_item_6))[0]  #434 (line in Coconut source)
            return n  #434 (line in Coconut source)
        return None  #435 (line in Coconut source)


# Dividing numbers with a sign, for which C's operators aren't always right:


else:  #432 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": '_A.Expr', "return": '_coconut.typing.Optional[int]'})  #432 (line in Coconut source)
    def _known(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #432 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #432 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #432 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #432 (line in Coconut source)
        if not _coconut_match_check_7:  #434 (line in Coconut source)
            if _coconut_match_args_len == 1:  #434 (line in Coconut source)
                _coconut_match_temp_128 = _coconut_match_args[0]  #434 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_128, _A.Cast):  #434 (line in Coconut source)
                    _coconut_match_temp_129 = _coconut_match_fields(_coconut_match_temp_128, _A.Cast, '_A.Cast', 2)  # type: _coconut_matched_fields  #434 (line in Coconut source)
                    if _coconut_match_temp_129 is not None:  #434 (line in Coconut source)
                        _coconut_match_temp_130 = _coconut_match_temp_129[1]  #434 (line in Coconut source)
                        if _coconut_isinstance(_coconut_match_temp_130, _A.LitInt):  #434 (line in Coconut source)
                            _coconut_match_temp_131 = _coconut_match_fields(_coconut_match_temp_130, _A.LitInt, '_A.LitInt', 1)  # type: _coconut_matched_fields  #434 (line in Coconut source)
                            if _coconut_match_temp_131 is not None:  #434 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_match_temp_131[0]  #434 (line in Coconut source)
                                if not _coconut_match_kwargs:  #434 (line in Coconut source)
                                    _coconut_match_check_7 = True  #434 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_131 is None:  #434 (line in Coconut source)
                                _coconut_match_check_7 = None  #434 (line in Coconut source)
                                _coconut_match_left_out_4 = (_coconut_match_temp_130, _A.LitInt, '_A.LitInt', 1, ())  #434 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_129 is None:  #434 (line in Coconut source)
                        _coconut_match_check_7 = None  #434 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_128, _A.Cast, '_A.Cast', 2, ())  #434 (line in Coconut source)
            if _coconut_match_check_7:  #434 (line in Coconut source)
                n = _coconut_match_set_name_n  #434 (line in Coconut source)

                return n  #434 (line in Coconut source)

        if not _coconut_match_check_7:  #435 (line in Coconut source)
            if _coconut_match_args_len == 1:  #435 (line in Coconut source)
                if not _coconut_match_kwargs:  #435 (line in Coconut source)
                    _coconut_match_check_7 = True  #435 (line in Coconut source)
            if _coconut_match_check_7:  #435 (line in Coconut source)

                return None  #435 (line in Coconut source)






        if not _coconut_match_check_7:  #432 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _known', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_4)  #432 (line in Coconut source)




def _helper(name: str, tp: T.Any) -> str:  #441 (line in Coconut source)
    return f"copilot_{name}_{_TYPES[tp][:-2]}"  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_helper)  #441 (line in Coconut source)


def _helpers(exprs: _coconut.typing.Sequence[UExpr]) -> T.List[_A.FunDef]:  #444 (line in Coconut source)
    """The functions that these expressions need: of each type, in the order of their names."""  #445 (line in Coconut source)
    _coconut_where_operators_0 = [  #452 (line in Coconut source)
        T.cast(T.Any, x).op  #453 (line in Coconut source)
        for expr in exprs  #454 (line in Coconut source)
        for x in _all(expr.uExprExpr)  #455 (line in Coconut source)
        if (isinstance)(x, _C.Op2)]  #456 (line in Coconut source)


    return [  #446 (line in Coconut source)
        make(tp)  #447 (line in Coconut source)
        for name, make, op in (("div", _div, _C.Div), ("mod", _mod, _C.Mod))  #448 (line in Coconut source)
        for tp in (Int8, Int16, Int32, Int64)  #449 (line in Coconut source)
        if any((type(used) is op and used.opType is tp for used in _coconut_where_operators_0))]  #450 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_helpers)  #444 (line in Coconut source)


@_coconut_tco  #460 (line in Coconut source)
def _helper_of(name: str, tp: T.Any, *body: _A.Stmt) -> _A.FunDef:  #460 (line in Coconut source)
    return _coconut_tail_call_of(_A.FunDef)(  #461 (line in Coconut source)
        Just(_A.Static()),  #462 (line in Coconut source)
        _type(tp),  #463 (line in Coconut source)
        _helper(name, tp),  #464 (line in Coconut source)
        [_A.Param(_type(tp), "x"), _A.Param(_type(tp), "y")], [],  #465 (line in Coconut source)
        body)  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_helper_of)  #460 (line in Coconut source)


@_coconut_tco  #471 (line in Coconut source)
def _div(tp: T.Any) -> _A.FunDef:  #471 (line in Coconut source)
    """Division by -1 is a negation, which wraps around for the smallest number."""  #472 (line in Coconut source)
    _coconut_where_x_0, _coconut_where_y_0 = _A.Ident_("x"), _A.Ident_("y")  #478 (line in Coconut source)
    _coconut_where_unsigned_0 = {Int8: Word8, Int16: Word16, Int32: Word32, Int64: Word64}[tp]  #479 (line in Coconut source)


    return _coconut_tail_call_of(_helper_of)("div", tp, _A.Return(Just(_A.Cond(  #473 (line in Coconut source)
        _A.BinaryOp("==", _coconut_where_y_0, _A.LitInt(-1)),  #474 (line in Coconut source)
        _A.Cast(_type(tp), _A.LitInt(0) - _A.Cast(_type(_coconut_where_unsigned_0), _coconut_where_x_0)),  #475 (line in Coconut source)
        _A.BinaryOp("/", _coconut_where_x_0, _coconut_where_y_0)))))  #476 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_div)  #471 (line in Coconut source)


@_coconut_tco  #482 (line in Coconut source)
def _mod(tp: T.Any) -> _A.FunDef:  #482 (line in Coconut source)
    """The remainder with the sign of the divisor."""  #483 (line in Coconut source)
    _coconut_where_x_1, _coconut_where_y_1 = _A.Ident_("x"), _A.Ident_("y")  #503 (line in Coconut source)


    # What a specification has in it:


    return _coconut_tail_call_of(_helper_of)(  #484 (line in Coconut source)
        "mod",  #485 (line in Coconut source)
        tp,  #486 (line in Coconut source)
        _A.If(_A.BinaryOp("==", _coconut_where_y_1, _A.LitInt(-1)), [_A.Return(Just(_A.LitInt(0))),]),  #487 (line in Coconut source)
        _assign(_coconut_where_x_1, _coconut_where_x_1 % _coconut_where_y_1),  #488 (line in Coconut source)
        _A.Return(Just(_A.Cond(  #489 (line in Coconut source)
            _A.BinaryOp(  #490 (line in Coconut source)
                "&&",  #491 (line in Coconut source)
                _A.BinaryOp("!=", _coconut_where_x_1, _A.LitInt(0)),  #492 (line in Coconut source)
                _A.BinaryOp(  #493 (line in Coconut source)
                    "!=",  #494 (line in Coconut source)
                    _A.BinaryOp("<", _coconut_where_x_1, _A.LitInt(0)),  #495 (line in Coconut source)
                    _A.BinaryOp("<", _coconut_where_y_1, _A.LitInt(0)))), _coconut_where_x_1 + _coconut_where_y_1, _coconut_where_x_1))))  #496 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mod)  #482 (line in Coconut source)


def _all(expr: _C.Expr) -> T.List[_C.Expr]:  #509 (line in Coconut source)
    """An expression and everything in it."""  #510 (line in Coconut source)
    return [expr, *(y for x in _C.children(expr) for y in _all(x))]  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all)  #509 (line in Coconut source)


def _expressions(streams: _coconut.typing.Sequence[Stream], triggers: _coconut.typing.Sequence[Trigger]) -> T.List[UExpr]:  #514 (line in Coconut source)
    return [  #515 (line in Coconut source)
        *(UExpr(stream.streamExprType, stream.streamExpr) for stream in streams), *(  #516 (line in Coconut source)
            expr  #518 (line in Coconut source)
            for trigger in triggers  #519 (line in Coconut source)
            for expr in [UExpr(bool, trigger.triggerGuard), *trigger.triggerArgs])]  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expressions)  #514 (line in Coconut source)


def _externs(exprs: _coconut.typing.Sequence[UExpr]) -> T.List[(_coconut.typing.Tuple[str, T.Any])]:  #525 (line in Coconut source)
    """The variables that are used, once each."""  #526 (line in Coconut source)
    return list({  #527 (line in Coconut source)
        x.name: x.exprType  #528 (line in Coconut source)
        for expr in exprs  #529 (line in Coconut source)
        for x in _all(expr.uExprExpr)  #530 (line in Coconut source)
        if (isinstance)(x, _C.ExternVar)  #531 (line in Coconut source)
        }.items())  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_externs)  #525 (line in Coconut source)


def _structs(exprs: _coconut.typing.Sequence[UExpr]) -> T.List[T.Any]:  #535 (line in Coconut source)
    """The structs that are used, each after those that are in it."""  #536 (line in Coconut source)
    return list(dict.fromkeys(  #537 (line in Coconut source)
        (tp  #538 (line in Coconut source)
        for expr in exprs  #539 (line in Coconut source)
        for x in _all(expr.uExprExpr)  #540 (line in Coconut source)
        if not (isinstance)(x, (_C.Op1, _C.Op2, _C.Op3))  #541 (line in Coconut source)
        for found in (  #542 (line in Coconut source)
            [x.boundType, x.exprType] if (isinstance)(x, _C.Local) else [x.exprType,])  #543 (line in Coconut source)
        for tp in _structs_in(found))))  #545 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_structs)  #535 (line in Coconut source)


if TYPE_CHECKING:  #549 (line in Coconut source)
    @_coconut_tco  #549 (line in Coconut source)
    def _structs_in(tp: T.Any) -> T.List[T.Any]:  #549 (line in Coconut source)

        _coconut_case_tp_29 = tp  #551 (line in Coconut source)
        if isArray(_coconut_case_tp_29):  #551 (line in Coconut source)
            return _structs_in(_C.arrayParts(_coconut_case_tp_29)[1])  #551 (line in Coconut source)
        _coconut_case_tp_30 = _coconut_sentinel  #552 (line in Coconut source)
        if isStruct(_coconut_case_tp_30):  #552 (line in Coconut source)
            return [*(x for field in _C.structFields(_coconut_case_tp_30).values() for x in _structs_in(field)), _coconut_case_tp_30]  #553 (line in Coconut source)
        return []  #555 (line in Coconut source)


else:  #549 (line in Coconut source)
    @_coconut_tco  #549 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'T.Any', "return": 'T.List[T.Any]'})  #549 (line in Coconut source)
    def _structs_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #549 (line in Coconut source)

        while True:  #549 (line in Coconut source)
            _coconut_match_check_8 = False  # type: _coconut.bool  #549 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #549 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #549 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #549 (line in Coconut source)
            if not _coconut_match_check_8:  #551 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #551 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #551 (line in Coconut source)
                    _coconut_match_temp_132 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #551 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_132  #551 (line in Coconut source)
                    if not _coconut_match_kwargs:  #551 (line in Coconut source)
                        _coconut_match_check_8 = True  #551 (line in Coconut source)
                if _coconut_match_check_8:  #551 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #551 (line in Coconut source)
                    if isArray(tp):  #551 (line in Coconut source)

                        try:  #551 (line in Coconut source)
                            _coconut_tre_check_0 = _structs_in is _coconut_recursive_func_2  #551 (line in Coconut source)
                        except _coconut.NameError:  #551 (line in Coconut source)
                            _coconut_tre_check_0 = False  #551 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #551 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (_C.arrayParts(tp)[1],), {}  #551 (line in Coconut source)
                            continue  #551 (line in Coconut source)
                        else:  #551 (line in Coconut source)
                            return _coconut_tail_call_of(_structs_in)(_C.arrayParts(tp)[1])  #551 (line in Coconut source)

                    else:  #551 (line in Coconut source)
                        _coconut_match_check_8 = False  #551 (line in Coconut source)

            if not _coconut_match_check_8:  #552 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #552 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #552 (line in Coconut source)
                    _coconut_match_temp_133 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #552 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_133  #552 (line in Coconut source)
                    if not _coconut_match_kwargs:  #552 (line in Coconut source)
                        _coconut_match_check_8 = True  #552 (line in Coconut source)
                if _coconut_match_check_8:  #552 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #552 (line in Coconut source)
                    if isStruct(tp):  #552 (line in Coconut source)

                        return [*(x for field in _C.structFields(tp).values() for x in _structs_in(field)), tp]  #553 (line in Coconut source)
                    else:  #552 (line in Coconut source)
                        _coconut_match_check_8 = False  #552 (line in Coconut source)

            if not _coconut_match_check_8:  #555 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #555 (line in Coconut source)
                if _coconut_match_args_len == 1:  #555 (line in Coconut source)
                    if not _coconut_match_kwargs:  #555 (line in Coconut source)
                        _coconut_match_check_8 = True  #555 (line in Coconut source)
                if _coconut_match_check_8:  #555 (line in Coconut source)

                    return []  #555 (line in Coconut source)



            if _coconut_match_check_8 is False:  #549 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _structs_in', _coconut_match_args, _coconut_match_kwargs)  #549 (line in Coconut source)
            return None  #549 (line in Coconut source)

    _coconut_recursive_func_2 = _structs_in  #549 (line in Coconut source)



def _signature(trigger: Trigger) -> T.Any:  #558 (line in Coconut source)
    return (trigger.triggerName, tuple((arg.uExprType for arg in trigger.triggerArgs)))  #559 (line in Coconut source)


# The files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_signature)  #558 (line in Coconut source)


@_coconut_tco  #565 (line in Coconut source)
def _generator(name: str, output: str, arg: UExpr) -> _A.FunDef:  #565 (line in Coconut source)
    """A function for an expression, which writes an array to where its argument says."""  #566 (line in Coconut source)
    _coconut_where_tp_0, _coconut_where_expr_0 = arg  #586 (line in Coconut source)
    _coconut_where_value_0, _coconut_where_code_0 = runState(_expr(_coconut_where_expr_0), _Code())  #587 (line in Coconut source)


    if isArray(_coconut_where_tp_0):  #576 (line in Coconut source)
        return _coconut_tail_call_of(_A.FunDef)(  #568 (line in Coconut source)
                Just(_A.Static()),  #569 (line in Coconut source)
                _VOID,  #570 (line in Coconut source)
                name,  #571 (line in Coconut source)
                [_A.Param(_type(_coconut_where_tp_0), output),],  #572 (line in Coconut source)
                _coconut_where_code_0.declns,  #573 (line in Coconut source)
                [*_coconut_where_code_0.stmts, _store(_coconut_where_tp_0, _A.Ident_(output), _coconut_where_value_0)])  #574 (line in Coconut source)
    return _coconut_tail_call_of(_A.FunDef)(  #577 (line in Coconut source)
            Just(_A.Static()),  #578 (line in Coconut source)
            _type(_coconut_where_tp_0),  #579 (line in Coconut source)
            name, [],  #580 (line in Coconut source)
            _coconut_where_code_0.declns,  #582 (line in Coconut source)
            [*_coconut_where_code_0.stmts, _A.Return(Just(_coconut_where_value_0))])  #583 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_generator)  #565 (line in Coconut source)


@_coconut_tco  #590 (line in Coconut source)
def _accessor(stream: Stream) -> _A.FunDef:  #590 (line in Coconut source)
    """A function that gets the value that a stream has in some steps."""  #591 (line in Coconut source)
    _coconut_where_number_0 = stream.streamId  #603 (line in Coconut source)


    return _coconut_tail_call_of(_A.FunDef)(  #592 (line in Coconut source)
        Just(_A.Static()),  #593 (line in Coconut source)
        _A.decay(_type(stream.streamExprType)),  #594 (line in Coconut source)
        _get_name(_coconut_where_number_0),  #595 (line in Coconut source)
        [_A.Param(_SIZE_T, "x"),], [],  #596 (line in Coconut source)
        [_A.Return(Just(_A.Index(  #598 (line in Coconut source)
            _A.Ident_(_stream_name(_coconut_where_number_0)),  #599 (line in Coconut source)
            (_A.Ident_(_index_name(_coconut_where_number_0)) + _A.Ident_("x")) % _length(stream)))),])  #600 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_accessor)  #590 (line in Coconut source)


@_coconut_tco  #606 (line in Coconut source)
def _length(stream: Stream) -> _A.Expr:  #606 (line in Coconut source)
    return _coconut_tail_call_of(_A.Cast)(  #606 (line in Coconut source)
        _SIZE_T, _A.LitInt(len(stream.streamBuffer)))  #607 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_length)  #606 (line in Coconut source)


def _named(triggers: _coconut.typing.Sequence[Trigger]) -> T.List[(_coconut.typing.Tuple[str, Trigger])]:  #611 (line in Coconut source)
    """Triggers with a name for each, even if some have the same."""  #612 (line in Coconut source)
    return [(f"{trigger.triggerName}_{i}", trigger) for i, trigger in enumerate(triggers)]  #613 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_named)  #611 (line in Coconut source)


@_coconut_tco  #616 (line in Coconut source)
def _put_in(tp: T.Any, to: str, generator: str) -> _A.Stmt:  #616 (line in Coconut source)
    if isArray(tp):  #617 (line in Coconut source)
        return _coconut_tail_call_of(_A.ExprStmt)(_call(generator, _A.Ident_(to)))  #617 (line in Coconut source)
    return _coconut_tail_call_of(_assign)(_A.Ident_(to), _call(generator))  #618 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_in)  #616 (line in Coconut source)


@_coconut_tco  #622 (line in Coconut source)
def _check(name: str, trigger: Trigger) -> _A.Stmt:  #622 (line in Coconut source)
    """Calls a trigger with copies of its arguments, by reference if they're structs."""  #623 (line in Coconut source)
    return _coconut_tail_call_of(_A.If)(_call(_guard_name(name)), [*(  #624 (line in Coconut source)
            _put_in(arg.uExprType, _temp_name(name, i), _arg_name(name, i))  #626 (line in Coconut source)
            for i, arg in enumerate(trigger.triggerArgs)),  #627 (line in Coconut source)
        _A.ExprStmt(_call(trigger.triggerName, *(  #629 (line in Coconut source)
            _A.UnaryOp("&", temp) if isStruct(arg.uExprType) else temp  #630 (line in Coconut source)
            for i, arg in enumerate(trigger.triggerArgs)  #631 (line in Coconut source)
            for temp in (_A.Ident_(_temp_name(name, i)),))))])  #632 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #622 (line in Coconut source)


@_coconut_tco  #637 (line in Coconut source)
def _step(  #637 (line in Coconut source)
    settings: CSettings,  #638 (line in Coconut source)
    streams: _coconut.typing.Sequence[Stream],  #639 (line in Coconut source)
    triggers: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Trigger])],  #640 (line in Coconut source)
    externs: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, T.Any])]  #641 (line in Coconut source)
    ) -> _A.FunDef:  #642 (line in Coconut source)
    return _coconut_tail_call_of(_A.FunDef)(  #643 (line in Coconut source)
        nothing,  #644 (line in Coconut source)
        _VOID,  #645 (line in Coconut source)
        settings.cSettingsStepFunctionName, [], [*(  #646 (line in Coconut source)
                _variable(_type(x.streamExprType), f"{_stream_name(x.streamId)}_tmp")  #650 (line in Coconut source)
                for x in streams), *(  #651 (line in Coconut source)
                _variable(_type(arg.uExprType), _temp_name(name, i))  #654 (line in Coconut source)
                for name, trigger in triggers  #655 (line in Coconut source)
                for i, arg in enumerate(trigger.triggerArgs))], [*(  #656 (line in Coconut source)
                _store(tp, _A.Ident_(_copy_name(name)), _A.Ident_(name))  #661 (line in Coconut source)
                for name, tp in externs),  #662 (line in Coconut source)
            *(_check(name, trigger) for name, trigger in triggers), *(  #664 (line in Coconut source)
                _put_in(  #666 (line in Coconut source)
                    x.streamExprType,  #667 (line in Coconut source)
                    f"{_stream_name(x.streamId)}_tmp",  #668 (line in Coconut source)
                    _gen_name(x.streamId))  #669 (line in Coconut source)
                for x in streams), *(  #671 (line in Coconut source)
                _store(  #674 (line in Coconut source)
                    x.streamExprType,  #675 (line in Coconut source)
                    _A.Index(  #676 (line in Coconut source)
                        _A.Ident_(_stream_name(x.streamId)),  #677 (line in Coconut source)
                        _A.Ident_(_index_name(x.streamId))),  #678 (line in Coconut source)
                    _A.Ident_(f"{_stream_name(x.streamId)}_tmp"))  #680 (line in Coconut source)
                for x in streams), *(  #682 (line in Coconut source)
                _assign(index, (index + _A.Cast(_SIZE_T, _A.LitInt(1))) % _length(x))  #685 (line in Coconut source)
                for x in streams  #686 (line in Coconut source)
                for index in (_A.Ident_(_index_name(x.streamId)),))])  #687 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step)  #637 (line in Coconut source)


@_coconut_tco  #693 (line in Coconut source)
def compileC(settings: CSettings, spec: Spec) -> _A.TransUnit:  #693 (line in Coconut source)
    """What's in the .c file, after what it includes."""  #694 (line in Coconut source)
    _coconut_where_static_0 = Just(_A.Static())  #752 (line in Coconut source)
    _coconut_where_streams_0 = spec.specStreams  #753 (line in Coconut source)
    _coconut_where_triggers_0 = _named(spec.specTriggers)  #754 (line in Coconut source)
    _coconut_where_exprs_0 = _expressions(_coconut_where_streams_0, spec.specTriggers)  #755 (line in Coconut source)
    _coconut_where_externs_0 = _externs(_coconut_where_exprs_0)  #756 (line in Coconut source)


    return _coconut_tail_call_of(_A.TransUnit)([*(  #695 (line in Coconut source)
                _variable(_type(tp), _copy_name(name), storage=_coconut_where_static_0)  #698 (line in Coconut source)
                for name, tp in _coconut_where_externs_0), *(  #699 (line in Coconut source)
                _variable(  #702 (line in Coconut source)
                    _A.Array(  #703 (line in Coconut source)
                        _type(x.streamExprType), Just(_A.LitInt(len(x.streamBuffer)))),  #704 (line in Coconut source)
                    _stream_name(x.streamId),  #706 (line in Coconut source)
                    Just(_A.InitList([  #707 (line in Coconut source)
                        _A.InitItem(nothing, _init(x.streamExprType, y))  #708 (line in Coconut source)
                        for y in x.streamBuffer]))  #709 (line in Coconut source)
                    , _coconut_where_static_0)  #710 (line in Coconut source)
                for x in _coconut_where_streams_0), *(  #713 (line in Coconut source)
                _variable(  #716 (line in Coconut source)
                    _SIZE_T,  #717 (line in Coconut source)
                    _index_name(x.streamId),  #718 (line in Coconut source)
                    Just(_A.InitExpr(_A.LitInt(0))), _coconut_where_static_0)  #719 (line in Coconut source)
                for x in _coconut_where_streams_0)], [  #722 (line in Coconut source)
            *_helpers(_coconut_where_exprs_0),  #726 (line in Coconut source)
            *map(_accessor, _coconut_where_streams_0), *(  #727 (line in Coconut source)
                _generator(  #729 (line in Coconut source)
                    _gen_name(x.streamId),  #730 (line in Coconut source)
                    f"{_stream_name(x.streamId)}_output",  #731 (line in Coconut source)
                    UExpr(x.streamExprType, x.streamExpr))  #732 (line in Coconut source)
                for x in _coconut_where_streams_0), *(  #734 (line in Coconut source)
                fun  #737 (line in Coconut source)
                for name, trigger in  #738 (line in Coconut source)
                _coconut_where_triggers_0 for fun in [  #739 (line in Coconut source)
                    _generator(_guard_name(name), "", UExpr(bool, trigger.triggerGuard)), *(  #740 (line in Coconut source)
                        _generator(  #742 (line in Coconut source)
                            _arg_name(name, i), f"{_arg_name(name, i)}_output", arg)  #743 (line in Coconut source)
                        for i, arg in enumerate(trigger.triggerArgs))]),  #745 (line in Coconut source)
            _step(settings, _coconut_where_streams_0, _coconut_where_triggers_0, _coconut_where_externs_0)])  #749 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(compileC)  #693 (line in Coconut source)


@_coconut_tco  #759 (line in Coconut source)
def compileH(settings: CSettings, spec: Spec) -> _A.TransUnit:  #759 (line in Coconut source)
    """What's in the .h file."""  #760 (line in Coconut source)
    _coconut_where_exprs_1 = _expressions(spec.specStreams, spec.specTriggers)  #783 (line in Coconut source)


    return _coconut_tail_call_of(_A.TransUnit)([  #761 (line in Coconut source)
            *(_A.TypeDecln(_type(tp)) for tp in _structs(_coconut_where_exprs_1)), *(  #763 (line in Coconut source)
                _variable(_type(tp), name, storage=Just(_A.Extern()))  #765 (line in Coconut source)
                for name, tp in _externs(_coconut_where_exprs_1)), *(  #766 (line in Coconut source)
                _A.FunDecln(nothing, _VOID, trigger.triggerName, [  #769 (line in Coconut source)
                    _A.Param(  #770 (line in Coconut source)
                        _A.Ptr(_type(arg.uExprType)) if isStruct(arg.uExprType)  #771 (line in Coconut source)
                        else _type(arg.uExprType),  #772 (line in Coconut source)
                        _arg_name(trigger.triggerName, i))  #773 (line in Coconut source)
                    for i, arg in enumerate(trigger.triggerArgs)])  #775 (line in Coconut source)
                for trigger in {_signature(x): x for x in spec.specTriggers}.values()),  #777 (line in Coconut source)
            _A.FunDecln(nothing, _VOID, settings.cSettingsStepFunctionName, [])], [])  #779 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(compileH)  #759 (line in Coconut source)


@_coconut_tco  #786 (line in Coconut source)
def compileTypeDeclns(spec: Spec) -> _A.TransUnit:  #786 (line in Coconut source)
    """What's in the file with the types."""  #787 (line in Coconut source)
    return _coconut_tail_call_of(_A.TransUnit)([  #788 (line in Coconut source)
            _A.TypeDecln(_A.TypeSpec(_A.StructDecln(Just(_C.typeName(tp)), [  #790 (line in Coconut source)
                _A.FieldDecln(_type(field), name)  #791 (line in Coconut source)
                for name, field in _C.structFields(tp).items()])))  #792 (line in Coconut source)
            for tp in _structs(_expressions(spec.specStreams, spec.specTriggers))], [])  #794 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compileTypeDeclns)  #786 (line in Coconut source)


_KEYWORDS = frozenset((  #800 (line in Coconut source)
        "auto break case char const continue default do double else enum extern float for goto if "  #802 (line in Coconut source)
        + "inline int long register restrict return short signed sizeof static struct switch typedef "  #803 (line in Coconut source)
        + "union unsigned void volatile while _Bool _Complex _Imaginary bool true false"  #804 (line in Coconut source)
    ).split())  #805 (line in Coconut source)


def _names(settings: CSettings, spec: Spec) -> T.List[str]:  #809 (line in Coconut source)
    """Those in a specification that are also names in C."""  #810 (line in Coconut source)
    _coconut_where_exprs_2 = _expressions(spec.specStreams, spec.specTriggers)  #821 (line in Coconut source)


    return [  #811 (line in Coconut source)
        settings.cSettingsStepFunctionName,  #812 (line in Coconut source)
        *(trigger.triggerName for trigger in spec.specTriggers),  #813 (line in Coconut source)
        *(name for name, _ in _externs(_coconut_where_exprs_2)), *(  #814 (line in Coconut source)
            name  #816 (line in Coconut source)
            for tp in _structs(_coconut_where_exprs_2)  #817 (line in Coconut source)
            for name in (_C.typeName(tp), *_C.structFields(tp)))]  #818 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names)  #809 (line in Coconut source)


def compiled(settings: CSettings, prefix: str, spec: Spec) -> T.Mapping[str, str]:  #824 (line in Coconut source)
    """The files that compileWith writes: their names, and what's in them."""  #825 (line in Coconut source)
    if not spec.specTriggers:  #826 (line in Coconut source)
        raise CopilotError(  #827 (line in Coconut source)
            "Copilot error: attempt at compiling empty specification.\n"  #828 (line in Coconut source)
            + "You must define at least one trigger to generate C monitors.")  #829 (line in Coconut source)
    if len(set(map(_signature, spec.specTriggers))) > len(  #831 (line in Coconut source)
        {x.triggerName for x in spec.specTriggers}):  #832 (line in Coconut source)
        raise CopilotError(  #834 (line in Coconut source)
            "Copilot error: attempt at compiling specification with conflicting trigger "  #835 (line in Coconut source)
            + "definitions.\nMultiple triggers have the same name, but different argument types.")  #836 (line in Coconut source)
    wrong = [x for x in _names(settings, spec) if not x.isidentifier() or x in _KEYWORDS]  #838 (line in Coconut source)
    if wrong:  #839 (line in Coconut source)
        badUsage(f"{wrong[0]!r} can't be a name in C")  #840 (line in Coconut source)
    return {  #841 (line in Coconut source)
        f"{prefix}.c": "".join([*(  #842 (line in Coconut source)
                f"#include <{name}.h>\n"  #844 (line in Coconut source)
                for name in ("stdint", "stdbool", "string", "stdlib", "math")),  #845 (line in Coconut source)
            f'\n#include "{prefix}_types.h"\n#include "{prefix}.h"\n\n',  #847 (line in Coconut source)
            render(_A.pretty(compileC(settings, spec)))]),  #848 (line in Coconut source)
        f"{prefix}.h": render(_A.pretty(compileH(settings, spec))),  #850 (line in Coconut source)
        f"{prefix}_types.h": render(_A.pretty(compileTypeDeclns(spec)))}  #851 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compiled)  #824 (line in Coconut source)


@do  #855 (line in Coconut source)
@_coconut_lazy_annotated  #856 (line in Coconut source)
async def compileWith(settings: CSettings, prefix: str, spec: Spec) -> IO[Unit]:  #856 (line in Coconut source)
    """
    compileWith :: CSettings -> String -> Spec -> IO ()
    """  #859 (line in Coconut source)
    files = await IO(lambda: compiled(settings, prefix, spec))  #860 (line in Coconut source)
    directory = settings.cSettingsOutputDirectory  #861 (line in Coconut source)
    await createDirectoryIfMissing(True, directory)  #862 (line in Coconut source)
    await traverse(  #863 (line in Coconut source)
        (lambda name: writeFile(joinPath([directory, name]), files[name])), list(files))  #864 (line in Coconut source)
    return pure(())  #866 (line in Coconut source)



@_coconut_tco  #869 (line in Coconut source)
def compile(prefix: str, spec: Spec) -> IO[Unit]:  #869 (line in Coconut source)
    """
    compile :: String -> Spec -> IO ()
    -- spec is what reify gives
    """  #873 (line in Coconut source)
    return _coconut_tail_call_of(compileWith)(mkDefaultCSettings(), prefix, spec)  #874 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compile)  #869 (line in Coconut source)


__all__ = [  #877 (line in Coconut source)
    "compile",  #878 (line in Coconut source)
    "compileC",  #879 (line in Coconut source)
    "compiled",  #880 (line in Coconut source)
    "compileH",  #881 (line in Coconut source)
    "compileTypeDeclns",  #882 (line in Coconut source)
    "compileWith",  #883 (line in Coconut source)
    "CSettings",  #884 (line in Coconut source)
    "mkDefaultCSettings"]  #885 (line in Coconut source)
