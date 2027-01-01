#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x17b1967c

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Yesod/Form/I18n/Russian.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Form.I18n.Russian: what forms say, in Russian.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



from prelude.Yesod.Form.Types import FormMessage  #5 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgBoolNo  #5 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgBoolYes  #5 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgCsrfWarning  #5 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgDelete  #5 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgInputNotFound  #5 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgInvalidBool  #5 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgInvalidDatetimeFormat  #5 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgInvalidDay  #5 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgInvalidEmail  #5 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgInvalidEntry  #5 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgInvalidHexColorFormat  #5 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgInvalidHour  #5 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgInvalidInteger  #5 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgInvalidMinute  #5 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgInvalidNumber  #5 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgInvalidSecond  #5 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgInvalidTimeFormat  #5 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgInvalidUrl  #5 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgSelectNone  #5 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgValueRequired  #5 (line in Coconut source)


if TYPE_CHECKING:  #30 (line in Coconut source)
    def russianFormMessage(message: FormMessage) -> str:  #30 (line in Coconut source)
        """
    russianFormMessage :: FormMessage -> Text
    """  #30 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #30 (line in Coconut source)
            if _coconut.isinstance(message, _coconut.unhandled_data_type(MsgInvalidInteger, 1)[0] or MsgInvalidInteger) or _coconut.isinstance(message, _coconut.unhandled_data_type(MsgInvalidNumber, 1)[0] or MsgInvalidNumber) or _coconut.isinstance(message, _coconut.unhandled_data_type(MsgInvalidEntry, 1)[0] or MsgInvalidEntry) or _coconut.isinstance(message, _coconut.unhandled_data_type(MsgInvalidTimeFormat, 0)[0] or MsgInvalidTimeFormat) or _coconut.isinstance(message, _coconut.unhandled_data_type(MsgInvalidDay, 0)[0] or MsgInvalidDay) or _coconut.isinstance(message, _coconut.unhandled_data_type(MsgInvalidUrl, 1)[0] or MsgInvalidUrl) or _coconut.isinstance(message, _coconut.unhandled_data_type(MsgInvalidEmail, 1)[0] or MsgInvalidEmail) or _coconut.isinstance(message, _coconut.unhandled_data_type(MsgInvalidHour, 1)[0] or MsgInvalidHour) or _coconut.isinstance(message, _coconut.unhandled_data_type(MsgInvalidMinute, 1)[0] or MsgInvalidMinute) or _coconut.isinstance(message, _coconut.unhandled_data_type(MsgInvalidSecond, 1)[0] or MsgInvalidSecond) or _coconut.isinstance(message, _coconut.unhandled_data_type(MsgCsrfWarning, 0)[0] or MsgCsrfWarning) or _coconut.isinstance(message, _coconut.unhandled_data_type(MsgValueRequired, 0)[0] or MsgValueRequired) or _coconut.isinstance(message, _coconut.unhandled_data_type(MsgInputNotFound, 1)[0] or MsgInputNotFound) or _coconut.isinstance(message, _coconut.unhandled_data_type(MsgSelectNone, 0)[0] or MsgSelectNone) or _coconut.isinstance(message, _coconut.unhandled_data_type(MsgInvalidBool, 1)[0] or MsgInvalidBool) or _coconut.isinstance(message, _coconut.unhandled_data_type(MsgBoolYes, 0)[0] or MsgBoolYes) or _coconut.isinstance(message, _coconut.unhandled_data_type(MsgBoolNo, 0)[0] or MsgBoolNo) or _coconut.isinstance(message, _coconut.unhandled_data_type(MsgDelete, 0)[0] or MsgDelete) or _coconut.isinstance(message, _coconut.unhandled_data_type(MsgInvalidHexColorFormat, 1)[0] or MsgInvalidHexColorFormat) or _coconut.isinstance(message, _coconut.unhandled_data_type(MsgInvalidDatetimeFormat, 1)[0] or MsgInvalidDatetimeFormat):  #30 (line in Coconut source)
                pass  #30 (line in Coconut source)
            else:  #30 (line in Coconut source)
                _coconut.match_must_be_total(message)  #30 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, MsgInvalidInteger, 'MsgInvalidInteger', 1)  # type: _coconut_matched_fields  #35 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, MsgInvalidNumber, 'MsgInvalidNumber', 1)  # type: _coconut_matched_fields  #36 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, MsgInvalidEntry, 'MsgInvalidEntry', 1)  # type: _coconut_matched_fields  #37 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, MsgInvalidTimeFormat, 'MsgInvalidTimeFormat', 0)  # type: _coconut_matched_fields  #38 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, MsgInvalidDay, 'MsgInvalidDay', 0)  # type: _coconut_matched_fields  #39 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, MsgInvalidUrl, 'MsgInvalidUrl', 1)  # type: _coconut_matched_fields  #40 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, MsgInvalidEmail, 'MsgInvalidEmail', 1)  # type: _coconut_matched_fields  #41 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, MsgInvalidHour, 'MsgInvalidHour', 1)  # type: _coconut_matched_fields  #42 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, MsgInvalidMinute, 'MsgInvalidMinute', 1)  # type: _coconut_matched_fields  #43 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, MsgInvalidSecond, 'MsgInvalidSecond', 1)  # type: _coconut_matched_fields  #44 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, MsgCsrfWarning, 'MsgCsrfWarning', 0)  # type: _coconut_matched_fields  #45 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, MsgValueRequired, 'MsgValueRequired', 0)  # type: _coconut_matched_fields  #48 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, MsgInputNotFound, 'MsgInputNotFound', 1)  # type: _coconut_matched_fields  #49 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, MsgSelectNone, 'MsgSelectNone', 0)  # type: _coconut_matched_fields  #50 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, MsgInvalidBool, 'MsgInvalidBool', 1)  # type: _coconut_matched_fields  #51 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, MsgBoolYes, 'MsgBoolYes', 0)  # type: _coconut_matched_fields  #52 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, MsgBoolNo, 'MsgBoolNo', 0)  # type: _coconut_matched_fields  #53 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, MsgDelete, 'MsgDelete', 0)  # type: _coconut_matched_fields  #54 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, MsgInvalidHexColorFormat, 'MsgInvalidHexColorFormat', 1)  # type: _coconut_matched_fields  #55 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, MsgInvalidDatetimeFormat, 'MsgInvalidDatetimeFormat', 1)  # type: _coconut_matched_fields  #58 (line in Coconut source)
        if _coconut.isinstance(message, MsgInvalidInteger):  #35 (line in Coconut source)
            _coconut_case_t_0 = _coconut.data_fields_tuple(_coconut.fields_of(MsgInvalidInteger)(message))[0]  #35 (line in Coconut source)
            return f"Неверно записано целое число: {_coconut_case_t_0}"  #35 (line in Coconut source)
        if _coconut.isinstance(message, MsgInvalidNumber):  #36 (line in Coconut source)
            _coconut_case_t_1 = _coconut.data_fields_tuple(_coconut.fields_of(MsgInvalidNumber)(message))[0]  #36 (line in Coconut source)
            return f"Неверный формат числа: {_coconut_case_t_1}"  #36 (line in Coconut source)
        if _coconut.isinstance(message, MsgInvalidEntry):  #37 (line in Coconut source)
            _coconut_case_t_2 = _coconut.data_fields_tuple(_coconut.fields_of(MsgInvalidEntry)(message))[0]  #37 (line in Coconut source)
            return f"Неверный выбор: {_coconut_case_t_2}"  #37 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(MsgInvalidTimeFormat, _coconut.typing.cast(MsgInvalidTimeFormat, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #38 (line in Coconut source)
        if _coconut.is_instance(message, _coconut_case_instance_0):  #38 (line in Coconut source)
            return "Неверно указано время, используйте формат ЧЧ:ММ[:СС]"  #38 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(MsgInvalidDay, _coconut.typing.cast(MsgInvalidDay, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #39 (line in Coconut source)
        if _coconut.is_instance(message, _coconut_case_instance_1):  #39 (line in Coconut source)
            return "Неверно указана дата, используйте формат ГГГГ-ММ-ДД"  #39 (line in Coconut source)
        if _coconut.isinstance(message, MsgInvalidUrl):  #40 (line in Coconut source)
            _coconut_case_t_3 = _coconut.data_fields_tuple(_coconut.fields_of(MsgInvalidUrl)(message))[0]  #40 (line in Coconut source)
            return f"Неверно указан URL адрес: {_coconut_case_t_3}"  #40 (line in Coconut source)
        if _coconut.isinstance(message, MsgInvalidEmail):  #41 (line in Coconut source)
            _coconut_case_t_4 = _coconut.data_fields_tuple(_coconut.fields_of(MsgInvalidEmail)(message))[0]  #41 (line in Coconut source)
            return f"Неверно указана электронная почта: {_coconut_case_t_4}"  #41 (line in Coconut source)
        if _coconut.isinstance(message, MsgInvalidHour):  #42 (line in Coconut source)
            _coconut_case_t_5 = _coconut.data_fields_tuple(_coconut.fields_of(MsgInvalidHour)(message))[0]  #42 (line in Coconut source)
            return f"Неверно указан час: {_coconut_case_t_5}"  #42 (line in Coconut source)
        if _coconut.isinstance(message, MsgInvalidMinute):  #43 (line in Coconut source)
            _coconut_case_t_6 = _coconut.data_fields_tuple(_coconut.fields_of(MsgInvalidMinute)(message))[0]  #43 (line in Coconut source)
            return f"Неверно указаны минуты: {_coconut_case_t_6}"  #43 (line in Coconut source)
        if _coconut.isinstance(message, MsgInvalidSecond):  #44 (line in Coconut source)
            _coconut_case_t_7 = _coconut.data_fields_tuple(_coconut.fields_of(MsgInvalidSecond)(message))[0]  #44 (line in Coconut source)
            return f"Неверно указаны секунды: {_coconut_case_t_7}"  #44 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(MsgCsrfWarning, _coconut.typing.cast(MsgCsrfWarning, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #45 (line in Coconut source)
        if _coconut.is_instance(message, _coconut_case_instance_2):  #47 (line in Coconut source)
            return "Для защиты от межсайтовой подделки запросов (CSRF), пожалуйста, подтвердите отправку данных формы."  #47 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(MsgValueRequired, _coconut.typing.cast(MsgValueRequired, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #48 (line in Coconut source)
        if _coconut.is_instance(message, _coconut_case_instance_3):  #48 (line in Coconut source)
            return "Обязательно к заполнению"  #48 (line in Coconut source)
        if _coconut.isinstance(message, MsgInputNotFound):  #49 (line in Coconut source)
            _coconut_case_t_8 = _coconut.data_fields_tuple(_coconut.fields_of(MsgInputNotFound)(message))[0]  #49 (line in Coconut source)
            return f"Поле не найдено: {_coconut_case_t_8}"  #49 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(MsgSelectNone, _coconut.typing.cast(MsgSelectNone, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #50 (line in Coconut source)
        if _coconut.is_instance(message, _coconut_case_instance_4):  #50 (line in Coconut source)
            return "<Не выбрано>"  #50 (line in Coconut source)
        if _coconut.isinstance(message, MsgInvalidBool):  #51 (line in Coconut source)
            _coconut_case_t_9 = _coconut.data_fields_tuple(_coconut.fields_of(MsgInvalidBool)(message))[0]  #51 (line in Coconut source)
            return f"Неверное логическое значение: {_coconut_case_t_9}"  #51 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(MsgBoolYes, _coconut.typing.cast(MsgBoolYes, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #52 (line in Coconut source)
        if _coconut.is_instance(message, _coconut_case_instance_5):  #52 (line in Coconut source)
            return "Да"  #52 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(MsgBoolNo, _coconut.typing.cast(MsgBoolNo, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #53 (line in Coconut source)
        if _coconut.is_instance(message, _coconut_case_instance_6):  #53 (line in Coconut source)
            return "Нет"  #53 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(MsgDelete, _coconut.typing.cast(MsgDelete, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #54 (line in Coconut source)
        if _coconut.is_instance(message, _coconut_case_instance_7):  #54 (line in Coconut source)
            return "Удалить?"  #54 (line in Coconut source)
        if _coconut.isinstance(message, MsgInvalidHexColorFormat):  #56 (line in Coconut source)
            _coconut_case_t_10 = _coconut.data_fields_tuple(_coconut.fields_of(MsgInvalidHexColorFormat)(message))[0]  #56 (line in Coconut source)
            return f"Недопустимое значение цвета, должен быть в шестнадцатеричном формате #rrggbb: {_coconut_case_t_10}"  #57 (line in Coconut source)
        if _coconut.isinstance(message, MsgInvalidDatetimeFormat):  #59 (line in Coconut source)
            _coconut_case_t_11 = _coconut.data_fields_tuple(_coconut.fields_of(MsgInvalidDatetimeFormat)(message))[0]  #59 (line in Coconut source)
            return f"Недопустимое значение даты и времени. Должно быть в формате ГГГГ-ММ-ДД(T| )ЧЧ:ММ[:СС]: {_coconut_case_t_11}"  #60 (line in Coconut source)


        raise _coconut.NotImplementedError  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    @_coconut_match_params('1 message', {"message": 'FormMessage', "return": 'str'})  #30 (line in Coconut source)
    def russianFormMessage(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #30 (line in Coconut source)
        """
    russianFormMessage :: FormMessage -> Text
    """  #30 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #30 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #30 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #30 (line in Coconut source)
        if not _coconut_match_check_0:  #35 (line in Coconut source)
            if _coconut_match_args_len == 1:  #35 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #35 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, MsgInvalidInteger if TYPE_CHECKING or _coconut_type(MsgInvalidInteger) is _coconut_type else _coconut_checkable(MsgInvalidInteger)):  #35 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, MsgInvalidInteger, 'MsgInvalidInteger', 1)  # type: _coconut_matched_fields  #35 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #35 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_1[0]  #35 (line in Coconut source)
                        if not _coconut_match_kwargs:  #35 (line in Coconut source)
                            _coconut_match_check_0 = True  #35 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #35 (line in Coconut source)
                        _coconut_match_check_0 = None  #35 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, MsgInvalidInteger, 'MsgInvalidInteger', 1, ())  #35 (line in Coconut source)
            if _coconut_match_check_0:  #35 (line in Coconut source)
                t = _coconut_match_set_name_t  #35 (line in Coconut source)

                return f"Неверно записано целое число: {t}"  #35 (line in Coconut source)

        if not _coconut_match_check_0:  #36 (line in Coconut source)
            if _coconut_match_args_len == 1:  #36 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #36 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, MsgInvalidNumber if TYPE_CHECKING or _coconut_type(MsgInvalidNumber) is _coconut_type else _coconut_checkable(MsgInvalidNumber)):  #36 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, MsgInvalidNumber, 'MsgInvalidNumber', 1)  # type: _coconut_matched_fields  #36 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #36 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_3[0]  #36 (line in Coconut source)
                        if not _coconut_match_kwargs:  #36 (line in Coconut source)
                            _coconut_match_check_0 = True  #36 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #36 (line in Coconut source)
                        _coconut_match_check_0 = None  #36 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, MsgInvalidNumber, 'MsgInvalidNumber', 1, ())  #36 (line in Coconut source)
            if _coconut_match_check_0:  #36 (line in Coconut source)
                t = _coconut_match_set_name_t  #36 (line in Coconut source)

                return f"Неверный формат числа: {t}"  #36 (line in Coconut source)

        if not _coconut_match_check_0:  #37 (line in Coconut source)
            if _coconut_match_args_len == 1:  #37 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #37 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, MsgInvalidEntry if TYPE_CHECKING or _coconut_type(MsgInvalidEntry) is _coconut_type else _coconut_checkable(MsgInvalidEntry)):  #37 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, MsgInvalidEntry, 'MsgInvalidEntry', 1)  # type: _coconut_matched_fields  #37 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #37 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_5[0]  #37 (line in Coconut source)
                        if not _coconut_match_kwargs:  #37 (line in Coconut source)
                            _coconut_match_check_0 = True  #37 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #37 (line in Coconut source)
                        _coconut_match_check_0 = None  #37 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, MsgInvalidEntry, 'MsgInvalidEntry', 1, ())  #37 (line in Coconut source)
            if _coconut_match_check_0:  #37 (line in Coconut source)
                t = _coconut_match_set_name_t  #37 (line in Coconut source)

                return f"Неверный выбор: {t}"  #37 (line in Coconut source)

        if not _coconut_match_check_0:  #38 (line in Coconut source)
            if _coconut_match_args_len == 1:  #38 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #38 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, MsgInvalidTimeFormat if TYPE_CHECKING or _coconut_type(MsgInvalidTimeFormat) is _coconut_type else _coconut_checkable(MsgInvalidTimeFormat)):  #38 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, MsgInvalidTimeFormat, 'MsgInvalidTimeFormat', 0)  # type: _coconut_matched_fields  #38 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #38 (line in Coconut source)
                        if not _coconut_match_kwargs:  #38 (line in Coconut source)
                            _coconut_match_check_0 = True  #38 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #38 (line in Coconut source)
                        _coconut_match_check_0 = None  #38 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, MsgInvalidTimeFormat, 'MsgInvalidTimeFormat', 0, ())  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)

                return "Неверно указано время, используйте формат ЧЧ:ММ[:СС]"  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            if _coconut_match_args_len == 1:  #39 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #39 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, MsgInvalidDay if TYPE_CHECKING or _coconut_type(MsgInvalidDay) is _coconut_type else _coconut_checkable(MsgInvalidDay)):  #39 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, MsgInvalidDay, 'MsgInvalidDay', 0)  # type: _coconut_matched_fields  #39 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #39 (line in Coconut source)
                        if not _coconut_match_kwargs:  #39 (line in Coconut source)
                            _coconut_match_check_0 = True  #39 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #39 (line in Coconut source)
                        _coconut_match_check_0 = None  #39 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, MsgInvalidDay, 'MsgInvalidDay', 0, ())  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)

                return "Неверно указана дата, используйте формат ГГГГ-ММ-ДД"  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            if _coconut_match_args_len == 1:  #40 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #40 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, MsgInvalidUrl if TYPE_CHECKING or _coconut_type(MsgInvalidUrl) is _coconut_type else _coconut_checkable(MsgInvalidUrl)):  #40 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, MsgInvalidUrl, 'MsgInvalidUrl', 1)  # type: _coconut_matched_fields  #40 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #40 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_11[0]  #40 (line in Coconut source)
                        if not _coconut_match_kwargs:  #40 (line in Coconut source)
                            _coconut_match_check_0 = True  #40 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #40 (line in Coconut source)
                        _coconut_match_check_0 = None  #40 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, MsgInvalidUrl, 'MsgInvalidUrl', 1, ())  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                t = _coconut_match_set_name_t  #40 (line in Coconut source)

                return f"Неверно указан URL адрес: {t}"  #40 (line in Coconut source)

        if not _coconut_match_check_0:  #41 (line in Coconut source)
            if _coconut_match_args_len == 1:  #41 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #41 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, MsgInvalidEmail if TYPE_CHECKING or _coconut_type(MsgInvalidEmail) is _coconut_type else _coconut_checkable(MsgInvalidEmail)):  #41 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, MsgInvalidEmail, 'MsgInvalidEmail', 1)  # type: _coconut_matched_fields  #41 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #41 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_13[0]  #41 (line in Coconut source)
                        if not _coconut_match_kwargs:  #41 (line in Coconut source)
                            _coconut_match_check_0 = True  #41 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #41 (line in Coconut source)
                        _coconut_match_check_0 = None  #41 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, MsgInvalidEmail, 'MsgInvalidEmail', 1, ())  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                t = _coconut_match_set_name_t  #41 (line in Coconut source)

                return f"Неверно указана электронная почта: {t}"  #41 (line in Coconut source)

        if not _coconut_match_check_0:  #42 (line in Coconut source)
            if _coconut_match_args_len == 1:  #42 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #42 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, MsgInvalidHour if TYPE_CHECKING or _coconut_type(MsgInvalidHour) is _coconut_type else _coconut_checkable(MsgInvalidHour)):  #42 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, MsgInvalidHour, 'MsgInvalidHour', 1)  # type: _coconut_matched_fields  #42 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #42 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_15[0]  #42 (line in Coconut source)
                        if not _coconut_match_kwargs:  #42 (line in Coconut source)
                            _coconut_match_check_0 = True  #42 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #42 (line in Coconut source)
                        _coconut_match_check_0 = None  #42 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_14, MsgInvalidHour, 'MsgInvalidHour', 1, ())  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)
                t = _coconut_match_set_name_t  #42 (line in Coconut source)

                return f"Неверно указан час: {t}"  #42 (line in Coconut source)

        if not _coconut_match_check_0:  #43 (line in Coconut source)
            if _coconut_match_args_len == 1:  #43 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #43 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, MsgInvalidMinute if TYPE_CHECKING or _coconut_type(MsgInvalidMinute) is _coconut_type else _coconut_checkable(MsgInvalidMinute)):  #43 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, MsgInvalidMinute, 'MsgInvalidMinute', 1)  # type: _coconut_matched_fields  #43 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #43 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_17[0]  #43 (line in Coconut source)
                        if not _coconut_match_kwargs:  #43 (line in Coconut source)
                            _coconut_match_check_0 = True  #43 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #43 (line in Coconut source)
                        _coconut_match_check_0 = None  #43 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_16, MsgInvalidMinute, 'MsgInvalidMinute', 1, ())  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                t = _coconut_match_set_name_t  #43 (line in Coconut source)

                return f"Неверно указаны минуты: {t}"  #43 (line in Coconut source)

        if not _coconut_match_check_0:  #44 (line in Coconut source)
            if _coconut_match_args_len == 1:  #44 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #44 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, MsgInvalidSecond if TYPE_CHECKING or _coconut_type(MsgInvalidSecond) is _coconut_type else _coconut_checkable(MsgInvalidSecond)):  #44 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, MsgInvalidSecond, 'MsgInvalidSecond', 1)  # type: _coconut_matched_fields  #44 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #44 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_19[0]  #44 (line in Coconut source)
                        if not _coconut_match_kwargs:  #44 (line in Coconut source)
                            _coconut_match_check_0 = True  #44 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #44 (line in Coconut source)
                        _coconut_match_check_0 = None  #44 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_18, MsgInvalidSecond, 'MsgInvalidSecond', 1, ())  #44 (line in Coconut source)
            if _coconut_match_check_0:  #44 (line in Coconut source)
                t = _coconut_match_set_name_t  #44 (line in Coconut source)

                return f"Неверно указаны секунды: {t}"  #44 (line in Coconut source)

        if not _coconut_match_check_0:  #45 (line in Coconut source)
            if _coconut_match_args_len == 1:  #45 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #45 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, MsgCsrfWarning if TYPE_CHECKING or _coconut_type(  #45 (line in Coconut source)
                    MsgCsrfWarning) is _coconut_type else _coconut_checkable(MsgCsrfWarning)):  #46 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, MsgCsrfWarning, 'MsgCsrfWarning', 0)  # type: _coconut_matched_fields  #45 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #45 (line in Coconut source)
                        if not _coconut_match_kwargs:  #45 (line in Coconut source)
                            _coconut_match_check_0 = True  #45 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #45 (line in Coconut source)
                        _coconut_match_check_0 = None  #45 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_20, MsgCsrfWarning, 'MsgCsrfWarning', 0, ())  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)

                return "Для защиты от межсайтовой подделки запросов (CSRF), пожалуйста, подтвердите отправку данных формы."  #47 (line in Coconut source)

        if not _coconut_match_check_0:  #48 (line in Coconut source)
            if _coconut_match_args_len == 1:  #48 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #48 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, MsgValueRequired if TYPE_CHECKING or _coconut_type(MsgValueRequired) is _coconut_type else _coconut_checkable(MsgValueRequired)):  #48 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, MsgValueRequired, 'MsgValueRequired', 0)  # type: _coconut_matched_fields  #48 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #48 (line in Coconut source)
                        if not _coconut_match_kwargs:  #48 (line in Coconut source)
                            _coconut_match_check_0 = True  #48 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #48 (line in Coconut source)
                        _coconut_match_check_0 = None  #48 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_22, MsgValueRequired, 'MsgValueRequired', 0, ())  #48 (line in Coconut source)
            if _coconut_match_check_0:  #48 (line in Coconut source)

                return "Обязательно к заполнению"  #48 (line in Coconut source)

        if not _coconut_match_check_0:  #49 (line in Coconut source)
            if _coconut_match_args_len == 1:  #49 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #49 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, MsgInputNotFound if TYPE_CHECKING or _coconut_type(MsgInputNotFound) is _coconut_type else _coconut_checkable(MsgInputNotFound)):  #49 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, MsgInputNotFound, 'MsgInputNotFound', 1)  # type: _coconut_matched_fields  #49 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #49 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_25[0]  #49 (line in Coconut source)
                        if not _coconut_match_kwargs:  #49 (line in Coconut source)
                            _coconut_match_check_0 = True  #49 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #49 (line in Coconut source)
                        _coconut_match_check_0 = None  #49 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_24, MsgInputNotFound, 'MsgInputNotFound', 1, ())  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                t = _coconut_match_set_name_t  #49 (line in Coconut source)

                return f"Поле не найдено: {t}"  #49 (line in Coconut source)

        if not _coconut_match_check_0:  #50 (line in Coconut source)
            if _coconut_match_args_len == 1:  #50 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #50 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, MsgSelectNone if TYPE_CHECKING or _coconut_type(MsgSelectNone) is _coconut_type else _coconut_checkable(MsgSelectNone)):  #50 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, MsgSelectNone, 'MsgSelectNone', 0)  # type: _coconut_matched_fields  #50 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #50 (line in Coconut source)
                        if not _coconut_match_kwargs:  #50 (line in Coconut source)
                            _coconut_match_check_0 = True  #50 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #50 (line in Coconut source)
                        _coconut_match_check_0 = None  #50 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_26, MsgSelectNone, 'MsgSelectNone', 0, ())  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)

                return "<Не выбрано>"  #50 (line in Coconut source)

        if not _coconut_match_check_0:  #51 (line in Coconut source)
            if _coconut_match_args_len == 1:  #51 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #51 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, MsgInvalidBool if TYPE_CHECKING or _coconut_type(MsgInvalidBool) is _coconut_type else _coconut_checkable(MsgInvalidBool)):  #51 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, MsgInvalidBool, 'MsgInvalidBool', 1)  # type: _coconut_matched_fields  #51 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #51 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_29[0]  #51 (line in Coconut source)
                        if not _coconut_match_kwargs:  #51 (line in Coconut source)
                            _coconut_match_check_0 = True  #51 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #51 (line in Coconut source)
                        _coconut_match_check_0 = None  #51 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_28, MsgInvalidBool, 'MsgInvalidBool', 1, ())  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
                t = _coconut_match_set_name_t  #51 (line in Coconut source)

                return f"Неверное логическое значение: {t}"  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #52 (line in Coconut source)
            if _coconut_match_args_len == 1:  #52 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #52 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, MsgBoolYes if TYPE_CHECKING or _coconut_type(MsgBoolYes) is _coconut_type else _coconut_checkable(MsgBoolYes)):  #52 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, MsgBoolYes, 'MsgBoolYes', 0)  # type: _coconut_matched_fields  #52 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #52 (line in Coconut source)
                        if not _coconut_match_kwargs:  #52 (line in Coconut source)
                            _coconut_match_check_0 = True  #52 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #52 (line in Coconut source)
                        _coconut_match_check_0 = None  #52 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_30, MsgBoolYes, 'MsgBoolYes', 0, ())  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)

                return "Да"  #52 (line in Coconut source)

        if not _coconut_match_check_0:  #53 (line in Coconut source)
            if _coconut_match_args_len == 1:  #53 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #53 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, MsgBoolNo if TYPE_CHECKING or _coconut_type(MsgBoolNo) is _coconut_type else _coconut_checkable(MsgBoolNo)):  #53 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, MsgBoolNo, 'MsgBoolNo', 0)  # type: _coconut_matched_fields  #53 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #53 (line in Coconut source)
                        if not _coconut_match_kwargs:  #53 (line in Coconut source)
                            _coconut_match_check_0 = True  #53 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #53 (line in Coconut source)
                        _coconut_match_check_0 = None  #53 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_32, MsgBoolNo, 'MsgBoolNo', 0, ())  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)

                return "Нет"  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #54 (line in Coconut source)
            if _coconut_match_args_len == 1:  #54 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #54 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, MsgDelete if TYPE_CHECKING or _coconut_type(MsgDelete) is _coconut_type else _coconut_checkable(MsgDelete)):  #54 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, MsgDelete, 'MsgDelete', 0)  # type: _coconut_matched_fields  #54 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #54 (line in Coconut source)
                        if not _coconut_match_kwargs:  #54 (line in Coconut source)
                            _coconut_match_check_0 = True  #54 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #54 (line in Coconut source)
                        _coconut_match_check_0 = None  #54 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_34, MsgDelete, 'MsgDelete', 0, ())  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)

                return "Удалить?"  #54 (line in Coconut source)

        if not _coconut_match_check_0:  #55 (line in Coconut source)
            if _coconut_match_args_len == 1:  #55 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #55 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, MsgInvalidHexColorFormat if TYPE_CHECKING or _coconut_type(  #55 (line in Coconut source)
                    MsgInvalidHexColorFormat) is _coconut_type else _coconut_checkable(MsgInvalidHexColorFormat)):  #56 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, MsgInvalidHexColorFormat, 'MsgInvalidHexColorFormat', 1)  # type: _coconut_matched_fields  #55 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #55 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_37[0]  #55 (line in Coconut source)
                        if not _coconut_match_kwargs:  #55 (line in Coconut source)
                            _coconut_match_check_0 = True  #55 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #55 (line in Coconut source)
                        _coconut_match_check_0 = None  #55 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_36, MsgInvalidHexColorFormat, 'MsgInvalidHexColorFormat', 1, ())  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)
                t = _coconut_match_set_name_t  #55 (line in Coconut source)

                return f"Недопустимое значение цвета, должен быть в шестнадцатеричном формате #rrggbb: {t}"  #57 (line in Coconut source)

        if not _coconut_match_check_0:  #58 (line in Coconut source)
            if _coconut_match_args_len == 1:  #58 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #58 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, MsgInvalidDatetimeFormat if TYPE_CHECKING or _coconut_type(  #58 (line in Coconut source)
                    MsgInvalidDatetimeFormat) is _coconut_type else _coconut_checkable(MsgInvalidDatetimeFormat)):  #59 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, MsgInvalidDatetimeFormat, 'MsgInvalidDatetimeFormat', 1)  # type: _coconut_matched_fields  #58 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #58 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_39[0]  #58 (line in Coconut source)
                        if not _coconut_match_kwargs:  #58 (line in Coconut source)
                            _coconut_match_check_0 = True  #58 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #58 (line in Coconut source)
                        _coconut_match_check_0 = None  #58 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_38, MsgInvalidDatetimeFormat, 'MsgInvalidDatetimeFormat', 1, ())  #58 (line in Coconut source)
            if _coconut_match_check_0:  #58 (line in Coconut source)
                t = _coconut_match_set_name_t  #58 (line in Coconut source)

                return f"Недопустимое значение даты и времени. Должно быть в формате ГГГГ-ММ-ДД(T| )ЧЧ:ММ[:СС]: {t}"  #60 (line in Coconut source)



        if not _coconut_match_check_0:  #30 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def russianFormMessage', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #30 (line in Coconut source)




__all__ = ["russianFormMessage",]  #63 (line in Coconut source)
