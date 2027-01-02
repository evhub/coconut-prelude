#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfba05a18

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/FieldGrammar/Pretty.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.FieldGrammar.Pretty: writes a value as the fields that a grammar
describes.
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

from prelude.Distribution.CabalSpecVersion import CabalSpecV3_0  #8 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecVersion  #8 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Class import FieldGrammar  #9 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Class import _Boolean  #9 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Class import _Constant  #9 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Class import _FreeText  #9 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Class import _FreeTextDef  #9 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Class import _Hidden  #9 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Class import _Known  #9 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Class import _Monoidal  #9 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Class import _Optional  #9 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Class import _OptionalDef  #9 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Class import _Prefixed  #9 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Class import _Record  #9 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Class import _Unique  #9 (line in Coconut source)
from prelude.Distribution.Fields.Pretty import AnyPrettyField  #24 (line in Coconut source)
from prelude.Distribution.Fields.Pretty import PrettyField  #24 (line in Coconut source)
from prelude.Distribution.Pretty import showFreeText  #25 (line in Coconut source)
from prelude.Distribution.Pretty import showFreeTextV3  #25 (line in Coconut source)
from prelude.Text.PrettyPrint import Doc  #26 (line in Coconut source)
from prelude.Text.PrettyPrint import isEmpty  #26 (line in Coconut source)
from prelude.Text.PrettyPrint import text  #26 (line in Coconut source)
from prelude.Text.PrettyPrint import vcat  #26 (line in Coconut source)
from prelude.base.show import show  #27 (line in Coconut source)
from prelude.base.types import Unit  #28 (line in Coconut source)
from prelude.base.types import maybe  #28 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #31 (line in Coconut source)

@_coconut_tco  #38 (line in Coconut source)
def prettyFieldGrammar(  #31 (line in Coconut source)
    version: CabalSpecVersion,  #32 (line in Coconut source)
    grammar: FieldGrammar[_coconut_typevar_A_0],  #33 (line in Coconut source)
    value: _coconut_typevar_A_0) -> _coconut.typing.Sequence[AnyPrettyField[Unit]]:  #34 (line in Coconut source)
    """
    prettyFieldGrammar :: CabalSpecVersion -> PrettyFieldGrammar s a -> s -> [PrettyField ()]
    """  #38 (line in Coconut source)
    return _coconut_tail_call_of(_pretty)(version, grammar, value)  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyFieldGrammar)  #31 (line in Coconut source)


def _field(name: str, doc: Doc) -> _coconut.typing.Sequence[AnyPrettyField[Unit]]:  #42 (line in Coconut source)
    return [] if isEmpty(doc) else [PrettyField((), name, doc),]  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #42 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def _free(version: CabalSpecVersion, s: str) -> Doc:  #46 (line in Coconut source)
    if version >= CabalSpecV3_0():  #47 (line in Coconut source)
        return _coconut_tail_call_of(showFreeTextV3)(s)  #47 (line in Coconut source)
    return _coconut_tail_call_of(showFreeText)(s)  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_free)  #46 (line in Coconut source)


if TYPE_CHECKING:  #50 (line in Coconut source)
    @_coconut_tco  #50 (line in Coconut source)
    def _pretty(version: CabalSpecVersion, grammar: FieldGrammar[T.Any], value: T.Any) -> _coconut.typing.Sequence[AnyPrettyField[Unit]]:  #50 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, _Record, '_Record', 3)  # type: _coconut_matched_fields  #56 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, _Monoidal, '_Monoidal', 2)  # type: _coconut_matched_fields  #61 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, _Unique, '_Unique', 2)  # type: _coconut_matched_fields  #64 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, _Boolean, '_Boolean', 2)  # type: _coconut_matched_fields  #67 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, _Optional, '_Optional', 2)  # type: _coconut_matched_fields  #70 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, _OptionalDef, '_OptionalDef', 3)  # type: _coconut_matched_fields  #73 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, _FreeText, '_FreeText', 1)  # type: _coconut_matched_fields  #76 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, _FreeTextDef, '_FreeTextDef', 2)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, _Prefixed, '_Prefixed', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, _Known, '_Known', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, _Hidden, '_Hidden', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, _Constant, '_Constant', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
        if _coconut.isinstance(grammar, _Record):  #56 (line in Coconut source)
            parts = _coconut.data_fields_tuple(_coconut.fields_of(_Record)(grammar))[2]  #56 (line in Coconut source)
            return [field  #57 (line in Coconut source)
                for name, part in parts  #58 (line in Coconut source)
                for field in _pretty(version, part, getattr(value, name))]  #59 (line in Coconut source)
        if _coconut.isinstance(grammar, _Monoidal):  #61 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(_Monoidal)(grammar))[0]  #61 (line in Coconut source)
            _coconut_case_codec_0 = _coconut.data_fields_tuple(_coconut.fields_of(_Monoidal)(grammar))[1]  #61 (line in Coconut source)
            return (_field(_coconut_case_name_0, _coconut_case_codec_0.printer(version, value)))  #62 (line in Coconut source)
        if _coconut.isinstance(grammar, _Unique):  #64 (line in Coconut source)
            _coconut_case_name_1 = _coconut.data_fields_tuple(_coconut.fields_of(_Unique)(grammar))[0]  #64 (line in Coconut source)
            _coconut_case_codec_1 = _coconut.data_fields_tuple(_coconut.fields_of(_Unique)(grammar))[1]  #64 (line in Coconut source)
            return (_field(_coconut_case_name_1, _coconut_case_codec_1.printer(version, value)))  #65 (line in Coconut source)
        if _coconut.isinstance(grammar, _Boolean):  #67 (line in Coconut source)
            _coconut_case_name_2 = _coconut.data_fields_tuple(_coconut.fields_of(_Boolean)(grammar))[0]  #67 (line in Coconut source)
            _coconut_case_default_0 = _coconut.data_fields_tuple(_coconut.fields_of(_Boolean)(grammar))[1]  #67 (line in Coconut source)
            return ([] if value == _coconut_case_default_0 else _field(_coconut_case_name_2, text(show(value))))  #68 (line in Coconut source)
        if _coconut.isinstance(grammar, _Optional):  #70 (line in Coconut source)
            _coconut_case_name_3 = _coconut.data_fields_tuple(_coconut.fields_of(_Optional)(grammar))[0]  #70 (line in Coconut source)
            _coconut_case_codec_2 = _coconut.data_fields_tuple(_coconut.fields_of(_Optional)(grammar))[1]  #70 (line in Coconut source)
            return (maybe([], lambda x: _field(_coconut_case_name_3, _coconut_case_codec_2.printer(version, x)), value))  #71 (line in Coconut source)
        if _coconut.isinstance(grammar, _OptionalDef):  #73 (line in Coconut source)
            _coconut_case_name_4 = _coconut.data_fields_tuple(_coconut.fields_of(_OptionalDef)(grammar))[0]  #73 (line in Coconut source)
            _coconut_case_codec_3 = _coconut.data_fields_tuple(_coconut.fields_of(_OptionalDef)(grammar))[1]  #73 (line in Coconut source)
            _coconut_case_default_1 = _coconut.data_fields_tuple(_coconut.fields_of(_OptionalDef)(grammar))[2]  #73 (line in Coconut source)
            return ([] if value == _coconut_case_default_1 else _field(_coconut_case_name_4, _coconut_case_codec_3.printer(version, value)))  #74 (line in Coconut source)
        if _coconut.isinstance(grammar, _FreeText):  #76 (line in Coconut source)
            _coconut_case_name_5 = _coconut.data_fields_tuple(_coconut.fields_of(_FreeText)(grammar))[0]  #76 (line in Coconut source)
            return (maybe([], lambda s: _field(_coconut_case_name_5, _free(version, s)), value))  #77 (line in Coconut source)
        if _coconut.isinstance(grammar, _FreeTextDef):  #79 (line in Coconut source)
            _coconut_case_name_6 = _coconut.data_fields_tuple(_coconut.fields_of(_FreeTextDef)(grammar))[0]  #79 (line in Coconut source)
            return _field(_coconut_case_name_6, _free(version, value))  #79 (line in Coconut source)
        if _coconut.isinstance(grammar, _Prefixed):  #80 (line in Coconut source)
            return [PrettyField((), name, vcat(map(text, s.split("\n")))) for name, s in value]  #81 (line in Coconut source)
        if _coconut.isinstance(grammar, _Known):  #83 (line in Coconut source)
            return []  #83 (line in Coconut source)
        if _coconut.isinstance(grammar, _Hidden):  #84 (line in Coconut source)
            return []  #84 (line in Coconut source)
        if _coconut.isinstance(grammar, _Constant):  #85 (line in Coconut source)
            return []  #85 (line in Coconut source)
        return (  #86 (line in Coconut source)
            _pretty(version, T.cast(T.Any, grammar).grammar, value))  #87 (line in Coconut source)


else:  #50 (line in Coconut source)
    @_coconut_tco  #50 (line in Coconut source)
    @_coconut_match_params('0 version, grammar, value', {"version": 'CabalSpecVersion', "grammar": 'FieldGrammar[T.Any]', "value": 'T.Any', "return": '_coconut.typing.Sequence[AnyPrettyField[Unit]]'})  #50 (line in Coconut source)
    def _pretty(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #50 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #50 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #50 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #50 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #50 (line in Coconut source)
        if not _coconut_match_check_0:  #56 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("version" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("value" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                _coconut_match_set_name_version = _coconut_match_args[0]  #56 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #56 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("value")  #56 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, _Record if TYPE_CHECKING or _coconut_type(_Record) is _coconut_type else _coconut_checkable(_Record)):  #56 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, _Record, '_Record', 3)  # type: _coconut_matched_fields  #56 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_1  #56 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #56 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_2[2]  #56 (line in Coconut source)
                        if not _coconut_match_kwargs:  #56 (line in Coconut source)
                            _coconut_match_check_0 = True  #56 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #56 (line in Coconut source)
                        _coconut_match_check_0 = None  #56 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, _Record, '_Record', 3, ())  #56 (line in Coconut source)
            if _coconut_match_check_0:  #56 (line in Coconut source)
                version = _coconut_match_set_name_version  #56 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #56 (line in Coconut source)
                value = _coconut_match_set_name_value  #56 (line in Coconut source)

                return [field  #57 (line in Coconut source)
                    for name, part in parts  #58 (line in Coconut source)
                    for field in _pretty(version, part, getattr(value, name))]  #59 (line in Coconut source)

        if not _coconut_match_check_0:  #61 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #61 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("version" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("value" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                _coconut_match_set_name_version = _coconut_match_args[0]  #61 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #61 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("value")  #61 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, _Monoidal if TYPE_CHECKING or _coconut_type(_Monoidal) is _coconut_type else _coconut_checkable(_Monoidal)):  #61 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_3, _Monoidal, '_Monoidal', 2)  # type: _coconut_matched_fields  #61 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_4  #61 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #61 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_5[0]  #61 (line in Coconut source)
                        _coconut_match_set_name_codec = _coconut_match_temp_5[1]  #61 (line in Coconut source)
                        if not _coconut_match_kwargs:  #61 (line in Coconut source)
                            _coconut_match_check_0 = True  #61 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #61 (line in Coconut source)
                        _coconut_match_check_0 = None  #61 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, _Monoidal, '_Monoidal', 2, ())  #61 (line in Coconut source)
            if _coconut_match_check_0:  #61 (line in Coconut source)
                version = _coconut_match_set_name_version  #61 (line in Coconut source)
                name = _coconut_match_set_name_name  #61 (line in Coconut source)
                codec = _coconut_match_set_name_codec  #61 (line in Coconut source)
                value = _coconut_match_set_name_value  #61 (line in Coconut source)

                return _coconut_tail_call_of(_field)(name, codec.printer(version, value))  #62 (line in Coconut source)

        if not _coconut_match_check_0:  #64 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #64 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("version" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("value" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                _coconut_match_set_name_version = _coconut_match_args[0]  #64 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #64 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("value")  #64 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, _Unique if TYPE_CHECKING or _coconut_type(_Unique) is _coconut_type else _coconut_checkable(_Unique)):  #64 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, _Unique, '_Unique', 2)  # type: _coconut_matched_fields  #64 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_7  #64 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #64 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_8[0]  #64 (line in Coconut source)
                        _coconut_match_set_name_codec = _coconut_match_temp_8[1]  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_0 = True  #64 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #64 (line in Coconut source)
                        _coconut_match_check_0 = None  #64 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, _Unique, '_Unique', 2, ())  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)
                version = _coconut_match_set_name_version  #64 (line in Coconut source)
                name = _coconut_match_set_name_name  #64 (line in Coconut source)
                codec = _coconut_match_set_name_codec  #64 (line in Coconut source)
                value = _coconut_match_set_name_value  #64 (line in Coconut source)

                return _coconut_tail_call_of(_field)(name, codec.printer(version, value))  #65 (line in Coconut source)

        if not _coconut_match_check_0:  #67 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #67 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("value" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #67 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("value")  #67 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, _Boolean if TYPE_CHECKING or _coconut_type(_Boolean) is _coconut_type else _coconut_checkable(_Boolean)):  #67 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_9, _Boolean, '_Boolean', 2)  # type: _coconut_matched_fields  #67 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_10  #67 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #67 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_11[0]  #67 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_11[1]  #67 (line in Coconut source)
                        if not _coconut_match_kwargs:  #67 (line in Coconut source)
                            _coconut_match_check_0 = True  #67 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #67 (line in Coconut source)
                        _coconut_match_check_0 = None  #67 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, _Boolean, '_Boolean', 2, ())  #67 (line in Coconut source)
            if _coconut_match_check_0:  #67 (line in Coconut source)
                name = _coconut_match_set_name_name  #67 (line in Coconut source)
                default = _coconut_match_set_name_default  #67 (line in Coconut source)
                value = _coconut_match_set_name_value  #67 (line in Coconut source)

                if value == default:  #68 (line in Coconut source)
                    return []  #68 (line in Coconut source)
                return _coconut_tail_call_of(_field)(name, text(show(value)))  #68 (line in Coconut source)

        if not _coconut_match_check_0:  #70 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #70 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("version" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("value" in _coconut_match_kwargs)):  #70 (line in Coconut source)
                _coconut_match_set_name_version = _coconut_match_args[0]  #70 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #70 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("value")  #70 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, _Optional if TYPE_CHECKING or _coconut_type(_Optional) is _coconut_type else _coconut_checkable(_Optional)):  #70 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, _Optional, '_Optional', 2)  # type: _coconut_matched_fields  #70 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_13  #70 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #70 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_14[0]  #70 (line in Coconut source)
                        _coconut_match_set_name_codec = _coconut_match_temp_14[1]  #70 (line in Coconut source)
                        if not _coconut_match_kwargs:  #70 (line in Coconut source)
                            _coconut_match_check_0 = True  #70 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #70 (line in Coconut source)
                        _coconut_match_check_0 = None  #70 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, _Optional, '_Optional', 2, ())  #70 (line in Coconut source)
            if _coconut_match_check_0:  #70 (line in Coconut source)
                version = _coconut_match_set_name_version  #70 (line in Coconut source)
                name = _coconut_match_set_name_name  #70 (line in Coconut source)
                codec = _coconut_match_set_name_codec  #70 (line in Coconut source)
                value = _coconut_match_set_name_value  #70 (line in Coconut source)

                return _coconut_tail_call_of(maybe)([], lambda x: _field(name, codec.printer(version, x)), value)  #71 (line in Coconut source)

        if not _coconut_match_check_0:  #73 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #73 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("version" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("value" in _coconut_match_kwargs)):  #73 (line in Coconut source)
                _coconut_match_set_name_version = _coconut_match_args[0]  #73 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1]  #73 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("value")  #73 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, _OptionalDef if TYPE_CHECKING or _coconut_type(_OptionalDef) is _coconut_type else _coconut_checkable(_OptionalDef)):  #73 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_15, _OptionalDef, '_OptionalDef', 3)  # type: _coconut_matched_fields  #73 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_16  #73 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #73 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_17[0]  #73 (line in Coconut source)
                        _coconut_match_set_name_codec = _coconut_match_temp_17[1]  #73 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_17[2]  #73 (line in Coconut source)
                        if not _coconut_match_kwargs:  #73 (line in Coconut source)
                            _coconut_match_check_0 = True  #73 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #73 (line in Coconut source)
                        _coconut_match_check_0 = None  #73 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_15, _OptionalDef, '_OptionalDef', 3, ())  #73 (line in Coconut source)
            if _coconut_match_check_0:  #73 (line in Coconut source)
                version = _coconut_match_set_name_version  #73 (line in Coconut source)
                name = _coconut_match_set_name_name  #73 (line in Coconut source)
                codec = _coconut_match_set_name_codec  #73 (line in Coconut source)
                default = _coconut_match_set_name_default  #73 (line in Coconut source)
                value = _coconut_match_set_name_value  #73 (line in Coconut source)

                if value == default:  #74 (line in Coconut source)
                    return []  #74 (line in Coconut source)
                return _coconut_tail_call_of(_field)(name, codec.printer(version, value))  #74 (line in Coconut source)

        if not _coconut_match_check_0:  #76 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("version" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("value" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                _coconut_match_set_name_version = _coconut_match_args[0]  #76 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #76 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("value")  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, _FreeText if TYPE_CHECKING or _coconut_type(_FreeText) is _coconut_type else _coconut_checkable(_FreeText)):  #76 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, _FreeText, '_FreeText', 1)  # type: _coconut_matched_fields  #76 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_19  #76 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #76 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_20[0]  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_0 = True  #76 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #76 (line in Coconut source)
                        _coconut_match_check_0 = None  #76 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_18, _FreeText, '_FreeText', 1, ())  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)
                version = _coconut_match_set_name_version  #76 (line in Coconut source)
                name = _coconut_match_set_name_name  #76 (line in Coconut source)
                value = _coconut_match_set_name_value  #76 (line in Coconut source)

                return _coconut_tail_call_of(maybe)([], lambda s: _field(name, _free(version, s)), value)  #77 (line in Coconut source)

        if not _coconut_match_check_0:  #79 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #79 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("version" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("value" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                _coconut_match_set_name_version = _coconut_match_args[0]  #79 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #79 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("value")  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, _FreeTextDef if TYPE_CHECKING or _coconut_type(_FreeTextDef) is _coconut_type else _coconut_checkable(_FreeTextDef)):  #79 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, _FreeTextDef, '_FreeTextDef', 2)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_22  #79 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #79 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_23[0]  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_0 = True  #79 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #79 (line in Coconut source)
                        _coconut_match_check_0 = None  #79 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_21, _FreeTextDef, '_FreeTextDef', 2, ())  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)
                version = _coconut_match_set_name_version  #79 (line in Coconut source)
                name = _coconut_match_set_name_name  #79 (line in Coconut source)
                value = _coconut_match_set_name_value  #79 (line in Coconut source)

                return _coconut_tail_call_of(_field)(name, _free(version, value))  #79 (line in Coconut source)

        if not _coconut_match_check_0:  #80 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #80 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("value" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #80 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("value")  #80 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, _Prefixed if TYPE_CHECKING or _coconut_type(_Prefixed) is _coconut_type else _coconut_checkable(_Prefixed)):  #80 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_24, _Prefixed, '_Prefixed', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_25  #80 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #80 (line in Coconut source)
                        if not _coconut_match_kwargs:  #80 (line in Coconut source)
                            _coconut_match_check_0 = True  #80 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #80 (line in Coconut source)
                        _coconut_match_check_0 = None  #80 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_24, _Prefixed, '_Prefixed', 1, ())  #80 (line in Coconut source)
            if _coconut_match_check_0:  #80 (line in Coconut source)
                value = _coconut_match_set_name_value  #80 (line in Coconut source)

                return [PrettyField((), name, vcat(map(text, s.split("\n")))) for name, s in value]  #81 (line in Coconut source)

        if not _coconut_match_check_0:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #83 (line in Coconut source)
            if _coconut_match_args_len == 3:  #83 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #83 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, _Known if TYPE_CHECKING or _coconut_type(_Known) is _coconut_type else _coconut_checkable(_Known)):  #83 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, _Known, '_Known', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_0 = True  #83 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #83 (line in Coconut source)
                        _coconut_match_check_0 = None  #83 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_27, _Known, '_Known', 1, ())  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)

                return []  #83 (line in Coconut source)

        if not _coconut_match_check_0:  #84 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #84 (line in Coconut source)
            if _coconut_match_args_len == 3:  #84 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1]  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, _Hidden if TYPE_CHECKING or _coconut_type(_Hidden) is _coconut_type else _coconut_checkable(_Hidden)):  #84 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, _Hidden, '_Hidden', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_0 = True  #84 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #84 (line in Coconut source)
                        _coconut_match_check_0 = None  #84 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_29, _Hidden, '_Hidden', 1, ())  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)

                return []  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #85 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #85 (line in Coconut source)
            if _coconut_match_args_len == 3:  #85 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1]  #85 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, _Constant if TYPE_CHECKING or _coconut_type(_Constant) is _coconut_type else _coconut_checkable(_Constant)):  #85 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, _Constant, '_Constant', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_0 = True  #85 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #85 (line in Coconut source)
                        _coconut_match_check_0 = None  #85 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_31, _Constant, '_Constant', 1, ())  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)

                return []  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #86 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("version" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("grammar" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("value" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("version")  #86 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("grammar")  #86 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("value")  #86 (line in Coconut source)
                _coconut_match_set_name_version = _coconut_match_temp_33  #86 (line in Coconut source)
                _coconut_match_set_name_grammar = _coconut_match_temp_34  #86 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_35  #86 (line in Coconut source)
                if not _coconut_match_kwargs:  #86 (line in Coconut source)
                    _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                version = _coconut_match_set_name_version  #86 (line in Coconut source)
                grammar = _coconut_match_set_name_grammar  #86 (line in Coconut source)
                value = _coconut_match_set_name_value  #86 (line in Coconut source)

                return _coconut_tail_call_of(_pretty)(version, T.cast(T.Any, grammar).grammar, value)  #87 (line in Coconut source)



        if not _coconut_match_check_0:  #50 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pretty', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #50 (line in Coconut source)




__all__ = [  #91 (line in Coconut source)
    "prettyFieldGrammar",]  #92 (line in Coconut source)
