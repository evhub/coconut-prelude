#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3fd286f1

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Text/Megaparsec/Debug.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Megaparsec.Debug: seeing what a parser does. dbg("name", p) is p, but
each time it runs, it prints to stderr the input that it was given, what it
matched, and its result or error (with COK, CERR, EOK, or EERR for whether
it consumed input, and whether it succeeded).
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.show import show  #10 (line in Coconut source)
from prelude.Debug.Trace import trace  #11 (line in Coconut source)
from prelude.Text.Megaparsec import Parsec  #12 (line in Coconut source)
from prelude.Text.Megaparsec import parseErrorPretty  #12 (line in Coconut source)
from prelude.Text.Megaparsec import showErrorItem  #12 (line in Coconut source)
from prelude.Text.Megaparsec import showTokens  #12 (line in Coconut source)
from prelude.Text.Megaparsec import _watch  #13 (line in Coconut source)
from prelude.Text.Megaparsec import _Ok  #13 (line in Coconut source)
from prelude.Text.Megaparsec import _Failed  #13 (line in Coconut source)
from prelude.Text.Megaparsec import _St  #13 (line in Coconut source)
from prelude.Text.Megaparsec import _Reply  #13 (line in Coconut source)
from prelude.Text.Megaparsec import _chunk  #13 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #16 (line in Coconut source)

@_coconut_tco  #19 (line in Coconut source)
def dbg(name: str, p: Parsec[_coconut_typevar_A_0]) -> Parsec[_coconut_typevar_A_0]:  #16 (line in Coconut source)
    """
    dbg :: (MonadParsecDbg e s m, Show a) => String -> m a -> m a
    """  #19 (line in Coconut source)
    return _coconut_tail_call_of(_watch)(_coconut_partial(_report, name, show), p)  #20 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dbg)  #16 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #23 (line in Coconut source)

@_coconut_tco  #27 (line in Coconut source)
def dbg_(name: str, p: Parsec[_coconut_typevar_A_1]) -> Parsec[_coconut_typevar_A_1]:  #23 (line in Coconut source)
    """
    dbg' :: MonadParsecDbg e s m => String -> m a -> m a
    -- doesn't show the result
    """  #27 (line in Coconut source)
    return _coconut_tail_call_of(_watch)(_coconut_partial(_report, name, const("NOT SHOWN")), p)  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dbg_)  #23 (line in Coconut source)


@_coconut_tco  #31 (line in Coconut source)
def _report(  #31 (line in Coconut source)
    name: str,  #32 (line in Coconut source)
    show_value: _coconut.typing.Callable[[T.Any], str],  #33 (line in Coconut source)
    st: _St,  #34 (line in Coconut source)
    start: int,  #35 (line in Coconut source)
    reply: _Reply) -> None:  #36 (line in Coconut source)
    _coconut_where_length_0 = reply.index + reply.state.shift - (start + st.shift)  #39 (line in Coconut source)
    _coconut_where_given_0 = _show_stream(_chunk(st.inp, start, start + 40))  #40 (line in Coconut source)
    _coconut_where_matched_0 = _show_stream(_chunk(st.inp, start, start + _coconut_where_length_0))  #41 (line in Coconut source)
    _coconut_where_lines_0 = f"IN: {_coconut_where_given_0}\n{_describe(show_value, _coconut_where_matched_0, reply)}".split("\n")  #42 (line in Coconut source)


    return _coconut_tail_call_of(trace)("".join([f"{name}> {line}\n" for line in _coconut_where_lines_0]), None)  #38 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report)  #31 (line in Coconut source)


if TYPE_CHECKING:  #45 (line in Coconut source)
    def _describe(show_value: _coconut.typing.Callable[[T.Any], str], matched: str, reply: _Reply) -> str:  #45 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #45 (line in Coconut source)
            if _coconut.isinstance(reply, _coconut.unhandled_data_type(_Ok, 5)[0] or _Ok) or _coconut.isinstance(reply, _coconut.unhandled_data_type(_Failed, 4)[0] or _Failed):  #45 (line in Coconut source)
                pass  #45 (line in Coconut source)
            else:  #45 (line in Coconut source)
                _coconut.match_must_be_total(reply)  #45 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, _Ok, '_Ok', 5)  # type: _coconut_matched_fields  #47 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, _Failed, '_Failed', 4)  # type: _coconut_matched_fields  #51 (line in Coconut source)
        if _coconut.isinstance(reply, _Ok):  #47 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(_Ok)(reply))[0]  #47 (line in Coconut source)
            hints = _coconut.data_fields_tuple(_coconut.fields_of(_Ok)(reply))[3]  #47 (line in Coconut source)
            _coconut_case_consumed_0 = _coconut.data_fields_tuple(_coconut.fields_of(_Ok)(reply))[4]  #47 (line in Coconut source)
            return (f"MATCH ({'COK' if _coconut_case_consumed_0 else 'EOK'}): {matched}\nVALUE: {show_value(x)}\n"  #48 (line in Coconut source)
                + f"HINTS: [{','.join(sorted(map(showErrorItem, hints)))}]")  #49 (line in Coconut source)
        if _coconut.isinstance(reply, _Failed):  #51 (line in Coconut source)
            err = _coconut.data_fields_tuple(_coconut.fields_of(_Failed)(reply))[0]  #51 (line in Coconut source)
            _coconut_case_consumed_1 = _coconut.data_fields_tuple(_coconut.fields_of(_Failed)(reply))[3]  #51 (line in Coconut source)
            return f"MATCH ({'CERR' if _coconut_case_consumed_1 else 'EERR'}): {matched}\nERROR:\n{parseErrorPretty(err)[:-1]}"  #52 (line in Coconut source)


        raise _coconut.NotImplementedError  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    @_coconut_match_params('3 show_value, matched, reply', {"show_value": '_coconut.typing.Callable[[T.Any], str]', "matched": 'str', "reply": '_Reply', "return": 'str'})  #45 (line in Coconut source)
    def _describe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #45 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #45 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #45 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #45 (line in Coconut source)
        if not _coconut_match_check_0:  #47 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("show_value" not in _coconut_match_kwargs) and ("matched" not in _coconut_match_kwargs):  #47 (line in Coconut source)
                _coconut_match_set_name_show_value = _coconut_match_args[0]  #47 (line in Coconut source)
                _coconut_match_set_name_matched = _coconut_match_args[1]  #47 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #47 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, _Ok if TYPE_CHECKING or _coconut_type(_Ok) is _coconut_type else _coconut_checkable(_Ok)):  #47 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, _Ok, '_Ok', 5)  # type: _coconut_matched_fields  #47 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #47 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #47 (line in Coconut source)
                        _coconut_match_set_name_hints = _coconut_match_temp_1[3]  #47 (line in Coconut source)
                        _coconut_match_set_name_consumed = _coconut_match_temp_1[4]  #47 (line in Coconut source)
                        if not _coconut_match_kwargs:  #47 (line in Coconut source)
                            _coconut_match_check_0 = True  #47 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #47 (line in Coconut source)
                        _coconut_match_check_0 = None  #47 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, _Ok, '_Ok', 5, ())  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)
                show_value = _coconut_match_set_name_show_value  #47 (line in Coconut source)
                matched = _coconut_match_set_name_matched  #47 (line in Coconut source)
                x = _coconut_match_set_name_x  #47 (line in Coconut source)
                hints = _coconut_match_set_name_hints  #47 (line in Coconut source)
                consumed = _coconut_match_set_name_consumed  #47 (line in Coconut source)

                return (f"MATCH ({'COK' if consumed else 'EOK'}): {matched}\nVALUE: {show_value(x)}\n"  #48 (line in Coconut source)
                    + f"HINTS: [{','.join(sorted(map(showErrorItem, hints)))}]")  #49 (line in Coconut source)

        if not _coconut_match_check_0:  #51 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("matched" not in _coconut_match_kwargs):  #51 (line in Coconut source)
                _coconut_match_set_name_matched = _coconut_match_args[1]  #51 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2]  #51 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, _Failed if TYPE_CHECKING or _coconut_type(_Failed) is _coconut_type else _coconut_checkable(_Failed)):  #51 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, _Failed, '_Failed', 4)  # type: _coconut_matched_fields  #51 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #51 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_3[0]  #51 (line in Coconut source)
                        _coconut_match_set_name_consumed = _coconut_match_temp_3[3]  #51 (line in Coconut source)
                        if not _coconut_match_kwargs:  #51 (line in Coconut source)
                            _coconut_match_check_0 = True  #51 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #51 (line in Coconut source)
                        _coconut_match_check_0 = None  #51 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, _Failed, '_Failed', 4, ())  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
                matched = _coconut_match_set_name_matched  #51 (line in Coconut source)
                err = _coconut_match_set_name_err  #51 (line in Coconut source)
                consumed = _coconut_match_set_name_consumed  #51 (line in Coconut source)

                return f"MATCH ({'CERR' if consumed else 'EERR'}): {matched}\nERROR:\n{parseErrorPretty(err)[:-1]}"  #52 (line in Coconut source)



        if not _coconut_match_check_0:  #45 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _describe', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #45 (line in Coconut source)




def _show_stream(toks: T.Any) -> str:  #55 (line in Coconut source)
    _coconut_where_shown_0 = showTokens(toks)  #62 (line in Coconut source)


    return ("<EMPTY>"  #56 (line in Coconut source)
        if not len(toks)  #57 (line in Coconut source)
        else  #58 (line in Coconut source)
        _coconut_where_shown_0 if len(_coconut_where_shown_0) <= 40  #59 (line in Coconut source)
        else _coconut_where_shown_0[:40] + " <…>")  #60 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_stream)  #55 (line in Coconut source)


__all__ = [  #65 (line in Coconut source)
    "dbg",  #66 (line in Coconut source)
    "dbg_"]  #67 (line in Coconut source)
