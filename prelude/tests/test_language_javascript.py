#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5c26b047

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_language_javascript.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Language.JavaScript: Haskell's own examples, except for a few that
aren't JavaScript or change what a program does, and more.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

from prelude.base.io import unIO  #10 (line in Coconut source)
from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Language.JavaScript.Parser")  # NOQA (much of it is tested)  #12 (line in Coconut source)
from prelude.Language.JavaScript.Parser import *  # NOQA (much of it is tested)  #12 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (much of it is tested)  #12 (line in Coconut source)
from prelude.Language.JavaScript.Parser import Grammar7  #13 (line in Coconut source)
from prelude.Language.JavaScript.Parser.Lexer import alexTestTokeniser  #14 (line in Coconut source)
from prelude.Language.JavaScript.Parser.Token import DecimalToken  #15 (line in Coconut source)
from prelude.Language.JavaScript.Parser.Token import HexIntegerToken  #15 (line in Coconut source)
from prelude.Language.JavaScript.Parser.Token import IdentifierToken  #15 (line in Coconut source)
from prelude.Language.JavaScript.Parser.Token import OctalToken  #15 (line in Coconut source)
from prelude.Language.JavaScript.Parser.Token import StringToken  #15 (line in Coconut source)
from prelude.Language.JavaScript.Parser.Token import Token  #15 (line in Coconut source)
from prelude.Language.JavaScript.Process.Minify import minifyJS  #18 (line in Coconut source)
from prelude.tests import javascript_examples as examples  #19 (line in Coconut source)
from prelude.tests.helpers import raised  #20 (line in Coconut source)


@_coconut_tco  #23 (line in Coconut source)
def _module(source: str) -> Either[str, JSAST]:  #23 (line in Coconut source)
    return _coconut_tail_call_of(parseModule)(source, "src")  #23 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_module)  #23 (line in Coconut source)


def _tree(  #26 (line in Coconut source)
    source: str,  #27 (line in Coconut source)
    parser: _coconut.typing.Callable[[str], Either[str, JSAST]]=Grammar7.parseProgram  #28 (line in Coconut source)
    ) -> JSAST:  #29 (line in Coconut source)
    return T.cast(T.Any, parser(source)).x  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tree)  #26 (line in Coconut source)


@_coconut_tco  #33 (line in Coconut source)
def _short(  #33 (line in Coconut source)
    source: str,  #34 (line in Coconut source)
    parser: _coconut.typing.Callable[[str], Either[str, JSAST]]=Grammar7.parseProgram  #35 (line in Coconut source)
    ) -> str:  #36 (line in Coconut source)
    return _coconut_tail_call_of(renderToString)(minifyJS(_tree(source, parser)))  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_short)  #33 (line in Coconut source)


@pytest.mark.parametrize("parser, cases", [  #40 (line in Coconut source)
    (Grammar7.parseExpression, examples.EXPRESSIONS),  #41 (line in Coconut source)
    (Grammar7.parseStatement, examples.STATEMENTS),  #42 (line in Coconut source)
    (Grammar7.parseLiteral, examples.LITERALS),  #43 (line in Coconut source)
    (Grammar7.parseProgram, examples.PROGRAMS),  #44 (line in Coconut source)
    (_module, examples.MODULES)])  #45 (line in Coconut source)
def test_parse(parser, cases):  #47 (line in Coconut source)
    assert [showStrippedMaybe(parser(s)) for s, _ in cases] == [  #48 (line in Coconut source)
        tree for _, tree in cases]  #49 (line in Coconut source)



if TYPE_CHECKING:  #53 (line in Coconut source)
    def _shown(token: Token) -> str:  #53 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, StringToken, 'StringToken', 3)  # type: _coconut_matched_fields  #55 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, IdentifierToken, 'IdentifierToken', 3)  # type: _coconut_matched_fields  #56 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, DecimalToken, 'DecimalToken', 3)  # type: _coconut_matched_fields  #57 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, OctalToken, 'OctalToken', 3)  # type: _coconut_matched_fields  #58 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, HexIntegerToken, 'HexIntegerToken', 3)  # type: _coconut_matched_fields  #59 (line in Coconut source)
        if _coconut.isinstance(token, StringToken):  #55 (line in Coconut source)
            _coconut_case_text_0 = _coconut.data_fields_tuple(_coconut.fields_of(StringToken)(token))[1]  #55 (line in Coconut source)
            return f"StringToken {_coconut_case_text_0}"  #55 (line in Coconut source)
        if _coconut.isinstance(token, IdentifierToken):  #56 (line in Coconut source)
            _coconut_case_text_1 = _coconut.data_fields_tuple(_coconut.fields_of(IdentifierToken)(token))[1]  #56 (line in Coconut source)
            return f"IdentifierToken '{_coconut_case_text_1}'"  #56 (line in Coconut source)
        if _coconut.isinstance(token, DecimalToken):  #57 (line in Coconut source)
            _coconut_case_text_2 = _coconut.data_fields_tuple(_coconut.fields_of(DecimalToken)(token))[1]  #57 (line in Coconut source)
            return f"DecimalToken {_coconut_case_text_2}"  #57 (line in Coconut source)
        if _coconut.isinstance(token, OctalToken):  #58 (line in Coconut source)
            _coconut_case_text_3 = _coconut.data_fields_tuple(_coconut.fields_of(OctalToken)(token))[1]  #58 (line in Coconut source)
            return f"OctalToken {_coconut_case_text_3}"  #58 (line in Coconut source)
        if _coconut.isinstance(token, HexIntegerToken):  #59 (line in Coconut source)
            _coconut_case_text_4 = _coconut.data_fields_tuple(_coconut.fields_of(HexIntegerToken)(token))[1]  #59 (line in Coconut source)
            return f"HexIntegerToken {_coconut_case_text_4}"  #59 (line in Coconut source)
        return type(token).__name__  #60 (line in Coconut source)


else:  #53 (line in Coconut source)
    @_coconut_match_params('0 token', {"token": 'Token', "return": 'str'})  #53 (line in Coconut source)
    def _shown(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #53 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #53 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #53 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #53 (line in Coconut source)
        if not _coconut_match_check_0:  #55 (line in Coconut source)
            if _coconut_match_args_len == 1:  #55 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #55 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, StringToken if TYPE_CHECKING or _coconut_type(StringToken) is _coconut_type else _coconut_checkable(StringToken)):  #55 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, StringToken, 'StringToken', 3)  # type: _coconut_matched_fields  #55 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #55 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_1[1]  #55 (line in Coconut source)
                        if not _coconut_match_kwargs:  #55 (line in Coconut source)
                            _coconut_match_check_0 = True  #55 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #55 (line in Coconut source)
                        _coconut_match_check_0 = None  #55 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, StringToken, 'StringToken', 3, ())  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)
                text = _coconut_match_set_name_text  #55 (line in Coconut source)

                return f"StringToken {text}"  #55 (line in Coconut source)

        if not _coconut_match_check_0:  #56 (line in Coconut source)
            if _coconut_match_args_len == 1:  #56 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #56 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, IdentifierToken if TYPE_CHECKING or _coconut_type(IdentifierToken) is _coconut_type else _coconut_checkable(IdentifierToken)):  #56 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, IdentifierToken, 'IdentifierToken', 3)  # type: _coconut_matched_fields  #56 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #56 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_3[1]  #56 (line in Coconut source)
                        if not _coconut_match_kwargs:  #56 (line in Coconut source)
                            _coconut_match_check_0 = True  #56 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #56 (line in Coconut source)
                        _coconut_match_check_0 = None  #56 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, IdentifierToken, 'IdentifierToken', 3, ())  #56 (line in Coconut source)
            if _coconut_match_check_0:  #56 (line in Coconut source)
                text = _coconut_match_set_name_text  #56 (line in Coconut source)

                return f"IdentifierToken '{text}'"  #56 (line in Coconut source)

        if not _coconut_match_check_0:  #57 (line in Coconut source)
            if _coconut_match_args_len == 1:  #57 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #57 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, DecimalToken if TYPE_CHECKING or _coconut_type(DecimalToken) is _coconut_type else _coconut_checkable(DecimalToken)):  #57 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, DecimalToken, 'DecimalToken', 3)  # type: _coconut_matched_fields  #57 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #57 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_5[1]  #57 (line in Coconut source)
                        if not _coconut_match_kwargs:  #57 (line in Coconut source)
                            _coconut_match_check_0 = True  #57 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #57 (line in Coconut source)
                        _coconut_match_check_0 = None  #57 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, DecimalToken, 'DecimalToken', 3, ())  #57 (line in Coconut source)
            if _coconut_match_check_0:  #57 (line in Coconut source)
                text = _coconut_match_set_name_text  #57 (line in Coconut source)

                return f"DecimalToken {text}"  #57 (line in Coconut source)

        if not _coconut_match_check_0:  #58 (line in Coconut source)
            if _coconut_match_args_len == 1:  #58 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #58 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, OctalToken if TYPE_CHECKING or _coconut_type(OctalToken) is _coconut_type else _coconut_checkable(OctalToken)):  #58 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, OctalToken, 'OctalToken', 3)  # type: _coconut_matched_fields  #58 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #58 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_7[1]  #58 (line in Coconut source)
                        if not _coconut_match_kwargs:  #58 (line in Coconut source)
                            _coconut_match_check_0 = True  #58 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #58 (line in Coconut source)
                        _coconut_match_check_0 = None  #58 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, OctalToken, 'OctalToken', 3, ())  #58 (line in Coconut source)
            if _coconut_match_check_0:  #58 (line in Coconut source)
                text = _coconut_match_set_name_text  #58 (line in Coconut source)

                return f"OctalToken {text}"  #58 (line in Coconut source)

        if not _coconut_match_check_0:  #59 (line in Coconut source)
            if _coconut_match_args_len == 1:  #59 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #59 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, HexIntegerToken if TYPE_CHECKING or _coconut_type(HexIntegerToken) is _coconut_type else _coconut_checkable(HexIntegerToken)):  #59 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, HexIntegerToken, 'HexIntegerToken', 3)  # type: _coconut_matched_fields  #59 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #59 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_9[1]  #59 (line in Coconut source)
                        if not _coconut_match_kwargs:  #59 (line in Coconut source)
                            _coconut_match_check_0 = True  #59 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #59 (line in Coconut source)
                        _coconut_match_check_0 = None  #59 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, HexIntegerToken, 'HexIntegerToken', 3, ())  #59 (line in Coconut source)
            if _coconut_match_check_0:  #59 (line in Coconut source)
                text = _coconut_match_set_name_text  #59 (line in Coconut source)

                return f"HexIntegerToken {text}"  #59 (line in Coconut source)

        if not _coconut_match_check_0:  #60 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #60 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_10  #60 (line in Coconut source)
                if not _coconut_match_kwargs:  #60 (line in Coconut source)
                    _coconut_match_check_0 = True  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)
                token = _coconut_match_set_name_token  #60 (line in Coconut source)

                return type(token).__name__  #60 (line in Coconut source)



        if not _coconut_match_check_0:  #53 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #53 (line in Coconut source)




def test_tokens():  #63 (line in Coconut source)
    assert [  #64 (line in Coconut source)
        f"[{','.join([_shown(t) for t in T.cast(T.Any, alexTestTokeniser(s)).x])}]"  #65 (line in Coconut source)
        for s, _ in examples.TOKENS  #66 (line in Coconut source)
        ] == [tokens for _, tokens in examples.TOKENS]  #67 (line in Coconut source)
    assert alexTestTokeniser("a\n @") == Left("lexical error @ line 2 and column 2")  #68 (line in Coconut source)



@pytest.mark.parametrize("parser, cases", [  #71 (line in Coconut source)
    (Grammar7.parseExpression, examples.SHORT_EXPRESSIONS),  #72 (line in Coconut source)
    (Grammar7.parseStatement, examples.SHORT_STATEMENTS),  #73 (line in Coconut source)
    (Grammar7.parseProgram, examples.SHORT_PROGRAMS),  #74 (line in Coconut source)
    (_module, examples.SHORT_MODULES)])  #75 (line in Coconut source)
def test_minify(parser, cases):  #77 (line in Coconut source)
    assert [_short(s, parser) for s, _ in cases] == [short for _, short in cases]  #78 (line in Coconut source)



@pytest.mark.parametrize("parser, sources", [  #81 (line in Coconut source)
    (readJs, examples.EXACT_PROGRAMS), (readJsModule, examples.EXACT_MODULES)])  #82 (line in Coconut source)
def test_exact(parser, sources):  #84 (line in Coconut source)
    assert [renderToString(parser(s)) for s in sources] == sources  #85 (line in Coconut source)


#: Programs, and what's short for them, where more has to stay than in
#: Haskell's minifier.

_KEPT = [  #90 (line in Coconut source)
    ("a + +b", "a+ +b"),  #91 (line in Coconut source)
    ("a + ++b", "a+ ++b"),  #92 (line in Coconut source)
    ("a - -b", "a- -b"),  #93 (line in Coconut source)
    ("a - +b", "a-+b"),  #94 (line in Coconut source)
    ("- -a", "- -a"),  #95 (line in Coconut source)
    ("a / /b/", "a/ /b/"),  #96 (line in Coconut source)
    ("a < ! --b", "a< !--b"),  #97 (line in Coconut source)
    ("typeof (a)", "typeof(a)"),  #98 (line in Coconut source)
    ("1 .x", "1 .x"),  #99 (line in Coconut source)
    ("1.5 . x", "1.5.x"),  #100 (line in Coconut source)
    ("f = x => { g(x) }", "f=x=>{g(x)}"),  #101 (line in Coconut source)
    ("if (a) { let b = 1 }", "if(a){let b=1}"),  #102 (line in Coconut source)
    ("{ const a = 1; f(a) } const a = 2", "{const a=1;f(a)};const a=2"),  #103 (line in Coconut source)
    ("if (a) { if (b) c } else d", "if(a){if(b)c}else d"),  #104 (line in Coconut source)
    ("if (a) while (b) if (c) d; else e; else f", "if(a){while(b)if(c){d}else e}else f"),  #105 (line in Coconut source)
    ("'a\"' + \"b'\\\"\"", "'a\"b\\'\"'"),  #106 (line in Coconut source)
    ("a = b\n(c)\nd", "a=b(c);d"),  #107 (line in Coconut source)
    ("a\n++\nb", "a;++b"),  #108 (line in Coconut source)
    ("var a = 1; var b; let c; let d", "var a=1,b;let c;let d")]  #109 (line in Coconut source)


def test_minify_keeps():  #113 (line in Coconut source)
    assert [_short(s) for s, _ in _KEPT] == [short for _, short in _KEPT]  #114 (line in Coconut source)
    assert _short("import {a} from 'a'\nlet b = a\nexport {b}", _module) == (  #115 (line in Coconut source)
        "import{a}from'a';let b=a;export{b}")  #116 (line in Coconut source)


#: Braces, slashes, and keywords that are one thing or another.

_MEANT = [  #121 (line in Coconut source)
    ("{} /a/g", "JSAstProgram [JSStatementBlock [],JSRegEx '/a/g']"),  #122 (line in Coconut source)
    ("a = {} / b", (  #123 (line in Coconut source)
        "JSAstProgram [JSOpAssign ('=',JSIdentifier 'a',JSExpressionBinary"  #124 (line in Coconut source)
        + " ('/',JSObjectLiteral [],JSIdentifier 'b'))]")),  #125 (line in Coconut source)
    ("if (a) /b/", "JSAstProgram [JSIf (JSIdentifier 'a') (JSRegEx '/b/')]"),  #127 (line in Coconut source)
    ("(a) / b", (  #128 (line in Coconut source)
        "JSAstProgram [JSExpressionBinary ('/',JSExpressionParen (JSIdentifier 'a'),JSIdentifier 'b')]")),  #129 (line in Coconut source)
    ("a.if", "JSAstProgram [JSMemberDot (JSIdentifier 'a',JSIdentifier 'if')]"),  #131 (line in Coconut source)
    ("of(async)", (  #132 (line in Coconut source)
        "JSAstProgram [JSMethodCall (JSIdentifier 'of',JSArguments (JSIdentifier 'async'))]"))]  #133 (line in Coconut source)


def test_meanings():  #138 (line in Coconut source)
    assert [showStripped(readJs(s)) for s, _ in _MEANT] == [tree for _, tree in _MEANT]  #139 (line in Coconut source)
    assert renderToString(readJs("`a${ {b: `${1}`} }c`")) == "`a${ {b: `${1}`} }c`"  #140 (line in Coconut source)
    assert _short("`a${ { b : `${ 1 }` } } c`") == "`a${{b:`${1}`}} c`"  #141 (line in Coconut source)



def test_annotations():  #144 (line in Coconut source)
    assert readJs("a /* b */ ;\n") == JSAstProgram(  #145 (line in Coconut source)
        [JSExpressionStatement(  #146 (line in Coconut source)
            JSIdentifier(JSAnnot(TokenPn(0, 1, 1), []), "a"),  #147 (line in Coconut source)
            JSSemi(JSAnnot(TokenPn(10, 1, 11), [  #148 (line in Coconut source)
                WhiteSpace(TokenPn(1, 1, 2), " "), CommentA(TokenPn(2, 1, 3), "/* b */"),  #149 (line in Coconut source)
                WhiteSpace(TokenPn(9, 1, 10), " ")]))),],  #150 (line in Coconut source)
        JSAnnot(tokenPosnEmpty, [WhiteSpace(TokenPn(11, 1, 12), "\n"),]))  #153 (line in Coconut source)



def test_problems():  #157 (line in Coconut source)
    assert parse("a\n)", "src") == Left(  #158 (line in Coconut source)
        "RightParenToken {tokenSpan = TokenPn 2 2 1, tokenComment = [WhiteSpace (TokenPn 1 1 2) \"\\n\"]}")  #159 (line in Coconut source)
    assert parse("a = 'b", "src") == Left("lexical error @ line 1 and column 7")  #161 (line in Coconut source)
    assert (isinstance)(parse("1 => 2", "src"), Left)  #162 (line in Coconut source)
    assert "RightParenToken" in str(raised(lambda: readJs("a)")))  #163 (line in Coconut source)



def test_long():  #166 (line in Coconut source)
    """What's long, rather than deep, needn't fit the stack."""  #167 (line in Coconut source)
    sources = [  #168 (line in Coconut source)
        "+".join([f"a{i}" for i in range(2000)]),  #169 (line in Coconut source)
        ",".join(["a",] * 2000),  #170 (line in Coconut source)
        f"f({','.join(['1',] * 3000)})",  #171 (line in Coconut source)
        ";".join(["a",] * 3000)]  #172 (line in Coconut source)
    trees = [_tree(s) for s in sources]  #174 (line in Coconut source)
    assert [renderToString(t) for t in trees] == sources  #175 (line in Coconut source)
    assert [renderToString(minifyJS(t)) for t in trees] == sources  #176 (line in Coconut source)



def test_files(tmp_path):  #179 (line in Coconut source)
    path = tmp_path / "unicode.js"  #180 (line in Coconut source)
    path.write_bytes("àáâãäå = 1;\r\n".encode("utf-8"))  #181 (line in Coconut source)
    tree = unIO(parseFileUtf8(str(path)))  #182 (line in Coconut source)
    assert showStripped(tree) == (  #183 (line in Coconut source)
        "JSAstProgram [JSOpAssign ('=',JSIdentifier 'àáâãäå',JSDecimal '1'),JSSemicolon]")  #184 (line in Coconut source)
    assert renderToString(tree) == "àáâãäå = 1;\r\n"  #186 (line in Coconut source)
    assert unIO(parseFile(str(path))) == tree  #187 (line in Coconut source)
