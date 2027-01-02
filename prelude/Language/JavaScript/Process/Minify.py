#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6e2624c2

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Language/JavaScript/Process/Minify.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.JavaScript.Process.Minify: makes programs shorter, by leaving out
comments, space, and braces and semicolons that aren't needed:

    from prelude.Language.JavaScript.Parser import readJs, renderToString

    renderToString(minifyJS(readJs("if (x) { return 1 ; }")))  # "if(x)return 1"

Names aren't changed. Where Haskell's minifier gives programs that mean
something else, or nothing at all, this one doesn't: it keeps the spaces in
a + +b and 1 .x, the braces of a function such as x => { f(x) }, and those
around let, const, class, and function, and puts semicolons between the
statements of modules.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import re  #16 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)
from itertools import groupby  #18 (line in Coconut source)

from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Nothing  #20 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Language.JavaScript.Parser.AST")  # NOQA (most of it is used)  #21 (line in Coconut source)
from prelude.Language.JavaScript.Parser.AST import *  # NOQA (most of it is used)  #21 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (most of it is used)  #21 (line in Coconut source)
from prelude.Language.JavaScript.Parser.SrcLocation import tokenPosnEmpty  #22 (line in Coconut source)
from prelude.Language.JavaScript.Parser.Token import WhiteSpace  #23 (line in Coconut source)
from prelude.Language.JavaScript.Parser.Render import sourceOf  #24 (line in Coconut source)


_EMPTY = JSNoAnnot()  #27 (line in Coconut source)
_SPACE = JSAnnot(tokenPosnEmpty, [WhiteSpace(tokenPosnEmpty, " "),])  #28 (line in Coconut source)
#: A space that even what never needs one after a word gets, such as a /regex/.
_NEEDED = JSAnnot(tokenPosnEmpty, [WhiteSpace(tokenPosnEmpty, " "),])  #30 (line in Coconut source)
_NEW_LINE = JSAnnot(tokenPosnEmpty, [WhiteSpace(tokenPosnEmpty, "\n"),])  #31 (line in Coconut source)

_SEMI = JSSemi(_EMPTY)  #33 (line in Coconut source)
_NO_SEMI = JSSemiAuto()  #34 (line in Coconut source)


if TYPE_CHECKING:  #37 (line in Coconut source)
    @_coconut_tco  #37 (line in Coconut source)
    def minifyJS(tree: JSAST) -> JSAST:  #37 (line in Coconut source)
        """
    minifyJS :: JSAST -> JSAST
    """  #37 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #37 (line in Coconut source)
            if _coconut.isinstance(tree, _coconut.unhandled_data_type(JSAstProgram, 2)[0] or JSAstProgram) or _coconut.isinstance(tree, _coconut.unhandled_data_type(JSAstModule, 2)[0] or JSAstModule) or _coconut.isinstance(tree, _coconut.unhandled_data_type(JSAstStatement, 2)[0] or JSAstStatement) or _coconut.isinstance(tree, _coconut.unhandled_data_type(JSAstExpression, 2)[0] or JSAstExpression) or _coconut.isinstance(tree, _coconut.unhandled_data_type(JSAstLiteral, 2)[0] or JSAstLiteral):  #37 (line in Coconut source)
                pass  #37 (line in Coconut source)
            else:  #37 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #37 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, JSAstProgram, 'JSAstProgram', 2)  # type: _coconut_matched_fields  #42 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, JSAstModule, 'JSAstModule', 2)  # type: _coconut_matched_fields  #43 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, JSAstStatement, 'JSAstStatement', 2)  # type: _coconut_matched_fields  #44 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, JSStatementBlock, 'JSStatementBlock', 4)  # type: _coconut_matched_fields  #44 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, JSAstStatement, 'JSAstStatement', 2)  # type: _coconut_matched_fields  #47 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, JSAstExpression, 'JSAstExpression', 2)  # type: _coconut_matched_fields  #50 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, JSAstLiteral, 'JSAstLiteral', 2)  # type: _coconut_matched_fields  #51 (line in Coconut source)
        if _coconut.isinstance(tree, JSAstProgram):  #42 (line in Coconut source)
            stmts = _coconut.data_fields_tuple(_coconut.fields_of(JSAstProgram)(tree))[0]  #42 (line in Coconut source)
            return JSAstProgram(_statements(_NO_SEMI, stmts), _EMPTY)  #42 (line in Coconut source)
        if _coconut.isinstance(tree, JSAstModule):  #43 (line in Coconut source)
            items = _coconut.data_fields_tuple(_coconut.fields_of(JSAstModule)(tree))[0]  #43 (line in Coconut source)
            return JSAstModule(_module(items), _EMPTY)  #43 (line in Coconut source)
        if _coconut.isinstance(tree, JSAstStatement) and _coconut.bool():  #44 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(JSAstStatement)(tree))[0]  #44 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, JSStatementBlock)  #44 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(JSStatementBlock)(_coconut_case_item_0))[1]  #44 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #44 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 1  #44 (line in Coconut source)
            _coconut_case_stmt_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #44 (line in Coconut source)
            return minifyJS(  #44 (line in Coconut source)
                JSAstStatement(_coconut_case_stmt_0, _EMPTY))  #45 (line in Coconut source)
        if _coconut.isinstance(tree, JSAstStatement):  #47 (line in Coconut source)
            _coconut_case_stmt_1 = _coconut_sentinel  #47 (line in Coconut source)
            return JSAstStatement(  #47 (line in Coconut source)
                _statement(_EMPTY, _NO_SEMI, _coconut_case_stmt_1), _EMPTY)  #48 (line in Coconut source)
        if _coconut.isinstance(tree, JSAstExpression):  #50 (line in Coconut source)
            _coconut_case_e_0 = _coconut_sentinel  #50 (line in Coconut source)
            return JSAstExpression(_fix(_EMPTY, _coconut_case_e_0), _EMPTY)  #50 (line in Coconut source)
        if _coconut.isinstance(tree, JSAstLiteral):  #51 (line in Coconut source)
            _coconut_case_e_1 = _coconut_sentinel  #51 (line in Coconut source)
            return JSAstLiteral(_fix(_EMPTY, _coconut_case_e_1), _EMPTY)  #51 (line in Coconut source)


        #: What's before each field's first token: what's before the whole thing (^),
        #: a space (_), or nothing (-). What isn't here has only its first field after
        #: what's before it, and nothing before the rest.
        raise _coconut.NotImplementedError  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    @_coconut_tco  #37 (line in Coconut source)
    @_coconut_match_params('1 tree', {"tree": 'JSAST', "return": 'JSAST'})  #37 (line in Coconut source)
    def minifyJS(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #37 (line in Coconut source)
        """
    minifyJS :: JSAST -> JSAST
    """  #37 (line in Coconut source)
        while True:  #37 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #37 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #37 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #37 (line in Coconut source)
            if not TYPE_CHECKING:  #37 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_sentinel  #37 (line in Coconut source)
            if not _coconut_match_check_0:  #42 (line in Coconut source)
                if _coconut_match_args_len == 1:  #42 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #42 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, JSAstProgram if TYPE_CHECKING or _coconut_type(JSAstProgram) is _coconut_type else _coconut_checkable(JSAstProgram)):  #42 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, JSAstProgram, 'JSAstProgram', 2)  # type: _coconut_matched_fields  #42 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #42 (line in Coconut source)
                            _coconut_match_set_name_stmts = _coconut_match_temp_2[0]  #42 (line in Coconut source)
                            if not _coconut_match_kwargs:  #42 (line in Coconut source)
                                _coconut_match_check_0 = True  #42 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #42 (line in Coconut source)
                            _coconut_match_check_0 = None  #42 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_1, JSAstProgram, 'JSAstProgram', 2, ())  #42 (line in Coconut source)
                if _coconut_match_check_0:  #42 (line in Coconut source)
                    stmts = _coconut_match_set_name_stmts  #42 (line in Coconut source)

                    return _coconut_tail_call_of(JSAstProgram)(_statements(_NO_SEMI, stmts), _EMPTY)  #42 (line in Coconut source)

            if not _coconut_match_check_0:  #43 (line in Coconut source)
                if _coconut_match_args_len == 1:  #43 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #43 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, JSAstModule if TYPE_CHECKING or _coconut_type(JSAstModule) is _coconut_type else _coconut_checkable(JSAstModule)):  #43 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, JSAstModule, 'JSAstModule', 2)  # type: _coconut_matched_fields  #43 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #43 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_4[0]  #43 (line in Coconut source)
                            if not _coconut_match_kwargs:  #43 (line in Coconut source)
                                _coconut_match_check_0 = True  #43 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #43 (line in Coconut source)
                            _coconut_match_check_0 = None  #43 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_3, JSAstModule, 'JSAstModule', 2, ())  #43 (line in Coconut source)
                if _coconut_match_check_0:  #43 (line in Coconut source)
                    items = _coconut_match_set_name_items  #43 (line in Coconut source)

                    return _coconut_tail_call_of(JSAstModule)(_module(items), _EMPTY)  #43 (line in Coconut source)

            if not _coconut_match_check_0:  #44 (line in Coconut source)
                if not TYPE_CHECKING:  #44 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], JSAstStatement if TYPE_CHECKING or _coconut_type(JSAstStatement) is _coconut_type else _coconut_checkable(JSAstStatement))) if _coconut_match_args_len == 1 else False  #44 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #44 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #44 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[0]  #44 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_5, JSAstStatement if TYPE_CHECKING or _coconut_type(JSAstStatement) is _coconut_type else _coconut_checkable(JSAstStatement))):  #44 (line in Coconut source)
                            _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_5, JSAstStatement, 'JSAstStatement', 2)  # type: _coconut_matched_fields  #44 (line in Coconut source)
                            if _coconut_match_temp_0 is not None:  #44 (line in Coconut source)
                                _coconut_match_temp_6 = _coconut_match_temp_0[0]  #44 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_6, JSStatementBlock if TYPE_CHECKING or _coconut_type(JSStatementBlock) is _coconut_type else _coconut_checkable(JSStatementBlock)):  #44 (line in Coconut source)
                                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, JSStatementBlock, 'JSStatementBlock', 4)  # type: _coconut_matched_fields  #44 (line in Coconut source)
                                    if _coconut_match_temp_7 is not None:  #44 (line in Coconut source)
                                        _coconut_match_temp_8 = _coconut_match_temp_7[1]  #44 (line in Coconut source)
                                        if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 1):  #44 (line in Coconut source)
                                            _coconut_match_set_name_stmt = _coconut_match_temp_8[0]  #44 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #44 (line in Coconut source)
                                                _coconut_match_check_0 = True  #44 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #44 (line in Coconut source)
                                        _coconut_match_check_0 = None  #44 (line in Coconut source)
                                        _coconut_match_left_out_0 = (_coconut_match_temp_6, JSStatementBlock, 'JSStatementBlock', 4, ())  #44 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #44 (line in Coconut source)
                                _coconut_match_check_0 = None  #44 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_5, JSAstStatement, 'JSAstStatement', 2, ())  #44 (line in Coconut source)
                    if _coconut_match_check_0:  #44 (line in Coconut source)
                        stmt = _coconut_match_set_name_stmt  #44 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #44 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(JSAstStatement(JSStatementBlock(_, [stmt], _, _), _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #44 (line in Coconut source)

                        try:  #44 (line in Coconut source)
                            _coconut_tre_check_0 = minifyJS is _coconut_recursive_func_0  #44 (line in Coconut source)
                        except _coconut.NameError:  #44 (line in Coconut source)
                            _coconut_tre_check_0 = False  #44 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #44 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (  #44 (line in Coconut source)
                                JSAstStatement(stmt, _EMPTY),), {}  #45 (line in Coconut source)
                            continue  #44 (line in Coconut source)
                        else:  #44 (line in Coconut source)
                            return _coconut_tail_call_of(minifyJS)(  #44 (line in Coconut source)
                                JSAstStatement(stmt, _EMPTY))  #45 (line in Coconut source)


            if not _coconut_match_check_0:  #47 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #47 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #47 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[0]  #47 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_9, JSAstStatement if TYPE_CHECKING or _coconut_type(JSAstStatement) is _coconut_type else _coconut_checkable(JSAstStatement))):  #47 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, JSAstStatement, 'JSAstStatement', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_9 else _coconut_match_temp_9  # type: _coconut_matched_fields  #47 (line in Coconut source)
                            if _coconut_match_temp_10 is not None:  #47 (line in Coconut source)
                                _coconut_match_set_name_stmt = _coconut_match_temp_10[0]  #47 (line in Coconut source)
                                if not _coconut_match_kwargs:  #47 (line in Coconut source)
                                    _coconut_match_check_0 = True  #47 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #47 (line in Coconut source)
                                _coconut_match_check_0 = None  #47 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_9, JSAstStatement, 'JSAstStatement', 2, ())  #47 (line in Coconut source)
                    if _coconut_match_check_0:  #47 (line in Coconut source)
                        stmt = _coconut_match_set_name_stmt  #47 (line in Coconut source)

                        return _coconut_tail_call_of(JSAstStatement)(  #47 (line in Coconut source)
                            _statement(_EMPTY, _NO_SEMI, stmt), _EMPTY)  #48 (line in Coconut source)

            if not _coconut_match_check_0:  #50 (line in Coconut source)
                if _coconut_match_args_len == 1:  #50 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #50 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, JSAstExpression if TYPE_CHECKING or _coconut_type(JSAstExpression) is _coconut_type else _coconut_checkable(JSAstExpression)):  #50 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, JSAstExpression, 'JSAstExpression', 2)  # type: _coconut_matched_fields  #50 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #50 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_12[0]  #50 (line in Coconut source)
                            if not _coconut_match_kwargs:  #50 (line in Coconut source)
                                _coconut_match_check_0 = True  #50 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #50 (line in Coconut source)
                            _coconut_match_check_0 = None  #50 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_11, JSAstExpression, 'JSAstExpression', 2, ())  #50 (line in Coconut source)
                if _coconut_match_check_0:  #50 (line in Coconut source)
                    e = _coconut_match_set_name_e  #50 (line in Coconut source)

                    return _coconut_tail_call_of(JSAstExpression)(_fix(_EMPTY, e), _EMPTY)  #50 (line in Coconut source)

            if not _coconut_match_check_0:  #51 (line in Coconut source)
                if _coconut_match_args_len == 1:  #51 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #51 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, JSAstLiteral if TYPE_CHECKING or _coconut_type(JSAstLiteral) is _coconut_type else _coconut_checkable(JSAstLiteral)):  #51 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, JSAstLiteral, 'JSAstLiteral', 2)  # type: _coconut_matched_fields  #51 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #51 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_14[0]  #51 (line in Coconut source)
                            if not _coconut_match_kwargs:  #51 (line in Coconut source)
                                _coconut_match_check_0 = True  #51 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #51 (line in Coconut source)
                            _coconut_match_check_0 = None  #51 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_13, JSAstLiteral, 'JSAstLiteral', 2, ())  #51 (line in Coconut source)
                if _coconut_match_check_0:  #51 (line in Coconut source)
                    e = _coconut_match_set_name_e  #51 (line in Coconut source)

                    return _coconut_tail_call_of(JSAstLiteral)(_fix(_EMPTY, e), _EMPTY)  #51 (line in Coconut source)






            if not _coconut_match_check_0:  #37 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def minifyJS', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #37 (line in Coconut source)
            return None  #37 (line in Coconut source)

    _coconut_recursive_func_0 = minifyJS  #37 (line in Coconut source)



_SPACING: T.Mapping[T.Any, str] = {  #57 (line in Coconut source)
    JSImportDeclarationBare: "^--",  #58 (line in Coconut source)
    JSImportClauseDefault: "_",  #59 (line in Coconut source)
    JSImportClauseNameSpace: "_",  #60 (line in Coconut source)
    JSImportClauseDefaultNameSpace: "_--", JSImportClauseDefaultNamed: "_--",  #61 (line in Coconut source)
    JSImportNameSpace: "^__",  #62 (line in Coconut source)
    JSImportsNamed: "---",  #63 (line in Coconut source)
    JSImportSpecifierAs: "^__",  #64 (line in Coconut source)
    JSExport: "_-",  #65 (line in Coconut source)
    JSExportClause: "---", JSExportSpecifierAs: "^__",  #66 (line in Coconut source)
    JSBreak: "^_-",  #67 (line in Coconut source)
    JSContinue: "^_-",  #68 (line in Coconut source)
    JSClass: "^__----",  #69 (line in Coconut source)
    JSLet: "^_-",  #70 (line in Coconut source)
    JSConstant: "^_-",  #71 (line in Coconut source)
    JSVariable: "^_-", JSForIn: "^--__--", JSForOf: "^--__--", JSForVar: "^--_------",  #72 (line in Coconut source)
    JSForLet: "^--_------", JSForConst: "^--_------", JSForVarIn: "^--___--",  #73 (line in Coconut source)
    JSForVarOf: "^--___--", JSForLetIn: "^--___--", JSForLetOf: "^--___--",  #74 (line in Coconut source)
    JSForConstIn: "^--___--", JSForConstOf: "^--___--", JSAsyncFunction: "^__-----",  #75 (line in Coconut source)
    JSFunction: "^_-----", JSReturn: "^_-", JSThrow: "^_-",  #76 (line in Coconut source)
    JSStringLiteral: "--", JSArrayLiteral: "---", JSAwaitExpression: "^_",  #77 (line in Coconut source)
    JSClassExpression: "^__---",  #78 (line in Coconut source)
    JSExpressionParen: "---",  #79 (line in Coconut source)
    JSFunctionExpression: "^_----",  #80 (line in Coconut source)
    JSMemberNew: "^_---",  #81 (line in Coconut source)
    JSNewExpression: "^_",  #82 (line in Coconut source)
    JSObjectLiteral: "---",  #83 (line in Coconut source)
    JSYieldExpression: "^_",  #84 (line in Coconut source)
    JSTemplateLiteral: "^---", JSParenthesizedArrowParameterList: "---",  #85 (line in Coconut source)
    JSCatchIf: "^--__--",  #86 (line in Coconut source)
    JSCase: "^_--",  #87 (line in Coconut source)
    JSPropertyAccessor: "^_----",  #88 (line in Coconut source)
    JSPropertyComputed: "---",  #89 (line in Coconut source)
    JSGeneratorMethodDefinition: "------", JSExtends: "^_", JSClassStaticMethod: "^_"}  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)


if TYPE_CHECKING:  #94 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def _fix(before: AnyJSAnnot, x: T.Any) -> T.Any:  #94 (line in Coconut source)
        """Part of a tree without anything that isn't needed, after an annotation."""  #94 (line in Coconut source)

        _coconut_case_fields_7 = _coconut_match_fields(None, JSExpressionBinary, 'JSExpressionBinary', 3)  # type: _coconut_matched_fields  #98 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, JSCommaExpression, 'JSCommaExpression', 3)  # type: _coconut_matched_fields  #99 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, JSUnaryExpression, 'JSUnaryExpression', 2)  # type: _coconut_matched_fields  #105 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, JSMemberDot, 'JSMemberDot', 3)  # type: _coconut_matched_fields  #109 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, JSDecimal, 'JSDecimal', 2)  # type: _coconut_matched_fields  #109 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, JSRegEx, 'JSRegEx', 2)  # type: _coconut_matched_fields  #116 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, JSArrowExpression, 'JSArrowExpression', 3)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, JSCTLComma, 'JSCTLComma', 2)  # type: _coconut_matched_fields  #122 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, JSCTLNone, 'JSCTLNone', 1)  # type: _coconut_matched_fields  #122 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, JSImportDeclaration, 'JSImportDeclaration', 3)  # type: _coconut_matched_fields  #124 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, JSBlock, 'JSBlock', 3)  # type: _coconut_matched_fields  #135 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(JSStatement, _coconut.typing.cast(JSStatement, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #97 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #97 (line in Coconut source)
            _coconut_case_x_0 = x  #97 (line in Coconut source)
            return _statement(before, _NO_SEMI, _coconut_case_x_0)  #97 (line in Coconut source)
        if _coconut.isinstance(x, JSExpressionBinary):  #98 (line in Coconut source)
            _coconut_case_e_2 = x  #98 (line in Coconut source)
            return _binary(before, _coconut_case_e_2)  #98 (line in Coconut source)
        if _coconut.isinstance(x, JSCommaExpression):  #99 (line in Coconut source)
            _coconut_case_e_3 = x  #99 (line in Coconut source)
            _coconut_where_nodes_0 = _nodes(JSCommaExpression, _coconut_case_e_3)  #104 (line in Coconut source)
            return reduce(  #99 (line in Coconut source)
                lambda done, y: JSCommaExpression(done, _EMPTY, _fix(_EMPTY, y)),  #100 (line in Coconut source)
                [n.right for n in _coconut_where_nodes_0],  #101 (line in Coconut source)
                _fix(before, _coconut_where_nodes_0[0].left))  #102 (line in Coconut source)

        if _coconut.isinstance(x, JSUnaryExpression):  #105 (line in Coconut source)
            op = _coconut.data_fields_tuple(_coconut.fields_of(JSUnaryExpression)(x))[0]  #105 (line in Coconut source)
            _coconut_case_e_4 = _coconut.data_fields_tuple(_coconut.fields_of(JSUnaryExpression)(x))[1]  #105 (line in Coconut source)
            _coconut_where_fixed_0 = _fix(before, op)  #108 (line in Coconut source)
            return JSUnaryExpression(  #105 (line in Coconut source)
                _coconut_where_fixed_0, _after_operator(_coconut_where_fixed_0, _coconut_case_e_4))  #106 (line in Coconut source)

        _coconut_case_item_2 = x  #109 (line in Coconut source)
        if _coconut.bool():  #112 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, JSMemberDot)  #112 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(JSMemberDot)(_coconut_case_item_2))[0]  #112 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, JSDecimal)  #112 (line in Coconut source)
            number = _coconut.data_fields_tuple(_coconut.fields_of(JSDecimal)(_coconut_case_item_3))[1]  #112 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(JSMemberDot)(_coconut_case_item_2))[2]  #112 (line in Coconut source)
            if number.isdigit():  #112 (line in Coconut source)
                return JSMemberDot(  #113 (line in Coconut source)
                    JSDecimal(before, number), _SPACE, _fix(_EMPTY, name))  #114 (line in Coconut source)
        if _coconut.isinstance(x, JSRegEx):  #116 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(JSRegEx)(x))[1]  #116 (line in Coconut source)
            return JSRegEx(  #116 (line in Coconut source)
                before if before is _NEEDED else _EMPTY, text)  #117 (line in Coconut source)
        if _coconut.isinstance(x, JSArrowExpression):  #119 (line in Coconut source)
            params = _coconut_sentinel  #119 (line in Coconut source)
            body = _coconut.data_fields_tuple(_coconut.fields_of(JSArrowExpression)(x))[2]  #119 (line in Coconut source)
            return JSArrowExpression(  #119 (line in Coconut source)
                _fix(before, params), _EMPTY, _arrow_body(body))  #120 (line in Coconut source)
        if (_coconut.isinstance(x, JSCTLComma) or _coconut.isinstance(x, JSCTLNone)):  #122 (line in Coconut source)
            items = _coconut_sentinel  #122 (line in Coconut source)
            return JSCTLNone(_fix(_EMPTY, items))  #122 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(JSCommaList, _coconut.typing.cast(JSCommaList, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #123 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #123 (line in Coconut source)
            xs = x  #123 (line in Coconut source)
            return _comma_list(before, fromCommaList(xs))  #123 (line in Coconut source)
        if _coconut.isinstance(x, JSImportDeclaration):  #124 (line in Coconut source)
            clause = _coconut_sentinel  #124 (line in Coconut source)
            source = _coconut.data_fields_tuple(_coconut.fields_of(JSImportDeclaration)(x))[1]  #124 (line in Coconut source)
            return JSImportDeclaration(  #124 (line in Coconut source)
                _fix(_EMPTY, clause),  #125 (line in Coconut source)
                _fix(  #126 (line in Coconut source)
                    _EMPTY if (isinstance)(clause, (  #127 (line in Coconut source)
                        JSImportClauseNamed,  #128 (line in Coconut source)
                        JSImportClauseDefaultNamed)  #129 (line in Coconut source)
                    ) else _SPACE,  #130 (line in Coconut source)
                    source),  #131 (line in Coconut source)
                _NO_SEMI)  #133 (line in Coconut source)
        if _coconut.isinstance(x, JSBlock):  #135 (line in Coconut source)
            stmts = _coconut.data_fields_tuple(_coconut.fields_of(JSBlock)(x))[1]  #135 (line in Coconut source)
            return JSBlock(_EMPTY, _statements(_NO_SEMI, stmts), _EMPTY)  #135 (line in Coconut source)
        return _spaced(before, _NO_SEMI, x)  #136 (line in Coconut source)


else:  #94 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    @_coconut_match_params('0 before, x', {"before": 'AnyJSAnnot', "x": 'T.Any', "return": 'T.Any'})  #94 (line in Coconut source)
    def _fix(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #94 (line in Coconut source)
        """Part of a tree without anything that isn't needed, after an annotation."""  #94 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #94 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #94 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #94 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #94 (line in Coconut source)
        if not _coconut_match_check_1:  #97 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #97 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("before" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("before")  #97 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #97 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_temp_15  #97 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_16, JSStatement):  #97 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_16  #97 (line in Coconut source)
                    if not _coconut_match_kwargs:  #97 (line in Coconut source)
                        _coconut_match_check_1 = True  #97 (line in Coconut source)
            if _coconut_match_check_1:  #97 (line in Coconut source)
                before = _coconut_match_set_name_before  #97 (line in Coconut source)
                x = _coconut_match_set_name_x  #97 (line in Coconut source)

                return _coconut_tail_call_of(_statement)(before, _NO_SEMI, x)  #97 (line in Coconut source)

        if not _coconut_match_check_1:  #98 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #98 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("before" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("e" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("before")  #98 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #98 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, JSExpressionBinary if TYPE_CHECKING or _coconut_type(JSExpressionBinary) is _coconut_type else _coconut_checkable(JSExpressionBinary)):  #98 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_match_temp_17  #98 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_18  #98 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, JSExpressionBinary, 'JSExpressionBinary', 3)  # type: _coconut_matched_fields  #98 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #98 (line in Coconut source)
                        if not _coconut_match_kwargs:  #98 (line in Coconut source)
                            _coconut_match_check_1 = True  #98 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #98 (line in Coconut source)
                        _coconut_match_check_1 = None  #98 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_18, JSExpressionBinary, 'JSExpressionBinary', 3, ())  #98 (line in Coconut source)
            if _coconut_match_check_1:  #98 (line in Coconut source)
                before = _coconut_match_set_name_before  #98 (line in Coconut source)
                e = _coconut_match_set_name_e  #98 (line in Coconut source)

                return _coconut_tail_call_of(_binary)(before, e)  #98 (line in Coconut source)

        if not _coconut_match_check_1:  #99 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #99 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("before" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("e" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("before")  #99 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #99 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, JSCommaExpression if TYPE_CHECKING or _coconut_type(JSCommaExpression) is _coconut_type else _coconut_checkable(JSCommaExpression)):  #99 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_match_temp_20  #99 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_21  #99 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, JSCommaExpression, 'JSCommaExpression', 3)  # type: _coconut_matched_fields  #99 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_1 = True  #99 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #99 (line in Coconut source)
                        _coconut_match_check_1 = None  #99 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_21, JSCommaExpression, 'JSCommaExpression', 3, ())  #99 (line in Coconut source)
            if _coconut_match_check_1:  #99 (line in Coconut source)
                before = _coconut_match_set_name_before  #99 (line in Coconut source)
                e = _coconut_match_set_name_e  #99 (line in Coconut source)

                _coconut_where_nodes_0 = _nodes(JSCommaExpression, e)  #104 (line in Coconut source)
                return _coconut_tail_call_of(reduce)(  #99 (line in Coconut source)
                    lambda done, y: JSCommaExpression(done, _EMPTY, _fix(_EMPTY, y)),  #100 (line in Coconut source)
                    [n.right for n in _coconut_where_nodes_0],  #101 (line in Coconut source)
                    _fix(before, _coconut_where_nodes_0[0].left))  #102 (line in Coconut source)


        if not _coconut_match_check_1:  #105 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #105 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("before" not in _coconut_match_kwargs):  #105 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_args[0]  #105 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #105 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, JSUnaryExpression if TYPE_CHECKING or _coconut_type(JSUnaryExpression) is _coconut_type else _coconut_checkable(JSUnaryExpression)):  #105 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, JSUnaryExpression, 'JSUnaryExpression', 2)  # type: _coconut_matched_fields  #105 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #105 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_24[0]  #105 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_24[1]  #105 (line in Coconut source)
                        if not _coconut_match_kwargs:  #105 (line in Coconut source)
                            _coconut_match_check_1 = True  #105 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #105 (line in Coconut source)
                        _coconut_match_check_1 = None  #105 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_23, JSUnaryExpression, 'JSUnaryExpression', 2, ())  #105 (line in Coconut source)
            if _coconut_match_check_1:  #105 (line in Coconut source)
                before = _coconut_match_set_name_before  #105 (line in Coconut source)
                op = _coconut_match_set_name_op  #105 (line in Coconut source)
                e = _coconut_match_set_name_e  #105 (line in Coconut source)

                _coconut_where_fixed_0 = _fix(before, op)  #108 (line in Coconut source)
                return _coconut_tail_call_of(JSUnaryExpression)(  #105 (line in Coconut source)
                    _coconut_where_fixed_0, _after_operator(_coconut_where_fixed_0, e))  #106 (line in Coconut source)


        if not _coconut_match_check_1:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #109 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("before" not in _coconut_match_kwargs):  #109 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_args[0]  #109 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1]  #109 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, JSMemberDot if TYPE_CHECKING or _coconut_type(JSMemberDot) is _coconut_type else _coconut_checkable(JSMemberDot)):  #109 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, JSMemberDot, 'JSMemberDot', 3)  # type: _coconut_matched_fields  #109 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #109 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_temp_26[0]  #109 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_26[2]  #109 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_27, JSDecimal if TYPE_CHECKING or _coconut_type(JSDecimal) is _coconut_type else _coconut_checkable(JSDecimal)):  #109 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, JSDecimal, 'JSDecimal', 2)  # type: _coconut_matched_fields  #109 (line in Coconut source)
                            if _coconut_match_temp_28 is not None:  #109 (line in Coconut source)
                                _coconut_match_set_name_number = _coconut_match_temp_28[1]  #109 (line in Coconut source)
                                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                                    _coconut_match_check_1 = True  #109 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #109 (line in Coconut source)
                                _coconut_match_check_1 = None  #109 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_27, JSDecimal, 'JSDecimal', 2, ())  #109 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #109 (line in Coconut source)
                        _coconut_match_check_1 = None  #109 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_25, JSMemberDot, 'JSMemberDot', 3, ())  #109 (line in Coconut source)
            if _coconut_match_check_1:  #109 (line in Coconut source)
                before = _coconut_match_set_name_before  #109 (line in Coconut source)
                number = _coconut_match_set_name_number  #109 (line in Coconut source)
                name = _coconut_match_set_name_name  #109 (line in Coconut source)
                if number.isdigit():  #112 (line in Coconut source)

                    return _coconut_tail_call_of(JSMemberDot)(  #113 (line in Coconut source)
                        JSDecimal(before, number), _SPACE, _fix(_EMPTY, name))  #114 (line in Coconut source)
                else:  #112 (line in Coconut source)
                    _coconut_match_check_1 = False  #109 (line in Coconut source)

        if not _coconut_match_check_1:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #116 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("before" not in _coconut_match_kwargs):  #116 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_args[0]  #116 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1]  #116 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, JSRegEx if TYPE_CHECKING or _coconut_type(JSRegEx) is _coconut_type else _coconut_checkable(JSRegEx)):  #116 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, JSRegEx, 'JSRegEx', 2)  # type: _coconut_matched_fields  #116 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #116 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_30[1]  #116 (line in Coconut source)
                        if not _coconut_match_kwargs:  #116 (line in Coconut source)
                            _coconut_match_check_1 = True  #116 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #116 (line in Coconut source)
                        _coconut_match_check_1 = None  #116 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_29, JSRegEx, 'JSRegEx', 2, ())  #116 (line in Coconut source)
            if _coconut_match_check_1:  #116 (line in Coconut source)
                before = _coconut_match_set_name_before  #116 (line in Coconut source)
                text = _coconut_match_set_name_text  #116 (line in Coconut source)

                return _coconut_tail_call_of(JSRegEx)(  #116 (line in Coconut source)
                    before if before is _NEEDED else _EMPTY, text)  #117 (line in Coconut source)

        if not _coconut_match_check_1:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #119 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("before" not in _coconut_match_kwargs):  #119 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_args[0]  #119 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1]  #119 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, JSArrowExpression if TYPE_CHECKING or _coconut_type(JSArrowExpression) is _coconut_type else _coconut_checkable(JSArrowExpression)):  #119 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, JSArrowExpression, 'JSArrowExpression', 3)  # type: _coconut_matched_fields  #119 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #119 (line in Coconut source)
                        _coconut_match_set_name_params = _coconut_match_temp_32[0]  #119 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_32[2]  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_1 = True  #119 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #119 (line in Coconut source)
                        _coconut_match_check_1 = None  #119 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_31, JSArrowExpression, 'JSArrowExpression', 3, ())  #119 (line in Coconut source)
            if _coconut_match_check_1:  #119 (line in Coconut source)
                before = _coconut_match_set_name_before  #119 (line in Coconut source)
                params = _coconut_match_set_name_params  #119 (line in Coconut source)
                body = _coconut_match_set_name_body  #119 (line in Coconut source)

                return _coconut_tail_call_of(JSArrowExpression)(  #119 (line in Coconut source)
                    _fix(before, params), _EMPTY, _arrow_body(body))  #120 (line in Coconut source)

        if not _coconut_match_check_1:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #122 (line in Coconut source)
            if _coconut_match_args_len == 2:  #122 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #122 (line in Coconut source)
                if not _coconut_match_kwargs:  #122 (line in Coconut source)
                    _coconut_match_check_1 = True  #122 (line in Coconut source)
            if _coconut_match_check_1:  #122 (line in Coconut source)
                _coconut_match_check_1 = False  #122 (line in Coconut source)
                if not _coconut_match_check_1:  #122 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_33, JSCTLComma if TYPE_CHECKING or _coconut_type(JSCTLComma) is _coconut_type else _coconut_checkable(JSCTLComma)):  #122 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, JSCTLComma, 'JSCTLComma', 2)  # type: _coconut_matched_fields  #122 (line in Coconut source)
                        if _coconut_match_temp_34 is not None:  #122 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_34[0]  #122 (line in Coconut source)
                            _coconut_match_check_1 = True  #122 (line in Coconut source)
                    if _coconut_match_check_1:  #122 (line in Coconut source)
                        items = _coconut_match_set_name_items  #122 (line in Coconut source)

                if not _coconut_match_check_1:  #122 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_33  #122 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_35, JSCTLNone if TYPE_CHECKING or _coconut_type(JSCTLNone) is _coconut_type else _coconut_checkable(JSCTLNone)):  #122 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, JSCTLNone, 'JSCTLNone', 1)  # type: _coconut_matched_fields  #122 (line in Coconut source)
                        if _coconut_match_temp_36 is not None:  #122 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_36[0]  #122 (line in Coconut source)
                            _coconut_match_check_1 = True  #122 (line in Coconut source)
                    if _coconut_match_check_1:  #122 (line in Coconut source)
                        items = _coconut_match_set_name_items  #122 (line in Coconut source)

            if _coconut_match_check_1:  #122 (line in Coconut source)

                return _coconut_tail_call_of(JSCTLNone)(_fix(_EMPTY, items))  #122 (line in Coconut source)

        if not _coconut_match_check_1:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("before" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("before")  #123 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #123 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_temp_37  #123 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_38, JSCommaList):  #123 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_38  #123 (line in Coconut source)
                    if not _coconut_match_kwargs:  #123 (line in Coconut source)
                        _coconut_match_check_1 = True  #123 (line in Coconut source)
            if _coconut_match_check_1:  #123 (line in Coconut source)
                before = _coconut_match_set_name_before  #123 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #123 (line in Coconut source)

                return _coconut_tail_call_of(_comma_list)(before, fromCommaList(xs))  #123 (line in Coconut source)

        if not _coconut_match_check_1:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #124 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("before" not in _coconut_match_kwargs):  #124 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_args[0]  #124 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1]  #124 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, JSImportDeclaration if TYPE_CHECKING or _coconut_type(JSImportDeclaration) is _coconut_type else _coconut_checkable(JSImportDeclaration)):  #124 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, JSImportDeclaration, 'JSImportDeclaration', 3)  # type: _coconut_matched_fields  #124 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #124 (line in Coconut source)
                        _coconut_match_set_name_clause = _coconut_match_temp_40[0]  #124 (line in Coconut source)
                        _coconut_match_set_name_source = _coconut_match_temp_40[1]  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_1 = True  #124 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_40 is None:  #124 (line in Coconut source)
                        _coconut_match_check_1 = None  #124 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_39, JSImportDeclaration, 'JSImportDeclaration', 3, ())  #124 (line in Coconut source)
            if _coconut_match_check_1:  #124 (line in Coconut source)
                before = _coconut_match_set_name_before  #124 (line in Coconut source)
                clause = _coconut_match_set_name_clause  #124 (line in Coconut source)
                source = _coconut_match_set_name_source  #124 (line in Coconut source)

                return _coconut_tail_call_of(JSImportDeclaration)(  #124 (line in Coconut source)
                    _fix(_EMPTY, clause),  #125 (line in Coconut source)
                    _fix(  #126 (line in Coconut source)
                        _EMPTY if (isinstance)(clause, (  #127 (line in Coconut source)
                            JSImportClauseNamed,  #128 (line in Coconut source)
                            JSImportClauseDefaultNamed)  #129 (line in Coconut source)
                        ) else _SPACE,  #130 (line in Coconut source)
                        source),  #131 (line in Coconut source)
                    _NO_SEMI)  #133 (line in Coconut source)

        if not _coconut_match_check_1:  #135 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #135 (line in Coconut source)
            if _coconut_match_args_len == 2:  #135 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1]  #135 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, JSBlock if TYPE_CHECKING or _coconut_type(JSBlock) is _coconut_type else _coconut_checkable(JSBlock)):  #135 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, JSBlock, 'JSBlock', 3)  # type: _coconut_matched_fields  #135 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #135 (line in Coconut source)
                        _coconut_match_set_name_stmts = _coconut_match_temp_42[1]  #135 (line in Coconut source)
                        if not _coconut_match_kwargs:  #135 (line in Coconut source)
                            _coconut_match_check_1 = True  #135 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_42 is None:  #135 (line in Coconut source)
                        _coconut_match_check_1 = None  #135 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_41, JSBlock, 'JSBlock', 3, ())  #135 (line in Coconut source)
            if _coconut_match_check_1:  #135 (line in Coconut source)
                stmts = _coconut_match_set_name_stmts  #135 (line in Coconut source)

                return _coconut_tail_call_of(JSBlock)(_EMPTY, _statements(_NO_SEMI, stmts), _EMPTY)  #135 (line in Coconut source)

        if not _coconut_match_check_1:  #136 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #136 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("before" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #136 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("before")  #136 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #136 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_temp_43  #136 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_44  #136 (line in Coconut source)
                if not _coconut_match_kwargs:  #136 (line in Coconut source)
                    _coconut_match_check_1 = True  #136 (line in Coconut source)
            if _coconut_match_check_1:  #136 (line in Coconut source)
                before = _coconut_match_set_name_before  #136 (line in Coconut source)
                x = _coconut_match_set_name_x  #136 (line in Coconut source)

                return _coconut_tail_call_of(_spaced)(before, _NO_SEMI, x)  #136 (line in Coconut source)



        if not _coconut_match_check_1:  #94 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fix', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #94 (line in Coconut source)




@_coconut_tco  #139 (line in Coconut source)
def _spaced(before: AnyJSAnnot, semi: AnyJSSemi, x: T.Any) -> T.Any:  #139 (line in Coconut source)
    """What something's fields are, by the table."""  #140 (line in Coconut source)
    return _coconut_tail_call_of(type(x))(*(  #141 (line in Coconut source)
        _field(  #142 (line in Coconut source)
            before if space == "^" else _SPACE if space == "_" else _EMPTY, semi, field)  #143 (line in Coconut source)
        for space, field in zip(((("^" + "-" * len(x) if _coconut_x is None else _coconut_x) for _coconut_x in (_SPACING.get(type(x)),)).__next__() if TYPE_CHECKING else (lambda _coconut_x: ("^" + "-" * len(x) if _coconut_x is None else _coconut_x))(_SPACING.get(type(x)))), x)))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_spaced)  #139 (line in Coconut source)


if TYPE_CHECKING:  #149 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    def _field(before: AnyJSAnnot, semi: AnyJSSemi, x: T.Any) -> T.Any:  #149 (line in Coconut source)

        _coconut_case_fields_18 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #155 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #156 (line in Coconut source)
        if _coconut.isinstance(x, str):  #151 (line in Coconut source)
            text = x  #151 (line in Coconut source)
            return text  #151 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(AnyJSAnnot, _coconut.typing.cast(AnyJSAnnot, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #152 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #152 (line in Coconut source)
            return before  #152 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(AnyJSSemi, _coconut.typing.cast(AnyJSSemi, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #153 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  #153 (line in Coconut source)
            return semi  #153 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(JSStatement, _coconut.typing.cast(JSStatement, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #154 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_4):  #154 (line in Coconut source)
            _coconut_case_x_1 = x  #154 (line in Coconut source)
            return _statement(before, semi, _coconut_case_x_1)  #154 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #155 (line in Coconut source)
            _coconut_case_x_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #155 (line in Coconut source)
            return Just(_fix(before, _coconut_case_x_2))  #155 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #156 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_5):  #156 (line in Coconut source)
            _coconut_case_x_3 = x  #156 (line in Coconut source)
            return _coconut_case_x_3  #156 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(JSNode, _coconut.typing.cast(JSNode, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #157 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_6):  #157 (line in Coconut source)
            _coconut_case_x_4 = x  #157 (line in Coconut source)
            return _fix(before, _coconut_case_x_4)  #157 (line in Coconut source)
        xs = x  #158 (line in Coconut source)
        return [_fix(_EMPTY, x) for x in xs if not (isinstance)(x, JSClassSemi)]  #158 (line in Coconut source)


else:  #149 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    @_coconut_match_params('0 before, semi, x', {"before": 'AnyJSAnnot', "semi": 'AnyJSSemi', "x": 'T.Any', "return": 'T.Any'})  #149 (line in Coconut source)
    def _field(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #149 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #149 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #149 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #149 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #149 (line in Coconut source)
        if not _coconut_match_check_2:  #151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #151 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("text" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("text")  #151 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_45, str):  #151 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_45  #151 (line in Coconut source)
                    if not _coconut_match_kwargs:  #151 (line in Coconut source)
                        _coconut_match_check_2 = True  #151 (line in Coconut source)
            if _coconut_match_check_2:  #151 (line in Coconut source)
                text = _coconut_match_set_name_text  #151 (line in Coconut source)

                return text  #151 (line in Coconut source)

        if not _coconut_match_check_2:  #152 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #152 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("before" not in _coconut_match_kwargs):  #152 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_args[0]  #152 (line in Coconut source)
                if (isinstance)(_coconut_match_args[2], AnyJSAnnot):  #152 (line in Coconut source)
                    if not _coconut_match_kwargs:  #152 (line in Coconut source)
                        _coconut_match_check_2 = True  #152 (line in Coconut source)
            if _coconut_match_check_2:  #152 (line in Coconut source)
                before = _coconut_match_set_name_before  #152 (line in Coconut source)

                return before  #152 (line in Coconut source)

        if not _coconut_match_check_2:  #153 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #153 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("semi" not in _coconut_match_kwargs):  #153 (line in Coconut source)
                _coconut_match_set_name_semi = _coconut_match_args[1]  #153 (line in Coconut source)
                if (isinstance)(_coconut_match_args[2], AnyJSSemi):  #153 (line in Coconut source)
                    if not _coconut_match_kwargs:  #153 (line in Coconut source)
                        _coconut_match_check_2 = True  #153 (line in Coconut source)
            if _coconut_match_check_2:  #153 (line in Coconut source)
                semi = _coconut_match_set_name_semi  #153 (line in Coconut source)

                return semi  #153 (line in Coconut source)

        if not _coconut_match_check_2:  #154 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #154 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("before" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("semi" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #154 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("before")  #154 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("semi")  #154 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #154 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_temp_46  #154 (line in Coconut source)
                _coconut_match_set_name_semi = _coconut_match_temp_47  #154 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_48, JSStatement):  #154 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_48  #154 (line in Coconut source)
                    if not _coconut_match_kwargs:  #154 (line in Coconut source)
                        _coconut_match_check_2 = True  #154 (line in Coconut source)
            if _coconut_match_check_2:  #154 (line in Coconut source)
                before = _coconut_match_set_name_before  #154 (line in Coconut source)
                semi = _coconut_match_set_name_semi  #154 (line in Coconut source)
                x = _coconut_match_set_name_x  #154 (line in Coconut source)

                return _coconut_tail_call_of(_statement)(before, semi, x)  #154 (line in Coconut source)

        if not _coconut_match_check_2:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #155 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("before" not in _coconut_match_kwargs):  #155 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_args[0]  #155 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2]  #155 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #155 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_49, Just, 'Just', 1)  # type: _coconut_matched_fields  #155 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #155 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_50[0]  #155 (line in Coconut source)
                        if not _coconut_match_kwargs:  #155 (line in Coconut source)
                            _coconut_match_check_2 = True  #155 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_50 is None:  #155 (line in Coconut source)
                        _coconut_match_check_2 = None  #155 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_49, Just, 'Just', 1, ())  #155 (line in Coconut source)
            if _coconut_match_check_2:  #155 (line in Coconut source)
                before = _coconut_match_set_name_before  #155 (line in Coconut source)
                x = _coconut_match_set_name_x  #155 (line in Coconut source)

                return _coconut_tail_call_of(Just)(_fix(before, x))  #155 (line in Coconut source)

        if not _coconut_match_check_2:  #156 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #156 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #156 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #156 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_51  #156 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_51, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #156 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #156 (line in Coconut source)
                        if not _coconut_match_kwargs:  #156 (line in Coconut source)
                            _coconut_match_check_2 = True  #156 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_52 is None:  #156 (line in Coconut source)
                        _coconut_match_check_2 = None  #156 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_51, Nothing, 'Nothing', 0, ())  #156 (line in Coconut source)
            if _coconut_match_check_2:  #156 (line in Coconut source)
                x = _coconut_match_set_name_x  #156 (line in Coconut source)

                return x  #156 (line in Coconut source)

        if not _coconut_match_check_2:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #157 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("before" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_args[0]  #157 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #157 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_53, JSNode):  #157 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_53  #157 (line in Coconut source)
                    if not _coconut_match_kwargs:  #157 (line in Coconut source)
                        _coconut_match_check_2 = True  #157 (line in Coconut source)
            if _coconut_match_check_2:  #157 (line in Coconut source)
                before = _coconut_match_set_name_before  #157 (line in Coconut source)
                x = _coconut_match_set_name_x  #157 (line in Coconut source)

                return _coconut_tail_call_of(_fix)(before, x)  #157 (line in Coconut source)

        if not _coconut_match_check_2:  #158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #158 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #158 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_54  #158 (line in Coconut source)
                if not _coconut_match_kwargs:  #158 (line in Coconut source)
                    _coconut_match_check_2 = True  #158 (line in Coconut source)
            if _coconut_match_check_2:  #158 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #158 (line in Coconut source)

                return [_fix(_EMPTY, x) for x in xs if not (isinstance)(x, JSClassSemi)]  #158 (line in Coconut source)



        if not _coconut_match_check_2:  #149 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _field', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #149 (line in Coconut source)




if TYPE_CHECKING:  #161 (line in Coconut source)
    @_coconut_tco  #161 (line in Coconut source)
    def _comma_list(before: AnyJSAnnot, xs: _coconut.typing.Sequence[T.Any]) -> JSCommaList[T.Any]:  #161 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #163 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and not _coconut.isinstance(xs, (_coconut.str, _coconut.bytes)) and _coconut.len(xs) == 0:  #163 (line in Coconut source)
            return JSLNil()  #163 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #164 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and not _coconut.isinstance(xs, (_coconut.str, _coconut.bytes)) and _coconut.len(xs) >= 1:  #164 (line in Coconut source)
            x = xs[0]  # pyright: ignore[reportGeneralTypeIssues]  #164 (line in Coconut source)
            _coconut_case_xs_0 = _coconut.list(xs)[1:]  #164 (line in Coconut source)
            return reduce(  #164 (line in Coconut source)
                lambda done, y: JSLCons(done, _EMPTY, _fix(_EMPTY, y)), _coconut_case_xs_0, JSLOne(_fix(before, x)))  #165 (line in Coconut source)


        # Expressions:


        raise _coconut.NotImplementedError  #161 (line in Coconut source)
else:  #161 (line in Coconut source)
    @_coconut_tco  #161 (line in Coconut source)
    @_coconut_match_params('2 before, xs', {"before": 'AnyJSAnnot', "xs": '_coconut.typing.Sequence[T.Any]', "return": 'JSCommaList[T.Any]'})  #161 (line in Coconut source)
    def _comma_list(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #161 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #161 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #161 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #161 (line in Coconut source)
        if not _coconut_match_check_3:  #163 (line in Coconut source)
            if not TYPE_CHECKING:  #163 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #163 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 0:  #163 (line in Coconut source)
                if _coconut_match_args_len == 2:  #163 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[1]  #163 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list) or _coconut.isinstance(_coconut_match_temp_55, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_55, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_55) == 0):  #163 (line in Coconut source)
                        if not _coconut_match_kwargs:  #163 (line in Coconut source)
                            _coconut_match_check_3 = True  #163 (line in Coconut source)
                if _coconut_match_check_3:  #163 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_55, _coconut.str_like_types)):  #163 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #163 (line in Coconut source)

                    return _coconut_tail_call_of(JSLNil)()  #163 (line in Coconut source)

        if not _coconut_match_check_3:  #164 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 >= 1:  #164 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("before" not in _coconut_match_kwargs):  #164 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_match_args[0]  #164 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[1]  #164 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_56, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_56, _coconut.list) or _coconut.isinstance(_coconut_match_temp_56, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_56, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_56) >= 1):  #164 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_56[0]  #164 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut.list(_coconut_match_temp_56)[1:]  #164 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_57  #164 (line in Coconut source)
                        if not _coconut_match_kwargs:  #164 (line in Coconut source)
                            _coconut_match_check_3 = True  #164 (line in Coconut source)
                if _coconut_match_check_3:  #164 (line in Coconut source)
                    before = _coconut_match_set_name_before  #164 (line in Coconut source)
                    x = _coconut_match_set_name_x  #164 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #164 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_56, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_56, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_56, _coconut.str_like_types)):  #164 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(before, [x] + xs)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #164 (line in Coconut source)

                    return _coconut_tail_call_of(reduce)(  #164 (line in Coconut source)
                        lambda done, y: JSLCons(done, _EMPTY, _fix(_EMPTY, y)), xs, JSLOne(_fix(before, x)))  #165 (line in Coconut source)






        if _coconut_match_check_3 is False:  #161 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _comma_list', _coconut_match_args, _coconut_match_kwargs)  #161 (line in Coconut source)




def _nodes(tp: T.Any, e: T.Any) -> T.List[T.Any]:  #172 (line in Coconut source)
    """An expression, its left side, that one's, and so on, from the last one that's of a type."""  #173 (line in Coconut source)
    return [*takewhile((_coconut_complex_partial(isinstance, {1: tp}, 2, ())), iterate(((lambda _coconut_obj: _coconut_obj.left) if TYPE_CHECKING else _coconut.operator.attrgetter("left")), e)),][::-1]  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nodes)  #172 (line in Coconut source)


if TYPE_CHECKING:  #177 (line in Coconut source)
    @_coconut_tco  #177 (line in Coconut source)
    def _binary(before: AnyJSAnnot, e: JSExpression) -> JSExpression:  #177 (line in Coconut source)
        """
    An expression with operators, from the first thing that they're about, and
    each with what's after it, since there can be many.
    """  #177 (line in Coconut source)

        _coconut_where_nodes_1 = _nodes(JSExpressionBinary, e)  #184 (line in Coconut source)
        _coconut_where_first_0 = _coconut_where_nodes_1[0].left  #185 (line in Coconut source)
        _coconut_where_rest_0 = [(n.op, n.right) for n in _coconut_where_nodes_1]  #186 (line in Coconut source)


        return reduce(_operated, _coconut_where_rest_0, _fix(before, _coconut_where_first_0))  #183 (line in Coconut source)

else:  #177 (line in Coconut source)
    @_coconut_tco  #177 (line in Coconut source)
    @_coconut_match_params('0 before, e', {"before": 'AnyJSAnnot', "e": 'JSExpression', "return": 'JSExpression'})  #177 (line in Coconut source)
    def _binary(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #177 (line in Coconut source)
        """
    An expression with operators, from the first thing that they're about, and
    each with what's after it, since there can be many.
    """  #177 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #177 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #177 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #177 (line in Coconut source)
        if not _coconut_match_check_4:  #183 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("before" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("e" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("before")  #183 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #183 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_temp_58  #183 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_59  #183 (line in Coconut source)
                if not _coconut_match_kwargs:  #183 (line in Coconut source)
                    _coconut_match_check_4 = True  #183 (line in Coconut source)
            if _coconut_match_check_4:  #183 (line in Coconut source)
                before = _coconut_match_set_name_before  #183 (line in Coconut source)
                e = _coconut_match_set_name_e  #183 (line in Coconut source)

                _coconut_where_nodes_1 = _nodes(JSExpressionBinary, e)  #184 (line in Coconut source)
                _coconut_where_first_0 = _coconut_where_nodes_1[0].left  #185 (line in Coconut source)
                _coconut_where_rest_0 = [(n.op, n.right) for n in _coconut_where_nodes_1]  #186 (line in Coconut source)


                return _coconut_tail_call_of(reduce)(_operated, _coconut_where_rest_0, _fix(before, _coconut_where_first_0))  #183 (line in Coconut source)


        if _coconut_match_check_4 is False:  #177 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _binary', _coconut_match_args, _coconut_match_kwargs)  #177 (line in Coconut source)




if TYPE_CHECKING:  #189 (line in Coconut source)
    @_coconut_tco  #189 (line in Coconut source)
    def _operated(left: JSExpression, item: (_coconut.typing.Tuple[JSBinOp, JSExpression])) -> JSExpression:  #189 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #189 (line in Coconut source)
            if _coconut.isinstance(left, _coconut.unhandled_data_type(JSStringLiteral, 2)[0] or JSStringLiteral):  #189 (line in Coconut source)
                if _coconut.isinstance(item, _coconut.tuple) and _coconut.len(item) == 2:  #189 (line in Coconut source)
                    pass  #189 (line in Coconut source)
                else:  #189 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(item, item if not _coconut.isinstance(item, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #189 (line in Coconut source)
            else:  #189 (line in Coconut source)
                _coconut.match_unhandled(left)  #189 (line in Coconut source)
                if _coconut.isinstance(item, _coconut.tuple) and _coconut.len(item) == 2:  #189 (line in Coconut source)
                    pass  #189 (line in Coconut source)
                else:  #189 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(item, item if not _coconut.isinstance(item, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #189 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, JSStringLiteral, 'JSStringLiteral', 2)  # type: _coconut_matched_fields  #191 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, JSBinOpPlus, 'JSBinOpPlus', 1)  # type: _coconut_matched_fields  #191 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((item,)))  #191 (line in Coconut source)
        _coconut_case_item_4 = item  #191 (line in Coconut source)
        if _coconut.isinstance(left, JSStringLiteral) and _coconut.bool():  #191 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence)  #191 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #191 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #191 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, JSBinOpPlus)  #193 (line in Coconut source)
            _coconut_case_item_6 = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #191 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, JSStringLiteral)  #194 (line in Coconut source)
            a = _coconut.data_fields_tuple(_coconut.fields_of(JSStringLiteral)(left))[1]  #194 (line in Coconut source)
            b = _coconut.data_fields_tuple(_coconut.fields_of(JSStringLiteral)(_coconut_case_item_6))[1]  #194 (line in Coconut source)
            return JSStringLiteral(  #194 (line in Coconut source)
                _EMPTY, _single_quoted(a)[:-1] + _single_quoted(b)[1:])  #195 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((item,)))  #197 (line in Coconut source)
        _coconut_case_item_7 = item  #197 (line in Coconut source)
        if _coconut.bool():  #197 (line in Coconut source)
            _coconut_case_left_0 = _coconut_sentinel  #197 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence)  #197 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #197 (line in Coconut source)
            _coconut_case_op_0 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #197 (line in Coconut source)
            _coconut_case_right_0 = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #197 (line in Coconut source)
            if (isinstance)(_coconut_case_op_0, (JSBinOpIn, JSBinOpInstanceOf)):  #200 (line in Coconut source)
                return JSExpressionBinary(  #201 (line in Coconut source)
                    _coconut_case_left_0, _fix(_SPACE, _coconut_case_op_0), _fix(_SPACE, _coconut_case_right_0))  #202 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((item,)))  #204 (line in Coconut source)
        if _coconut.isinstance(item, _coconut.abc.Sequence) and _coconut.len(item) == 2:  #204 (line in Coconut source)
            _coconut_case_left_1 = _coconut_case_op_1 = _coconut_sentinel  #204 (line in Coconut source)
            _coconut_case_right_1 = item[1]  # pyright: ignore[reportGeneralTypeIssues]  #204 (line in Coconut source)
            _coconut_where_fixed_1 = _fix(_EMPTY, _coconut_case_op_1)  #207 (line in Coconut source)


            return JSExpressionBinary(  #204 (line in Coconut source)
                _coconut_case_left_1, _coconut_where_fixed_1, _after_operator(_coconut_where_fixed_1, _coconut_case_right_1))  #205 (line in Coconut source)

        raise _coconut.NotImplementedError  #189 (line in Coconut source)
else:  #189 (line in Coconut source)
    @_coconut_tco  #189 (line in Coconut source)
    @_coconut_match_params('2 left, item', {"left": 'JSExpression', "item": '(_coconut.typing.Tuple[JSBinOp, JSExpression])', "return": 'JSExpression'})  #189 (line in Coconut source)
    def _operated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #189 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #189 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #189 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #189 (line in Coconut source)
        if not _coconut_match_check_5:  #191 (line in Coconut source)
            if _coconut_match_args_len == 2:  #191 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #191 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1]  #191 (line in Coconut source)
                if (  #191 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_60, JSStringLiteral if TYPE_CHECKING or  #192 (line in Coconut source)
                    _coconut_type(JSStringLiteral) is _coconut_type else  #193 (line in Coconut source)
                    _coconut_checkable(JSStringLiteral))) and ((_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list) or _coconut.isinstance(_coconut_match_temp_61, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_61, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_61) == 2):  #194 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_fields(_coconut_match_temp_60, JSStringLiteral, 'JSStringLiteral', 2)  # type: _coconut_matched_fields  #191 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_temp_61[0]  #191 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_temp_61[1]  #191 (line in Coconut source)
                    if (_coconut_match_temp_62 is not None) and (  #191 (line in Coconut source)
                        _coconut.isinstance(_coconut_match_temp_63, JSBinOpPlus if TYPE_CHECKING or _coconut_type(JSBinOpPlus) is _coconut_type else _coconut_checkable(JSBinOpPlus))) and (  #193 (line in Coconut source)
                        _coconut.isinstance(_coconut_match_temp_64, JSStringLiteral if TYPE_CHECKING or  #192 (line in Coconut source)
                        _coconut_type(JSStringLiteral) is _coconut_type else  #193 (line in Coconut source)
                        _coconut_checkable(JSStringLiteral))):  #194 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_62[1]  #191 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_fields(_coconut_match_temp_63, JSBinOpPlus, 'JSBinOpPlus', 1)  # type: _coconut_matched_fields  #191 (line in Coconut source)
                        _coconut_match_temp_66 = _coconut_match_fields(_coconut_match_temp_64, JSStringLiteral, 'JSStringLiteral', 2)  # type: _coconut_matched_fields  #191 (line in Coconut source)
                        if (_coconut_match_temp_65 is not None) and (_coconut_match_temp_66 is not None):  #191 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_66[1]  #191 (line in Coconut source)
                            if not _coconut_match_kwargs:  #191 (line in Coconut source)
                                _coconut_match_check_5 = True  #191 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_65 is None:  #191 (line in Coconut source)
                            _coconut_match_check_5 = None  #191 (line in Coconut source)
                            _coconut_match_left_out_3 = (_coconut_match_temp_63, JSBinOpPlus, 'JSBinOpPlus', 1, ())  #191 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_62 is None:  #191 (line in Coconut source)
                        _coconut_match_check_5 = None  #191 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_60, JSStringLiteral, 'JSStringLiteral', 2, ())  #191 (line in Coconut source)
            if _coconut_match_check_5:  #191 (line in Coconut source)
                a = _coconut_match_set_name_a  #191 (line in Coconut source)
                b = _coconut_match_set_name_b  #191 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_61, _coconut.str_like_types)):  #191 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(JSStringLiteral(_, a), (JSBinOpPlus(_), JSStringLiteral(_, b)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #191 (line in Coconut source)

                return _coconut_tail_call_of(JSStringLiteral)(  #194 (line in Coconut source)
                    _EMPTY, _single_quoted(a)[:-1] + _single_quoted(b)[1:])  #195 (line in Coconut source)

        if not _coconut_match_check_5:  #197 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("left" not in _coconut_match_kwargs):  #197 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_args[0]  #197 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[1]  #197 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list) or _coconut.isinstance(_coconut_match_temp_67, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_67, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_67) == 2):  #197 (line in Coconut source)
                    _coconut_match_set_name_op = _coconut_match_temp_67[0]  #197 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_67[1]  #197 (line in Coconut source)
                    if not _coconut_match_kwargs:  #197 (line in Coconut source)
                        _coconut_match_check_5 = True  #197 (line in Coconut source)
            if _coconut_match_check_5:  #197 (line in Coconut source)
                left = _coconut_match_set_name_left  #197 (line in Coconut source)
                op = _coconut_match_set_name_op  #197 (line in Coconut source)
                right = _coconut_match_set_name_right  #197 (line in Coconut source)
                if (isinstance)(op, (JSBinOpIn, JSBinOpInstanceOf)):  #200 (line in Coconut source)
                    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_67, _coconut.str_like_types)):  #197 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(left, (op, right), if op `isinstance` (JSBinOpIn, JSBinOpInstanceOf))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #197 (line in Coconut source)

                    return _coconut_tail_call_of(JSExpressionBinary)(  #201 (line in Coconut source)
                        left, _fix(_SPACE, op), _fix(_SPACE, right))  #202 (line in Coconut source)
                else:  #200 (line in Coconut source)
                    _coconut_match_check_5 = False  #197 (line in Coconut source)

        if not _coconut_match_check_5:  #204 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("left" not in _coconut_match_kwargs):  #204 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_args[0]  #204 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1]  #204 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list) or _coconut.isinstance(_coconut_match_temp_68, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_68, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_68) == 2):  #204 (line in Coconut source)
                    _coconut_match_set_name_op = _coconut_match_temp_68[0]  #204 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_68[1]  #204 (line in Coconut source)
                    if not _coconut_match_kwargs:  #204 (line in Coconut source)
                        _coconut_match_check_5 = True  #204 (line in Coconut source)
            if _coconut_match_check_5:  #204 (line in Coconut source)
                left = _coconut_match_set_name_left  #204 (line in Coconut source)
                op = _coconut_match_set_name_op  #204 (line in Coconut source)
                right = _coconut_match_set_name_right  #204 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_68, _coconut.str_like_types)):  #204 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(left, (op, right))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #204 (line in Coconut source)

                _coconut_where_fixed_1 = _fix(_EMPTY, op)  #207 (line in Coconut source)


                return _coconut_tail_call_of(JSExpressionBinary)(left,  #204 (line in Coconut source)
                    _coconut_where_fixed_1, _after_operator(_coconut_where_fixed_1, right))  #205 (line in Coconut source)


        if not _coconut_match_check_5:  #189 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _operated', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_3)  #189 (line in Coconut source)




if TYPE_CHECKING:  #210 (line in Coconut source)
    @_coconut_tco  #210 (line in Coconut source)
    def _after_operator(op: T.Any, e: JSExpression) -> JSExpression:  #210 (line in Coconut source)
        """
    An expression after an operator, and after a space if the two would be
    something else without it, such as a ++, or a comment.
    """  #210 (line in Coconut source)

        _coconut_case_op_2 = op  #216 (line in Coconut source)
        if (isinstance)(_coconut_case_op_2, (JSUnaryOpDelete, JSUnaryOpTypeof, JSUnaryOpVoid)):  #216 (line in Coconut source)
            return (_fix(_SPACE, e))  #217 (line in Coconut source)
        _coconut_where_fixed_2 = _fix(_EMPTY, e)  #220 (line in Coconut source)
        _coconut_where_symbol_0 = str([*sourceOf(op),][-1])  #221 (line in Coconut source)
        _coconut_where_after_0 = "".join([str(s) for s in _coconut_iter_getitem(sourceOf(_coconut_where_fixed_2), _coconut.slice(None, 3))])  #222 (line in Coconut source)
        _coconut_where_clash_0 = (  #223 (line in Coconut source)
            _coconut_where_after_0.startswith("!--") if _coconut_where_symbol_0 == "<"  #224 (line in Coconut source)
            else _coconut_where_symbol_0 in ("+", "-", "/") and _coconut_where_after_0.startswith(_coconut_where_symbol_0))  #225 (line in Coconut source)


        return _fix(_NEEDED, e) if _coconut_where_clash_0 else _coconut_where_fixed_2  #219 (line in Coconut source)

else:  #210 (line in Coconut source)
    @_coconut_tco  #210 (line in Coconut source)
    @_coconut_match_params('0 op, e', {"op": 'T.Any', "e": 'JSExpression', "return": 'JSExpression'})  #210 (line in Coconut source)
    def _after_operator(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #210 (line in Coconut source)
        """
    An expression after an operator, and after a space if the two would be
    something else without it, such as a ++, or a comment.
    """  #210 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #210 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #210 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #210 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #210 (line in Coconut source)
        if not _coconut_match_check_6:  #216 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #216 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("e" in _coconut_match_kwargs)):  #216 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #216 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #216 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_69  #216 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_70  #216 (line in Coconut source)
                if not _coconut_match_kwargs:  #216 (line in Coconut source)
                    _coconut_match_check_6 = True  #216 (line in Coconut source)
            if _coconut_match_check_6:  #216 (line in Coconut source)
                op = _coconut_match_set_name_op  #216 (line in Coconut source)
                e = _coconut_match_set_name_e  #216 (line in Coconut source)
                if (isinstance)(op, (JSUnaryOpDelete, JSUnaryOpTypeof, JSUnaryOpVoid)):  #216 (line in Coconut source)

                    return _coconut_tail_call_of(_fix)(_SPACE, e)  #217 (line in Coconut source)
                else:  #216 (line in Coconut source)
                    _coconut_match_check_6 = False  #216 (line in Coconut source)

        if not _coconut_match_check_6:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #219 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("e" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #219 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #219 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_71  #219 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_72  #219 (line in Coconut source)
                if not _coconut_match_kwargs:  #219 (line in Coconut source)
                    _coconut_match_check_6 = True  #219 (line in Coconut source)
            if _coconut_match_check_6:  #219 (line in Coconut source)
                op = _coconut_match_set_name_op  #219 (line in Coconut source)
                e = _coconut_match_set_name_e  #219 (line in Coconut source)

                _coconut_where_fixed_2 = _fix(_EMPTY, e)  #220 (line in Coconut source)
                _coconut_where_symbol_0 = str([*sourceOf(op),][-1])  #221 (line in Coconut source)
                _coconut_where_after_0 = "".join([str(s) for s in _coconut_iter_getitem(sourceOf(_coconut_where_fixed_2), _coconut.slice(None, 3))])  #222 (line in Coconut source)
                _coconut_where_clash_0 = (_coconut_where_after_0.startswith("!--") if _coconut_where_symbol_0 == "<"  #224 (line in Coconut source)
                    else _coconut_where_symbol_0 in ("+", "-", "/") and _coconut_where_after_0.startswith(_coconut_where_symbol_0))  #225 (line in Coconut source)


                if _coconut_where_clash_0:  #219 (line in Coconut source)
                    return _coconut_tail_call_of(_fix)(_NEEDED, e)  #219 (line in Coconut source)
                return _coconut_where_fixed_2  #219 (line in Coconut source)


        if _coconut_match_check_6 is False:  #210 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after_operator', _coconut_match_args, _coconut_match_kwargs)  #210 (line in Coconut source)




if TYPE_CHECKING:  #229 (line in Coconut source)
    def _single_quoted(text: str) -> str:  #229 (line in Coconut source)
        """A string in single quotes that's the same as one in any quotes."""  #229 (line in Coconut source)

        if text[0] == "'":  #232 (line in Coconut source)
            return text  #232 (line in Coconut source)
        return "'" + "".join(  #233 (line in Coconut source)
            [piece[1] if piece == "\\\"" else "\\'" if piece == "'" else piece  #234 (line in Coconut source)
            for piece in _escapes(text[1:-1])]  #235 (line in Coconut source)
            ) + "'"  #236 (line in Coconut source)


else:  #229 (line in Coconut source)
    @_coconut_match_params('0 text', {"text": 'str', "return": 'str'})  #229 (line in Coconut source)
    def _single_quoted(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #229 (line in Coconut source)
        """A string in single quotes that's the same as one in any quotes."""  #229 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #229 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #229 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #229 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #229 (line in Coconut source)
        if not _coconut_match_check_7:  #232 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #232 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("text" in _coconut_match_kwargs)):  #232 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("text")  #232 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_73  #232 (line in Coconut source)
                if not _coconut_match_kwargs:  #232 (line in Coconut source)
                    _coconut_match_check_7 = True  #232 (line in Coconut source)
            if _coconut_match_check_7:  #232 (line in Coconut source)
                text = _coconut_match_set_name_text  #232 (line in Coconut source)
                if text[0] == "'":  #232 (line in Coconut source)

                    return text  #232 (line in Coconut source)
                else:  #232 (line in Coconut source)
                    _coconut_match_check_7 = False  #232 (line in Coconut source)

        if not _coconut_match_check_7:  #233 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #233 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("text" in _coconut_match_kwargs)):  #233 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("text")  #233 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_74  #233 (line in Coconut source)
                if not _coconut_match_kwargs:  #233 (line in Coconut source)
                    _coconut_match_check_7 = True  #233 (line in Coconut source)
            if _coconut_match_check_7:  #233 (line in Coconut source)
                text = _coconut_match_set_name_text  #233 (line in Coconut source)

                return "'" + "".join(  #233 (line in Coconut source)
                    [piece[1] if piece == "\\\"" else "\\'" if piece == "'" else piece  #234 (line in Coconut source)
                    for piece in _escapes(text[1:-1])]  #235 (line in Coconut source)
                    ) + "'"  #236 (line in Coconut source)



        if _coconut_match_check_7 is False:  #229 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _single_quoted', _coconut_match_args, _coconut_match_kwargs)  #229 (line in Coconut source)




@_coconut_tco  #239 (line in Coconut source)
def _escapes(text: str) -> T.List[str]:  #239 (line in Coconut source)
    """A string's characters, and its escapes whole."""  #240 (line in Coconut source)
    return _coconut_tail_call_of(re.findall)(r"\\[\s\S]|[^\\]", text)  #241 (line in Coconut source)


# Statements:


#: Statements that only make sense, or only for a while, inside of their braces.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_escapes)  #239 (line in Coconut source)


_DECLARATIONS = (JSLet, JSConstant, JSClass, JSFunction, JSGenerator, JSAsyncFunction)  #248 (line in Coconut source)


if TYPE_CHECKING:  #251 (line in Coconut source)
    @_coconut_tco  #251 (line in Coconut source)
    def _statement(before: AnyJSAnnot, semi: AnyJSSemi, stmt: JSStatement) -> JSStatement:  #251 (line in Coconut source)
        """A statement after an annotation, that ends with a semicolon, or without."""  #251 (line in Coconut source)

        _coconut_case_fields_22 = _coconut_match_fields(None, JSStatementBlock, 'JSStatementBlock', 4)  # type: _coconut_matched_fields  #254 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, JSDoWhile, 'JSDoWhile', 7)  # type: _coconut_matched_fields  #257 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, JSIf, 'JSIf', 5)  # type: _coconut_matched_fields  #260 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, JSIfElse, 'JSIfElse', 7)  # type: _coconut_matched_fields  #263 (line in Coconut source)
        _coconut_case_fields_26 = _coconut_match_fields(None, JSSwitch, 'JSSwitch', 8)  # type: _coconut_matched_fields  #270 (line in Coconut source)
        _coconut_case_fields_27 = _coconut_match_fields(None, JSWith, 'JSWith', 6)  # type: _coconut_matched_fields  #280 (line in Coconut source)
        _coconut_case_fields_28 = _coconut_match_fields(None, JSEmptyStatement, 'JSEmptyStatement', 1)  # type: _coconut_matched_fields  #288 (line in Coconut source)
        if _coconut.isinstance(stmt, JSStatementBlock):  #254 (line in Coconut source)
            stmts = _coconut.data_fields_tuple(_coconut.fields_of(JSStatementBlock)(stmt))[1]  #254 (line in Coconut source)
            return _only(  #254 (line in Coconut source)
                before, semi, [s for s in stmts if not _is_empty(s)])  #255 (line in Coconut source)
        if _coconut.isinstance(stmt, JSDoWhile):  #257 (line in Coconut source)
            _coconut_case_body_0 = _coconut.data_fields_tuple(_coconut.fields_of(JSDoWhile)(stmt))[1]  #257 (line in Coconut source)
            _coconut_case_cond_0 = _coconut.data_fields_tuple(_coconut.fields_of(JSDoWhile)(stmt))[4]  #257 (line in Coconut source)
            return JSDoWhile(  #257 (line in Coconut source)
                before, _in_braces(_coconut_case_body_0), _EMPTY, _EMPTY, _fix(_EMPTY, _coconut_case_cond_0), _EMPTY, semi)  #258 (line in Coconut source)
        if _coconut.isinstance(stmt, JSIf):  #260 (line in Coconut source)
            _coconut_case_cond_1 = _coconut.data_fields_tuple(_coconut.fields_of(JSIf)(stmt))[2]  #260 (line in Coconut source)
            _coconut_case_body_1 = _coconut.data_fields_tuple(_coconut.fields_of(JSIf)(stmt))[4]  #260 (line in Coconut source)
            return JSIf(  #260 (line in Coconut source)
                before, _EMPTY, _fix(_EMPTY, _coconut_case_cond_1), _EMPTY, _branch(_EMPTY, semi, _coconut_case_body_1))  #261 (line in Coconut source)
        if _coconut.isinstance(stmt, JSIfElse):  #263 (line in Coconut source)
            _coconut_case_cond_2 = _coconut.data_fields_tuple(_coconut.fields_of(JSIfElse)(stmt))[2]  #263 (line in Coconut source)
            _coconut_case_body_2 = _coconut.data_fields_tuple(_coconut.fields_of(JSIfElse)(stmt))[4]  #263 (line in Coconut source)
            rest = _coconut.data_fields_tuple(_coconut.fields_of(JSIfElse)(stmt))[6]  #263 (line in Coconut source)
            return JSIfElse(  #263 (line in Coconut source)
                before, _EMPTY, _fix(_EMPTY, _coconut_case_cond_2), _EMPTY,  #264 (line in Coconut source)
                JSEmptyStatement(_EMPTY) if (isinstance)(_coconut_case_body_2, JSEmptyStatement) else _in_braces(_coconut_case_body_2),  #265 (line in Coconut source)
                _EMPTY, _branch(_SPACE, semi, rest))  #268 (line in Coconut source)
        if _coconut.isinstance(stmt, JSSwitch):  #270 (line in Coconut source)
            _coconut_case_subject_0 = _coconut.data_fields_tuple(_coconut.fields_of(JSSwitch)(stmt))[2]  #270 (line in Coconut source)
            parts = _coconut.data_fields_tuple(_coconut.fields_of(JSSwitch)(stmt))[5]  #270 (line in Coconut source)
            return JSSwitch(  #270 (line in Coconut source)
                before,  #271 (line in Coconut source)
                _EMPTY,  #272 (line in Coconut source)
                _fix(_EMPTY, _coconut_case_subject_0),  #273 (line in Coconut source)
                _EMPTY,  #274 (line in Coconut source)
                _EMPTY,  #275 (line in Coconut source)
                _cases(parts),  #276 (line in Coconut source)
                _EMPTY,  #277 (line in Coconut source)
                semi)  #278 (line in Coconut source)
        if _coconut.isinstance(stmt, JSWith):  #280 (line in Coconut source)
            _coconut_case_subject_1 = _coconut.data_fields_tuple(_coconut.fields_of(JSWith)(stmt))[2]  #280 (line in Coconut source)
            _coconut_case_body_3 = _coconut.data_fields_tuple(_coconut.fields_of(JSWith)(stmt))[4]  #280 (line in Coconut source)
            return JSWith(  #280 (line in Coconut source)
                before,  #281 (line in Coconut source)
                _EMPTY,  #282 (line in Coconut source)
                _fix(_EMPTY, _coconut_case_subject_1),  #283 (line in Coconut source)
                _EMPTY,  #284 (line in Coconut source)
                _statement(_EMPTY, _NO_SEMI, _coconut_case_body_3), semi)  #285 (line in Coconut source)
        if _coconut.isinstance(stmt, JSEmptyStatement):  #288 (line in Coconut source)
            return JSEmptyStatement(_EMPTY)  #288 (line in Coconut source)
        return _spaced(before, semi, stmt)  #289 (line in Coconut source)


else:  #251 (line in Coconut source)
    @_coconut_tco  #251 (line in Coconut source)
    @_coconut_match_params('0 before, semi, stmt', {"before": 'AnyJSAnnot', "semi": 'AnyJSSemi', "stmt": 'JSStatement', "return": 'JSStatement'})  #251 (line in Coconut source)
    def _statement(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #251 (line in Coconut source)
        """A statement after an annotation, that ends with a semicolon, or without."""  #251 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #251 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #251 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #251 (line in Coconut source)
        if not _coconut_match_check_8:  #254 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("before" not in _coconut_match_kwargs) and ("semi" not in _coconut_match_kwargs):  #254 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_args[0]  #254 (line in Coconut source)
                _coconut_match_set_name_semi = _coconut_match_args[1]  #254 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[2]  #254 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_75, JSStatementBlock if TYPE_CHECKING or _coconut_type(JSStatementBlock) is _coconut_type else _coconut_checkable(JSStatementBlock)):  #254 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_fields(_coconut_match_temp_75, JSStatementBlock, 'JSStatementBlock', 4)  # type: _coconut_matched_fields  #254 (line in Coconut source)
                    if _coconut_match_temp_76 is not None:  #254 (line in Coconut source)
                        _coconut_match_set_name_stmts = _coconut_match_temp_76[1]  #254 (line in Coconut source)
                        if not _coconut_match_kwargs:  #254 (line in Coconut source)
                            _coconut_match_check_8 = True  #254 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_76 is None:  #254 (line in Coconut source)
                        _coconut_match_check_8 = None  #254 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_75, JSStatementBlock, 'JSStatementBlock', 4, ())  #254 (line in Coconut source)
            if _coconut_match_check_8:  #254 (line in Coconut source)
                before = _coconut_match_set_name_before  #254 (line in Coconut source)
                semi = _coconut_match_set_name_semi  #254 (line in Coconut source)
                stmts = _coconut_match_set_name_stmts  #254 (line in Coconut source)

                return _coconut_tail_call_of(_only)(  #254 (line in Coconut source)
                    before, semi, [s for s in stmts if not _is_empty(s)])  #255 (line in Coconut source)

        if not _coconut_match_check_8:  #257 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("before" not in _coconut_match_kwargs) and ("semi" not in _coconut_match_kwargs):  #257 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_args[0]  #257 (line in Coconut source)
                _coconut_match_set_name_semi = _coconut_match_args[1]  #257 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[2]  #257 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_77, JSDoWhile if TYPE_CHECKING or _coconut_type(JSDoWhile) is _coconut_type else _coconut_checkable(JSDoWhile)):  #257 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_fields(_coconut_match_temp_77, JSDoWhile, 'JSDoWhile', 7)  # type: _coconut_matched_fields  #257 (line in Coconut source)
                    if _coconut_match_temp_78 is not None:  #257 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_78[1]  #257 (line in Coconut source)
                        _coconut_match_set_name_cond = _coconut_match_temp_78[4]  #257 (line in Coconut source)
                        if not _coconut_match_kwargs:  #257 (line in Coconut source)
                            _coconut_match_check_8 = True  #257 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_78 is None:  #257 (line in Coconut source)
                        _coconut_match_check_8 = None  #257 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_77, JSDoWhile, 'JSDoWhile', 7, ())  #257 (line in Coconut source)
            if _coconut_match_check_8:  #257 (line in Coconut source)
                before = _coconut_match_set_name_before  #257 (line in Coconut source)
                semi = _coconut_match_set_name_semi  #257 (line in Coconut source)
                body = _coconut_match_set_name_body  #257 (line in Coconut source)
                cond = _coconut_match_set_name_cond  #257 (line in Coconut source)

                return _coconut_tail_call_of(JSDoWhile)(  #257 (line in Coconut source)
                    before, _in_braces(body), _EMPTY, _EMPTY, _fix(_EMPTY, cond), _EMPTY, semi)  #258 (line in Coconut source)

        if not _coconut_match_check_8:  #260 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("before" not in _coconut_match_kwargs) and ("semi" not in _coconut_match_kwargs):  #260 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_args[0]  #260 (line in Coconut source)
                _coconut_match_set_name_semi = _coconut_match_args[1]  #260 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[2]  #260 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_79, JSIf if TYPE_CHECKING or _coconut_type(JSIf) is _coconut_type else _coconut_checkable(JSIf)):  #260 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_fields(_coconut_match_temp_79, JSIf, 'JSIf', 5)  # type: _coconut_matched_fields  #260 (line in Coconut source)
                    if _coconut_match_temp_80 is not None:  #260 (line in Coconut source)
                        _coconut_match_set_name_cond = _coconut_match_temp_80[2]  #260 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_80[4]  #260 (line in Coconut source)
                        if not _coconut_match_kwargs:  #260 (line in Coconut source)
                            _coconut_match_check_8 = True  #260 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_80 is None:  #260 (line in Coconut source)
                        _coconut_match_check_8 = None  #260 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_79, JSIf, 'JSIf', 5, ())  #260 (line in Coconut source)
            if _coconut_match_check_8:  #260 (line in Coconut source)
                before = _coconut_match_set_name_before  #260 (line in Coconut source)
                semi = _coconut_match_set_name_semi  #260 (line in Coconut source)
                cond = _coconut_match_set_name_cond  #260 (line in Coconut source)
                body = _coconut_match_set_name_body  #260 (line in Coconut source)

                return _coconut_tail_call_of(JSIf)(  #260 (line in Coconut source)
                    before, _EMPTY, _fix(_EMPTY, cond), _EMPTY, _branch(_EMPTY, semi, body))  #261 (line in Coconut source)

        if not _coconut_match_check_8:  #263 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("before" not in _coconut_match_kwargs) and ("semi" not in _coconut_match_kwargs):  #263 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_args[0]  #263 (line in Coconut source)
                _coconut_match_set_name_semi = _coconut_match_args[1]  #263 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[2]  #263 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_81, JSIfElse if TYPE_CHECKING or _coconut_type(JSIfElse) is _coconut_type else _coconut_checkable(JSIfElse)):  #263 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_fields(_coconut_match_temp_81, JSIfElse, 'JSIfElse', 7)  # type: _coconut_matched_fields  #263 (line in Coconut source)
                    if _coconut_match_temp_82 is not None:  #263 (line in Coconut source)
                        _coconut_match_set_name_cond = _coconut_match_temp_82[2]  #263 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_82[4]  #263 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_82[6]  #263 (line in Coconut source)
                        if not _coconut_match_kwargs:  #263 (line in Coconut source)
                            _coconut_match_check_8 = True  #263 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_82 is None:  #263 (line in Coconut source)
                        _coconut_match_check_8 = None  #263 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_81, JSIfElse, 'JSIfElse', 7, ())  #263 (line in Coconut source)
            if _coconut_match_check_8:  #263 (line in Coconut source)
                before = _coconut_match_set_name_before  #263 (line in Coconut source)
                semi = _coconut_match_set_name_semi  #263 (line in Coconut source)
                cond = _coconut_match_set_name_cond  #263 (line in Coconut source)
                body = _coconut_match_set_name_body  #263 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #263 (line in Coconut source)

                return _coconut_tail_call_of(JSIfElse)(  #263 (line in Coconut source)
                    before, _EMPTY, _fix(_EMPTY, cond), _EMPTY,  #264 (line in Coconut source)
                    JSEmptyStatement(_EMPTY) if (isinstance)(body, JSEmptyStatement) else _in_braces(  #265 (line in Coconut source)
                        body),  #266 (line in Coconut source)
                    _EMPTY, _branch(_SPACE, semi, rest))  #268 (line in Coconut source)

        if not _coconut_match_check_8:  #270 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("before" not in _coconut_match_kwargs) and ("semi" not in _coconut_match_kwargs):  #270 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_args[0]  #270 (line in Coconut source)
                _coconut_match_set_name_semi = _coconut_match_args[1]  #270 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[2]  #270 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_83, JSSwitch if TYPE_CHECKING or _coconut_type(JSSwitch) is _coconut_type else _coconut_checkable(JSSwitch)):  #270 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_fields(_coconut_match_temp_83, JSSwitch, 'JSSwitch', 8)  # type: _coconut_matched_fields  #270 (line in Coconut source)
                    if _coconut_match_temp_84 is not None:  #270 (line in Coconut source)
                        _coconut_match_set_name_subject = _coconut_match_temp_84[2]  #270 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_84[5]  #270 (line in Coconut source)
                        if not _coconut_match_kwargs:  #270 (line in Coconut source)
                            _coconut_match_check_8 = True  #270 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_84 is None:  #270 (line in Coconut source)
                        _coconut_match_check_8 = None  #270 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_83, JSSwitch, 'JSSwitch', 8, ())  #270 (line in Coconut source)
            if _coconut_match_check_8:  #270 (line in Coconut source)
                before = _coconut_match_set_name_before  #270 (line in Coconut source)
                semi = _coconut_match_set_name_semi  #270 (line in Coconut source)
                subject = _coconut_match_set_name_subject  #270 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #270 (line in Coconut source)

                return _coconut_tail_call_of(JSSwitch)(  #270 (line in Coconut source)
                    before,  #271 (line in Coconut source)
                    _EMPTY,  #272 (line in Coconut source)
                    _fix(_EMPTY, subject),  #273 (line in Coconut source)
                    _EMPTY,  #274 (line in Coconut source)
                    _EMPTY,  #275 (line in Coconut source)
                    _cases(parts),  #276 (line in Coconut source)
                    _EMPTY,  #277 (line in Coconut source)
                    semi)  #278 (line in Coconut source)

        if not _coconut_match_check_8:  #280 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("before" not in _coconut_match_kwargs) and ("semi" not in _coconut_match_kwargs):  #280 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_args[0]  #280 (line in Coconut source)
                _coconut_match_set_name_semi = _coconut_match_args[1]  #280 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[2]  #280 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_85, JSWith if TYPE_CHECKING or _coconut_type(JSWith) is _coconut_type else _coconut_checkable(JSWith)):  #280 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_match_fields(_coconut_match_temp_85, JSWith, 'JSWith', 6)  # type: _coconut_matched_fields  #280 (line in Coconut source)
                    if _coconut_match_temp_86 is not None:  #280 (line in Coconut source)
                        _coconut_match_set_name_subject = _coconut_match_temp_86[2]  #280 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_86[4]  #280 (line in Coconut source)
                        if not _coconut_match_kwargs:  #280 (line in Coconut source)
                            _coconut_match_check_8 = True  #280 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_86 is None:  #280 (line in Coconut source)
                        _coconut_match_check_8 = None  #280 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_85, JSWith, 'JSWith', 6, ())  #280 (line in Coconut source)
            if _coconut_match_check_8:  #280 (line in Coconut source)
                before = _coconut_match_set_name_before  #280 (line in Coconut source)
                semi = _coconut_match_set_name_semi  #280 (line in Coconut source)
                subject = _coconut_match_set_name_subject  #280 (line in Coconut source)
                body = _coconut_match_set_name_body  #280 (line in Coconut source)

                return _coconut_tail_call_of(JSWith)(  #280 (line in Coconut source)
                    before,  #281 (line in Coconut source)
                    _EMPTY,  #282 (line in Coconut source)
                    _fix(_EMPTY, subject),  #283 (line in Coconut source)
                    _EMPTY,  #284 (line in Coconut source)
                    _statement(_EMPTY, _NO_SEMI, body),  #285 (line in Coconut source)
                    semi)  #286 (line in Coconut source)

        if not _coconut_match_check_8:  #288 (line in Coconut source)
            if _coconut_match_args_len == 3:  #288 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[2]  #288 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_87, JSEmptyStatement if TYPE_CHECKING or _coconut_type(JSEmptyStatement) is _coconut_type else _coconut_checkable(JSEmptyStatement)):  #288 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut_match_fields(_coconut_match_temp_87, JSEmptyStatement, 'JSEmptyStatement', 1)  # type: _coconut_matched_fields  #288 (line in Coconut source)
                    if _coconut_match_temp_88 is not None:  #288 (line in Coconut source)
                        if not _coconut_match_kwargs:  #288 (line in Coconut source)
                            _coconut_match_check_8 = True  #288 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_88 is None:  #288 (line in Coconut source)
                        _coconut_match_check_8 = None  #288 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_87, JSEmptyStatement, 'JSEmptyStatement', 1, ())  #288 (line in Coconut source)
            if _coconut_match_check_8:  #288 (line in Coconut source)

                return _coconut_tail_call_of(JSEmptyStatement)(_EMPTY)  #288 (line in Coconut source)

        if not _coconut_match_check_8:  #289 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("before" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("semi" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("stmt" in _coconut_match_kwargs)):  #289 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("before")  #289 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("semi")  #289 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("stmt")  #289 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_temp_89  #289 (line in Coconut source)
                _coconut_match_set_name_semi = _coconut_match_temp_90  #289 (line in Coconut source)
                _coconut_match_set_name_stmt = _coconut_match_temp_91  #289 (line in Coconut source)
                if not _coconut_match_kwargs:  #289 (line in Coconut source)
                    _coconut_match_check_8 = True  #289 (line in Coconut source)
            if _coconut_match_check_8:  #289 (line in Coconut source)
                before = _coconut_match_set_name_before  #289 (line in Coconut source)
                semi = _coconut_match_set_name_semi  #289 (line in Coconut source)
                stmt = _coconut_match_set_name_stmt  #289 (line in Coconut source)

                return _coconut_tail_call_of(_spaced)(before, semi, stmt)  #289 (line in Coconut source)



        if not _coconut_match_check_8:  #251 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _statement', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_8 is None and _coconut_match_left_out_4)  #251 (line in Coconut source)




if TYPE_CHECKING:  #292 (line in Coconut source)
    @_coconut_tco  #292 (line in Coconut source)
    def _only(before: AnyJSAnnot, semi: AnyJSSemi, stmts: _coconut.typing.Sequence[JSStatement]) -> JSStatement:  #292 (line in Coconut source)
        """A block, without its braces if it has just one statement."""  #292 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((stmts,)))  #295 (line in Coconut source)
        _coconut_case_item_8 = stmts  #295 (line in Coconut source)
        if _coconut.bool():  #295 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_8, (_coconut.str, _coconut.bytes))  #295 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) == 1  #295 (line in Coconut source)
            stmt = _coconut_case_item_8[0]  # pyright: ignore[reportGeneralTypeIssues]  #295 (line in Coconut source)
            if not (isinstance)(stmt, _DECLARATIONS):  #295 (line in Coconut source)
                return _statement(  #295 (line in Coconut source)
                    before, semi, stmt)  #296 (line in Coconut source)
        return JSStatementBlock(  #298 (line in Coconut source)
            _EMPTY, _statements(_NO_SEMI, stmts), _EMPTY, semi)  #299 (line in Coconut source)


else:  #292 (line in Coconut source)
    @_coconut_tco  #292 (line in Coconut source)
    @_coconut_match_params('0 before, semi, stmts', {"before": 'AnyJSAnnot', "semi": 'AnyJSSemi', "stmts": '_coconut.typing.Sequence[JSStatement]', "return": 'JSStatement'})  #292 (line in Coconut source)
    def _only(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #292 (line in Coconut source)
        """A block, without its braces if it has just one statement."""  #292 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #292 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #292 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #292 (line in Coconut source)
        if not _coconut_match_check_9:  #295 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("before" not in _coconut_match_kwargs) and ("semi" not in _coconut_match_kwargs):  #295 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_args[0]  #295 (line in Coconut source)
                _coconut_match_set_name_semi = _coconut_match_args[1]  #295 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[2]  #295 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_92, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_92, _coconut.list) or _coconut.isinstance(_coconut_match_temp_92, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_92, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_92) == 1):  #295 (line in Coconut source)
                    _coconut_match_set_name_stmt = _coconut_match_temp_92[0]  #295 (line in Coconut source)
                    if not _coconut_match_kwargs:  #295 (line in Coconut source)
                        _coconut_match_check_9 = True  #295 (line in Coconut source)
            if _coconut_match_check_9:  #295 (line in Coconut source)
                before = _coconut_match_set_name_before  #295 (line in Coconut source)
                semi = _coconut_match_set_name_semi  #295 (line in Coconut source)
                stmt = _coconut_match_set_name_stmt  #295 (line in Coconut source)
                if not (isinstance)(stmt, _DECLARATIONS):  #295 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_92, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_92, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_92, _coconut.str_like_types)):  #295 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(before, semi, [stmt] if not stmt `isinstance` _DECLARATIONS)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #295 (line in Coconut source)

                    return _coconut_tail_call_of(_statement)(  #295 (line in Coconut source)
                        before, semi, stmt)  #296 (line in Coconut source)
                else:  #295 (line in Coconut source)
                    _coconut_match_check_9 = False  #295 (line in Coconut source)

        if not _coconut_match_check_9:  #298 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("semi" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("stmts" in _coconut_match_kwargs)):  #298 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("semi")  #298 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("stmts")  #298 (line in Coconut source)
                _coconut_match_set_name_semi = _coconut_match_temp_93  #298 (line in Coconut source)
                _coconut_match_set_name_stmts = _coconut_match_temp_94  #298 (line in Coconut source)
                if not _coconut_match_kwargs:  #298 (line in Coconut source)
                    _coconut_match_check_9 = True  #298 (line in Coconut source)
            if _coconut_match_check_9:  #298 (line in Coconut source)
                semi = _coconut_match_set_name_semi  #298 (line in Coconut source)
                stmts = _coconut_match_set_name_stmts  #298 (line in Coconut source)

                return _coconut_tail_call_of(JSStatementBlock)(  #298 (line in Coconut source)
                    _EMPTY, _statements(_NO_SEMI, stmts), _EMPTY, semi)  #299 (line in Coconut source)



        if _coconut_match_check_9 is False:  #292 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _only', _coconut_match_args, _coconut_match_kwargs)  #292 (line in Coconut source)




if TYPE_CHECKING:  #303 (line in Coconut source)
    @_coconut_tco  #303 (line in Coconut source)
    def _branch(before: AnyJSAnnot, semi: AnyJSSemi, stmt: JSStatement) -> JSStatement:  #303 (line in Coconut source)
        """What's after if or else."""  #303 (line in Coconut source)

        _coconut_case_fields_29 = _coconut_match_fields(None, JSStatementBlock, 'JSStatementBlock', 4)  # type: _coconut_matched_fields  #306 (line in Coconut source)
        if _coconut.isinstance(stmt, JSStatementBlock) and _coconut.bool():  #306 (line in Coconut source)
            _coconut_case_item_9 = _coconut.data_fields_tuple(_coconut.fields_of(JSStatementBlock)(stmt))[1]  #306 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_9, (_coconut.str, _coconut.bytes))  #306 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_9) == 0  #306 (line in Coconut source)
            return JSEmptyStatement(_EMPTY)  #306 (line in Coconut source)
        return _statement(before, semi, stmt)  #307 (line in Coconut source)


else:  #303 (line in Coconut source)
    @_coconut_tco  #303 (line in Coconut source)
    @_coconut_match_params('0 before, semi, stmt', {"before": 'AnyJSAnnot', "semi": 'AnyJSSemi', "stmt": 'JSStatement', "return": 'JSStatement'})  #303 (line in Coconut source)
    def _branch(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #303 (line in Coconut source)
        """What's after if or else."""  #303 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #303 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #303 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #303 (line in Coconut source)
        if not _coconut_match_check_10:  #306 (line in Coconut source)
            if _coconut_match_args_len == 3:  #306 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[2]  #306 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_95, JSStatementBlock if TYPE_CHECKING or _coconut_type(JSStatementBlock) is _coconut_type else _coconut_checkable(JSStatementBlock)):  #306 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_match_fields(_coconut_match_temp_95, JSStatementBlock, 'JSStatementBlock', 4)  # type: _coconut_matched_fields  #306 (line in Coconut source)
                    if _coconut_match_temp_96 is not None:  #306 (line in Coconut source)
                        _coconut_match_temp_97 = _coconut_match_temp_96[1]  #306 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_97, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_97, _coconut.list) or _coconut.isinstance(_coconut_match_temp_97, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_97, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_97) == 0):  #306 (line in Coconut source)
                            if not _coconut_match_kwargs:  #306 (line in Coconut source)
                                _coconut_match_check_10 = True  #306 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_96 is None:  #306 (line in Coconut source)
                        _coconut_match_check_10 = None  #306 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_95, JSStatementBlock, 'JSStatementBlock', 4, ())  #306 (line in Coconut source)
            if _coconut_match_check_10:  #306 (line in Coconut source)
                if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_97, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_97, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_97, _coconut.str_like_types)):  #306 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, _, JSStatementBlock(_, [], _, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #306 (line in Coconut source)

                return _coconut_tail_call_of(JSEmptyStatement)(_EMPTY)  #306 (line in Coconut source)

        if not _coconut_match_check_10:  #307 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("before" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("semi" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("stmt" in _coconut_match_kwargs)):  #307 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("before")  #307 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("semi")  #307 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("stmt")  #307 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_temp_98  #307 (line in Coconut source)
                _coconut_match_set_name_semi = _coconut_match_temp_99  #307 (line in Coconut source)
                _coconut_match_set_name_stmt = _coconut_match_temp_100  #307 (line in Coconut source)
                if not _coconut_match_kwargs:  #307 (line in Coconut source)
                    _coconut_match_check_10 = True  #307 (line in Coconut source)
            if _coconut_match_check_10:  #307 (line in Coconut source)
                before = _coconut_match_set_name_before  #307 (line in Coconut source)
                semi = _coconut_match_set_name_semi  #307 (line in Coconut source)
                stmt = _coconut_match_set_name_stmt  #307 (line in Coconut source)

                return _coconut_tail_call_of(_statement)(before, semi, stmt)  #307 (line in Coconut source)



        if not _coconut_match_check_10:  #303 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _branch', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_10 is None and _coconut_match_left_out_5)  #303 (line in Coconut source)




if TYPE_CHECKING:  #310 (line in Coconut source)
    @_coconut_tco  #310 (line in Coconut source)
    def _in_braces(stmt: JSStatement) -> JSStatement:  #310 (line in Coconut source)

        _coconut_case_fields_30 = _coconut_match_fields(None, JSStatementBlock, 'JSStatementBlock', 4)  # type: _coconut_matched_fields  #312 (line in Coconut source)
        if _coconut.isinstance(stmt, JSStatementBlock):  #312 (line in Coconut source)
            stmts = _coconut.data_fields_tuple(_coconut.fields_of(JSStatementBlock)(stmt))[1]  #312 (line in Coconut source)
            return JSStatementBlock(  #312 (line in Coconut source)
                _EMPTY, _statements(_NO_SEMI, stmts), _EMPTY, _NO_SEMI)  #313 (line in Coconut source)
        return _in_braces(JSStatementBlock(_EMPTY, [stmt,], _EMPTY, _NO_SEMI))  #315 (line in Coconut source)


else:  #310 (line in Coconut source)
    @_coconut_tco  #310 (line in Coconut source)
    @_coconut_match_params('0 stmt', {"stmt": 'JSStatement', "return": 'JSStatement'})  #310 (line in Coconut source)
    def _in_braces(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #310 (line in Coconut source)

        while True:  #310 (line in Coconut source)
            _coconut_match_check_11 = False  # type: _coconut.bool  #310 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #310 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #310 (line in Coconut source)
            if not _coconut_match_check_11:  #312 (line in Coconut source)
                if _coconut_match_args_len == 1:  #312 (line in Coconut source)
                    _coconut_match_temp_101 = _coconut_match_args[0]  #312 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_101, JSStatementBlock if TYPE_CHECKING or _coconut_type(JSStatementBlock) is _coconut_type else _coconut_checkable(JSStatementBlock)):  #312 (line in Coconut source)
                        _coconut_match_temp_102 = _coconut_match_fields(_coconut_match_temp_101, JSStatementBlock, 'JSStatementBlock', 4)  # type: _coconut_matched_fields  #312 (line in Coconut source)
                        if _coconut_match_temp_102 is not None:  #312 (line in Coconut source)
                            _coconut_match_set_name_stmts = _coconut_match_temp_102[1]  #312 (line in Coconut source)
                            if not _coconut_match_kwargs:  #312 (line in Coconut source)
                                _coconut_match_check_11 = True  #312 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_102 is None:  #312 (line in Coconut source)
                            _coconut_match_check_11 = None  #312 (line in Coconut source)
                            _coconut_match_left_out_6 = (_coconut_match_temp_101, JSStatementBlock, 'JSStatementBlock', 4, ())  #312 (line in Coconut source)
                if _coconut_match_check_11:  #312 (line in Coconut source)
                    stmts = _coconut_match_set_name_stmts  #312 (line in Coconut source)

                    return _coconut_tail_call_of(JSStatementBlock)(  #312 (line in Coconut source)
                        _EMPTY, _statements(_NO_SEMI, stmts), _EMPTY, _NO_SEMI)  #313 (line in Coconut source)

            if not _coconut_match_check_11:  #315 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("stmt" in _coconut_match_kwargs)):  #315 (line in Coconut source)
                    _coconut_match_temp_103 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("stmt")  #315 (line in Coconut source)
                    _coconut_match_set_name_stmt = _coconut_match_temp_103  #315 (line in Coconut source)
                    if not _coconut_match_kwargs:  #315 (line in Coconut source)
                        _coconut_match_check_11 = True  #315 (line in Coconut source)
                if _coconut_match_check_11:  #315 (line in Coconut source)
                    stmt = _coconut_match_set_name_stmt  #315 (line in Coconut source)

                    try:  #315 (line in Coconut source)
                        _coconut_tre_check_0 = _in_braces is _coconut_recursive_func_1  #315 (line in Coconut source)
                    except _coconut.NameError:  #315 (line in Coconut source)
                        _coconut_tre_check_0 = False  #315 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #315 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (JSStatementBlock(_EMPTY, [stmt,], _EMPTY, _NO_SEMI),), {}  #315 (line in Coconut source)
                        continue  #315 (line in Coconut source)
                    else:  #315 (line in Coconut source)
                        return _coconut_tail_call_of(_in_braces)(JSStatementBlock(_EMPTY, [stmt,], _EMPTY, _NO_SEMI))  #315 (line in Coconut source)




            if not _coconut_match_check_11:  #310 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _in_braces', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_11 is None and _coconut_match_left_out_6)  #310 (line in Coconut source)
            return None  #310 (line in Coconut source)

    _coconut_recursive_func_1 = _in_braces  #310 (line in Coconut source)



if TYPE_CHECKING:  #318 (line in Coconut source)
    @_coconut_tco  #318 (line in Coconut source)
    def _arrow_body(stmt: JSStatement) -> JSStatement:  #318 (line in Coconut source)
        """What's after an arrow, whose braces say that it gives nothing."""  #318 (line in Coconut source)

        _coconut_case_fields_31 = _coconut_match_fields(None, JSStatementBlock, 'JSStatementBlock', 4)  # type: _coconut_matched_fields  #321 (line in Coconut source)
        if _coconut.isinstance(stmt, JSStatementBlock):  #321 (line in Coconut source)
            _coconut_case_stmt_2 = stmt  #321 (line in Coconut source)
            return _in_braces(_coconut_case_stmt_2)  #321 (line in Coconut source)
        return _statement(_EMPTY, _NO_SEMI, stmt)  #322 (line in Coconut source)


else:  #318 (line in Coconut source)
    @_coconut_tco  #318 (line in Coconut source)
    @_coconut_match_params('0 stmt', {"stmt": 'JSStatement', "return": 'JSStatement'})  #318 (line in Coconut source)
    def _arrow_body(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #318 (line in Coconut source)
        """What's after an arrow, whose braces say that it gives nothing."""  #318 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #318 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #318 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #318 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #318 (line in Coconut source)
        if not _coconut_match_check_12:  #321 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #321 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("stmt" in _coconut_match_kwargs)):  #321 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("stmt")  #321 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_104, JSStatementBlock if TYPE_CHECKING or _coconut_type(JSStatementBlock) is _coconut_type else _coconut_checkable(JSStatementBlock)):  #321 (line in Coconut source)
                    _coconut_match_set_name_stmt = _coconut_match_temp_104  #321 (line in Coconut source)
                    _coconut_match_temp_105 = _coconut_match_fields(_coconut_match_temp_104, JSStatementBlock, 'JSStatementBlock', 4)  # type: _coconut_matched_fields  #321 (line in Coconut source)
                    if _coconut_match_temp_105 is not None:  #321 (line in Coconut source)
                        if not _coconut_match_kwargs:  #321 (line in Coconut source)
                            _coconut_match_check_12 = True  #321 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_105 is None:  #321 (line in Coconut source)
                        _coconut_match_check_12 = None  #321 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_104, JSStatementBlock, 'JSStatementBlock', 4, ())  #321 (line in Coconut source)
            if _coconut_match_check_12:  #321 (line in Coconut source)
                stmt = _coconut_match_set_name_stmt  #321 (line in Coconut source)

                return _coconut_tail_call_of(_in_braces)(stmt)  #321 (line in Coconut source)

        if not _coconut_match_check_12:  #322 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #322 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("stmt" in _coconut_match_kwargs)):  #322 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("stmt")  #322 (line in Coconut source)
                _coconut_match_set_name_stmt = _coconut_match_temp_106  #322 (line in Coconut source)
                if not _coconut_match_kwargs:  #322 (line in Coconut source)
                    _coconut_match_check_12 = True  #322 (line in Coconut source)
            if _coconut_match_check_12:  #322 (line in Coconut source)
                stmt = _coconut_match_set_name_stmt  #322 (line in Coconut source)

                return _coconut_tail_call_of(_statement)(_EMPTY, _NO_SEMI, stmt)  #322 (line in Coconut source)



        if not _coconut_match_check_12:  #318 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _arrow_body', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_12 is None and _coconut_match_left_out_7)  #318 (line in Coconut source)




if TYPE_CHECKING:  #325 (line in Coconut source)
    def _is_empty(stmt: JSStatement) -> bool:  #325 (line in Coconut source)

        _coconut_case_fields_32 = _coconut_match_fields(None, JSStatementBlock, 'JSStatementBlock', 4)  # type: _coconut_matched_fields  #327 (line in Coconut source)
        _coconut_case_fields_33 = _coconut_match_fields(None, JSEmptyStatement, 'JSEmptyStatement', 1)  # type: _coconut_matched_fields  #327 (line in Coconut source)
        if (_coconut.isinstance(stmt, JSStatementBlock) or _coconut.isinstance(stmt, JSEmptyStatement)) and _coconut.bool():  #327 (line in Coconut source)
            return True  #327 (line in Coconut source)
        return False  #328 (line in Coconut source)


else:  #325 (line in Coconut source)
    @_coconut_match_params('1 stmt', {"stmt": 'JSStatement', "return": 'bool'})  #325 (line in Coconut source)
    def _is_empty(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #325 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #325 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #325 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #325 (line in Coconut source)
        if not _coconut_match_check_13:  #327 (line in Coconut source)
            if _coconut_match_args_len == 1:  #327 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[0]  #327 (line in Coconut source)
                if not _coconut_match_kwargs:  #327 (line in Coconut source)
                    _coconut_match_check_13 = True  #327 (line in Coconut source)
            _coconut_match_temp_108 = False  #327 (line in Coconut source)
            if _coconut_match_check_13:  #327 (line in Coconut source)
                _coconut_match_check_13 = False  #327 (line in Coconut source)
                if not _coconut_match_check_13:  #327 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_107, JSStatementBlock if TYPE_CHECKING or _coconut_type(JSStatementBlock) is _coconut_type else _coconut_checkable(JSStatementBlock)):  #327 (line in Coconut source)
                        _coconut_match_temp_109 = _coconut_match_fields(_coconut_match_temp_107, JSStatementBlock, 'JSStatementBlock', 4)  # type: _coconut_matched_fields  #327 (line in Coconut source)
                        if _coconut_match_temp_109 is not None:  #327 (line in Coconut source)
                            _coconut_match_temp_110 = _coconut_match_temp_109[1]  #327 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_110, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_110, _coconut.list) or _coconut.isinstance(_coconut_match_temp_110, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_110, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_110) == 0):  #327 (line in Coconut source)
                                _coconut_match_check_13 = True  #327 (line in Coconut source)
                    if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_110, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_110, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_110, _coconut.str_like_types)):  #327 (line in Coconut source)
                        _coconut_match_temp_108 = True  #327 (line in Coconut source)

                if not _coconut_match_check_13:  #327 (line in Coconut source)
                    _coconut_match_temp_111 = _coconut_match_temp_107  #327 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_111, JSEmptyStatement if TYPE_CHECKING or _coconut_type(JSEmptyStatement) is _coconut_type else _coconut_checkable(JSEmptyStatement)):  #327 (line in Coconut source)
                        _coconut_match_temp_112 = _coconut_match_fields(_coconut_match_temp_111, JSEmptyStatement, 'JSEmptyStatement', 1)  # type: _coconut_matched_fields  #327 (line in Coconut source)
                        if _coconut_match_temp_112 is not None:  #327 (line in Coconut source)
                            _coconut_match_check_13 = True  #327 (line in Coconut source)

            if _coconut_match_check_13:  #327 (line in Coconut source)
                if _coconut_match_check_13 and not TYPE_CHECKING and (_coconut_match_temp_108):  #327 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(JSStatementBlock(_, [], _, _) or JSEmptyStatement(_))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #327 (line in Coconut source)

                return True  #327 (line in Coconut source)

        if not _coconut_match_check_13:  #328 (line in Coconut source)
            if _coconut_match_args_len == 1:  #328 (line in Coconut source)
                if not _coconut_match_kwargs:  #328 (line in Coconut source)
                    _coconut_match_check_13 = True  #328 (line in Coconut source)
            if _coconut_match_check_13:  #328 (line in Coconut source)

                return False  #328 (line in Coconut source)



        if _coconut_match_check_13 is False:  #325 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_empty', _coconut_match_args, _coconut_match_kwargs)  #325 (line in Coconut source)




def _statements(last: AnyJSSemi, stmts: _coconut.typing.Sequence[JSStatement]) -> T.List[JSStatement]:  #331 (line in Coconut source)
    """Statements, with a semicolon after each, and what's given after the last."""  #332 (line in Coconut source)
    _coconut_where_kept_0 = [  #347 (line in Coconut source)
        _one_statement([stmt for _, stmt in same])  #348 (line in Coconut source)
        for _, same in groupby(enumerate(_flattened(stmts)), lambda x: _kind_of(*x))]  #349 (line in Coconut source)


    return [  #333 (line in Coconut source)
        _statement(  #334 (line in Coconut source)
            _NEW_LINE if i and (isinstance)(stmt, JSFunction) and  #335 (line in Coconut source)
            (isinstance)(  #337 (line in Coconut source)
            _coconut_where_kept_0[  #335 (line in Coconut source)
                i - 1],  #336 (line in Coconut source)
            JSFunction) else _EMPTY,  #337 (line in Coconut source)
            last if i == len(_coconut_where_kept_0) - 1  #338 (line in Coconut source)
            else _NO_SEMI if (isinstance)(stmt, JSFunction) and  #339 (line in Coconut source)
            (isinstance)(  #341 (line in Coconut source)
            _coconut_where_kept_0[  #339 (line in Coconut source)
                i + 1],  #340 (line in Coconut source)
            JSFunction)  #341 (line in Coconut source)
            else _SEMI,  #342 (line in Coconut source)
            stmt)  #343 (line in Coconut source)
        for i, stmt in enumerate(_coconut_where_kept_0)]  #345 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_statements)  #331 (line in Coconut source)


def _flattened(stmts: _coconut.typing.Sequence[JSStatement]) -> T.List[JSStatement]:  #353 (line in Coconut source)
    """Statements, with those of blocks that needn't be blocks instead of them."""  #354 (line in Coconut source)
    return [  #355 (line in Coconut source)
        x  #356 (line in Coconut source)
        for stmt in stmts  #357 (line in Coconut source)
        if not _is_empty(stmt)  #358 (line in Coconut source)
        for x in (  #359 (line in Coconut source)
            _flattened(stmt.stmts)  #360 (line in Coconut source)
            if (isinstance)(stmt, JSStatementBlock)  #361 (line in Coconut source)
            and not any(((isinstance)(s, _DECLARATIONS) for s in stmt.stmts))  #362 (line in Coconut source)
            else [stmt,])]  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flattened)  #353 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def _kind_of(i: int, stmt: JSStatement) -> T.Any:  #368 (line in Coconut source)
    """What statements that can be one have in common."""  #369 (line in Coconut source)
    if (isinstance)(stmt, (JSVariable, JSConstant)):  #370 (line in Coconut source)
        return _coconut_tail_call_of(type)(stmt)  #370 (line in Coconut source)
    return i  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kind_of)  #368 (line in Coconut source)


@_coconut_tco  #373 (line in Coconut source)
def _one_statement(stmts: _coconut.typing.Sequence[T.Any]) -> JSStatement:  #373 (line in Coconut source)
    """Declarations after one another as one."""  #374 (line in Coconut source)
    if len(stmts) == 1:  #375 (line in Coconut source)
        return stmts[0]  #375 (line in Coconut source)
    return _coconut_tail_call_of(type(stmts[0]))(  #375 (line in Coconut source)
        stmts[0].annot, reduce(_joined, [stmt.decls for stmt in stmts]), _NO_SEMI)  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one_statement)  #373 (line in Coconut source)


@_coconut_tco  #380 (line in Coconut source)
def _joined(  #380 (line in Coconut source)
    xs: JSCommaList[JSExpression],  #381 (line in Coconut source)
    ys: JSCommaList[JSExpression]  #382 (line in Coconut source)
    ) -> JSCommaList[JSExpression]:  #383 (line in Coconut source)
    return _coconut_tail_call_of(reduce)(lambda done, y: JSLCons(done, _EMPTY, y), fromCommaList(ys), xs)  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #380 (line in Coconut source)


def _cases(parts: _coconut.typing.Sequence[JSSwitchParts]) -> T.List[JSSwitchParts]:  #387 (line in Coconut source)
    return [_case(_NO_SEMI if i == len(parts) - 1 else _SEMI, part)  #388 (line in Coconut source)
        for i, part in enumerate(parts)]  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cases)  #387 (line in Coconut source)


if TYPE_CHECKING:  #393 (line in Coconut source)
    @_coconut_tco  #393 (line in Coconut source)
    def _case(last: AnyJSSemi, part: JSSwitchParts) -> JSSwitchParts:  #393 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #393 (line in Coconut source)
            if _coconut.isinstance(part, _coconut.unhandled_data_type(JSCase, 4)[0] or JSCase) or _coconut.isinstance(part, _coconut.unhandled_data_type(JSDefault, 3)[0] or JSDefault):  #393 (line in Coconut source)
                pass  #393 (line in Coconut source)
            else:  #393 (line in Coconut source)
                _coconut.match_must_be_total(part)  #393 (line in Coconut source)
        _coconut_case_fields_34 = _coconut_match_fields(None, JSCase, 'JSCase', 4)  # type: _coconut_matched_fields  #395 (line in Coconut source)
        _coconut_case_fields_35 = _coconut_match_fields(None, JSDefault, 'JSDefault', 3)  # type: _coconut_matched_fields  #398 (line in Coconut source)
        if _coconut.isinstance(part, JSCase):  #395 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(JSCase)(part))[1]  #395 (line in Coconut source)
            _coconut_case_stmts_0 = _coconut.data_fields_tuple(_coconut.fields_of(JSCase)(part))[3]  #395 (line in Coconut source)
            return JSCase(  #395 (line in Coconut source)
                _EMPTY, _fix(_SPACE, e), _EMPTY, _statements(last, _coconut_case_stmts_0))  #396 (line in Coconut source)
        if _coconut.isinstance(part, JSDefault):  #398 (line in Coconut source)
            _coconut_case_stmts_1 = _coconut.data_fields_tuple(_coconut.fields_of(JSDefault)(part))[2]  #398 (line in Coconut source)
            return JSDefault(  #398 (line in Coconut source)
                _EMPTY, _EMPTY, _statements(last, _coconut_case_stmts_1))  #399 (line in Coconut source)


        # Modules:


        raise _coconut.NotImplementedError  #393 (line in Coconut source)
else:  #393 (line in Coconut source)
    @_coconut_tco  #393 (line in Coconut source)
    @_coconut_match_params('2 last, part', {"last": 'AnyJSSemi', "part": 'JSSwitchParts', "return": 'JSSwitchParts'})  #393 (line in Coconut source)
    def _case(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #393 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #393 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #393 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #393 (line in Coconut source)
        if not _coconut_match_check_14:  #395 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("last" not in _coconut_match_kwargs):  #395 (line in Coconut source)
                _coconut_match_set_name_last = _coconut_match_args[0]  #395 (line in Coconut source)
                _coconut_match_temp_113 = _coconut_match_args[1]  #395 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_113, JSCase if TYPE_CHECKING or _coconut_type(JSCase) is _coconut_type else _coconut_checkable(JSCase)):  #395 (line in Coconut source)
                    _coconut_match_temp_114 = _coconut_match_fields(_coconut_match_temp_113, JSCase, 'JSCase', 4)  # type: _coconut_matched_fields  #395 (line in Coconut source)
                    if _coconut_match_temp_114 is not None:  #395 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_114[1]  #395 (line in Coconut source)
                        _coconut_match_set_name_stmts = _coconut_match_temp_114[3]  #395 (line in Coconut source)
                        if not _coconut_match_kwargs:  #395 (line in Coconut source)
                            _coconut_match_check_14 = True  #395 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_114 is None:  #395 (line in Coconut source)
                        _coconut_match_check_14 = None  #395 (line in Coconut source)
                        _coconut_match_left_out_8 = (_coconut_match_temp_113, JSCase, 'JSCase', 4, ())  #395 (line in Coconut source)
            if _coconut_match_check_14:  #395 (line in Coconut source)
                last = _coconut_match_set_name_last  #395 (line in Coconut source)
                e = _coconut_match_set_name_e  #395 (line in Coconut source)
                stmts = _coconut_match_set_name_stmts  #395 (line in Coconut source)

                return _coconut_tail_call_of(JSCase)(  #395 (line in Coconut source)
                    _EMPTY, _fix(_SPACE, e), _EMPTY, _statements(last, stmts))  #396 (line in Coconut source)

        if not _coconut_match_check_14:  #398 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("last" not in _coconut_match_kwargs):  #398 (line in Coconut source)
                _coconut_match_set_name_last = _coconut_match_args[0]  #398 (line in Coconut source)
                _coconut_match_temp_115 = _coconut_match_args[1]  #398 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_115, JSDefault if TYPE_CHECKING or _coconut_type(JSDefault) is _coconut_type else _coconut_checkable(JSDefault)):  #398 (line in Coconut source)
                    _coconut_match_temp_116 = _coconut_match_fields(_coconut_match_temp_115, JSDefault, 'JSDefault', 3)  # type: _coconut_matched_fields  #398 (line in Coconut source)
                    if _coconut_match_temp_116 is not None:  #398 (line in Coconut source)
                        _coconut_match_set_name_stmts = _coconut_match_temp_116[2]  #398 (line in Coconut source)
                        if not _coconut_match_kwargs:  #398 (line in Coconut source)
                            _coconut_match_check_14 = True  #398 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_116 is None:  #398 (line in Coconut source)
                        _coconut_match_check_14 = None  #398 (line in Coconut source)
                        _coconut_match_left_out_8 = (_coconut_match_temp_115, JSDefault, 'JSDefault', 3, ())  #398 (line in Coconut source)
            if _coconut_match_check_14:  #398 (line in Coconut source)
                last = _coconut_match_set_name_last  #398 (line in Coconut source)
                stmts = _coconut_match_set_name_stmts  #398 (line in Coconut source)

                return _coconut_tail_call_of(JSDefault)(  #398 (line in Coconut source)
                    _EMPTY, _EMPTY, _statements(last, stmts))  #399 (line in Coconut source)






        if not _coconut_match_check_14:  #393 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _case', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_14 is None and _coconut_match_left_out_8)  #393 (line in Coconut source)




def _module(items: _coconut.typing.Sequence[JSModuleItem]) -> T.List[JSModuleItem]:  #406 (line in Coconut source)
    """Everything in a module, with semicolons between."""  #407 (line in Coconut source)
    _coconut_where_kept_1 = [  #412 (line in Coconut source)
        x for x in items  #413 (line in Coconut source)
        if not ((isinstance)(x, JSModuleStatementListItem) and _is_empty(x.stmt))]  #414 (line in Coconut source)


    return [  #408 (line in Coconut source)
        _module_item(_NO_SEMI if i == len(_coconut_where_kept_1) - 1 else _SEMI, item)  #409 (line in Coconut source)
        for i, item in enumerate(_coconut_where_kept_1)]  #410 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_module)  #406 (line in Coconut source)


if TYPE_CHECKING:  #418 (line in Coconut source)
    @_coconut_tco  #418 (line in Coconut source)
    def _module_item(semi: AnyJSSemi, item: JSModuleItem) -> JSModuleItem:  #418 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #418 (line in Coconut source)
            if _coconut.isinstance(item, _coconut.unhandled_data_type(JSModuleStatementListItem, 1)[0] or JSModuleStatementListItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(JSModuleImportDeclaration, 2)[0] or JSModuleImportDeclaration) or _coconut.isinstance(item, _coconut.unhandled_data_type(JSModuleExportDeclaration, 2)[0] or JSModuleExportDeclaration):  #418 (line in Coconut source)
                pass  #418 (line in Coconut source)
            else:  #418 (line in Coconut source)
                _coconut.match_must_be_total(item)  #418 (line in Coconut source)
        _coconut_case_fields_36 = _coconut_match_fields(None, JSModuleStatementListItem, 'JSModuleStatementListItem', 1)  # type: _coconut_matched_fields  #420 (line in Coconut source)
        _coconut_case_fields_37 = _coconut_match_fields(None, JSModuleImportDeclaration, 'JSModuleImportDeclaration', 2)  # type: _coconut_matched_fields  #423 (line in Coconut source)
        _coconut_case_fields_38 = _coconut_match_fields(None, JSModuleExportDeclaration, 'JSModuleExportDeclaration', 2)  # type: _coconut_matched_fields  #427 (line in Coconut source)
        if _coconut.isinstance(item, JSModuleStatementListItem):  #420 (line in Coconut source)
            stmt = _coconut.data_fields_tuple(_coconut.fields_of(JSModuleStatementListItem)(item))[0]  #420 (line in Coconut source)
            return JSModuleStatementListItem(  #420 (line in Coconut source)
                _statement(_EMPTY, semi, stmt))  #421 (line in Coconut source)
        if _coconut.isinstance(item, JSModuleImportDeclaration):  #423 (line in Coconut source)
            _coconut_case_decl_0 = _coconut.data_fields_tuple(_coconut.fields_of(JSModuleImportDeclaration)(item))[1]  #423 (line in Coconut source)
            return JSModuleImportDeclaration(  #424 (line in Coconut source)
                _EMPTY, T.cast(T.Any, _fix(_EMPTY, _coconut_case_decl_0))._replace(semi=semi))  #425 (line in Coconut source)
        if _coconut.isinstance(item, JSModuleExportDeclaration):  #427 (line in Coconut source)
            _coconut_case_decl_1 = _coconut.data_fields_tuple(_coconut.fields_of(JSModuleExportDeclaration)(item))[1]  #427 (line in Coconut source)
            return JSModuleExportDeclaration(  #428 (line in Coconut source)
                _EMPTY, T.cast(T.Any, _fix(_EMPTY, _coconut_case_decl_1))._replace(semi=semi))  #429 (line in Coconut source)


        raise _coconut.NotImplementedError  #418 (line in Coconut source)
else:  #418 (line in Coconut source)
    @_coconut_tco  #418 (line in Coconut source)
    @_coconut_match_params('2 semi, item', {"semi": 'AnyJSSemi', "item": 'JSModuleItem', "return": 'JSModuleItem'})  #418 (line in Coconut source)
    def _module_item(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #418 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #418 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #418 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #418 (line in Coconut source)
        if not _coconut_match_check_15:  #420 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("semi" not in _coconut_match_kwargs):  #420 (line in Coconut source)
                _coconut_match_set_name_semi = _coconut_match_args[0]  #420 (line in Coconut source)
                _coconut_match_temp_117 = _coconut_match_args[1]  #420 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_117, JSModuleStatementListItem if TYPE_CHECKING or _coconut_type(JSModuleStatementListItem) is _coconut_type else _coconut_checkable(JSModuleStatementListItem)):  #420 (line in Coconut source)
                    _coconut_match_temp_118 = _coconut_match_fields(_coconut_match_temp_117, JSModuleStatementListItem, 'JSModuleStatementListItem', 1)  # type: _coconut_matched_fields  #420 (line in Coconut source)
                    if _coconut_match_temp_118 is not None:  #420 (line in Coconut source)
                        _coconut_match_set_name_stmt = _coconut_match_temp_118[0]  #420 (line in Coconut source)
                        if not _coconut_match_kwargs:  #420 (line in Coconut source)
                            _coconut_match_check_15 = True  #420 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_118 is None:  #420 (line in Coconut source)
                        _coconut_match_check_15 = None  #420 (line in Coconut source)
                        _coconut_match_left_out_9 = (_coconut_match_temp_117, JSModuleStatementListItem, 'JSModuleStatementListItem', 1, ())  #420 (line in Coconut source)
            if _coconut_match_check_15:  #420 (line in Coconut source)
                semi = _coconut_match_set_name_semi  #420 (line in Coconut source)
                stmt = _coconut_match_set_name_stmt  #420 (line in Coconut source)

                return _coconut_tail_call_of(JSModuleStatementListItem)(  #420 (line in Coconut source)
                    _statement(_EMPTY, semi, stmt))  #421 (line in Coconut source)

        if not _coconut_match_check_15:  #423 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("semi" not in _coconut_match_kwargs):  #423 (line in Coconut source)
                _coconut_match_set_name_semi = _coconut_match_args[0]  #423 (line in Coconut source)
                _coconut_match_temp_119 = _coconut_match_args[1]  #423 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_119, JSModuleImportDeclaration if TYPE_CHECKING or _coconut_type(JSModuleImportDeclaration) is _coconut_type else _coconut_checkable(JSModuleImportDeclaration)):  #423 (line in Coconut source)
                    _coconut_match_temp_120 = _coconut_match_fields(_coconut_match_temp_119, JSModuleImportDeclaration, 'JSModuleImportDeclaration', 2)  # type: _coconut_matched_fields  #423 (line in Coconut source)
                    if _coconut_match_temp_120 is not None:  #423 (line in Coconut source)
                        _coconut_match_set_name_decl = _coconut_match_temp_120[1]  #423 (line in Coconut source)
                        if not _coconut_match_kwargs:  #423 (line in Coconut source)
                            _coconut_match_check_15 = True  #423 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_120 is None:  #423 (line in Coconut source)
                        _coconut_match_check_15 = None  #423 (line in Coconut source)
                        _coconut_match_left_out_9 = (_coconut_match_temp_119, JSModuleImportDeclaration, 'JSModuleImportDeclaration', 2, ())  #423 (line in Coconut source)
            if _coconut_match_check_15:  #423 (line in Coconut source)
                semi = _coconut_match_set_name_semi  #423 (line in Coconut source)
                decl = _coconut_match_set_name_decl  #423 (line in Coconut source)

                return _coconut_tail_call_of(JSModuleImportDeclaration)(  #424 (line in Coconut source)
                    _EMPTY, T.cast(T.Any, _fix(_EMPTY, decl))._replace(semi=semi))  #425 (line in Coconut source)

        if not _coconut_match_check_15:  #427 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("semi" not in _coconut_match_kwargs):  #427 (line in Coconut source)
                _coconut_match_set_name_semi = _coconut_match_args[0]  #427 (line in Coconut source)
                _coconut_match_temp_121 = _coconut_match_args[1]  #427 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_121, JSModuleExportDeclaration if TYPE_CHECKING or _coconut_type(JSModuleExportDeclaration) is _coconut_type else _coconut_checkable(JSModuleExportDeclaration)):  #427 (line in Coconut source)
                    _coconut_match_temp_122 = _coconut_match_fields(_coconut_match_temp_121, JSModuleExportDeclaration, 'JSModuleExportDeclaration', 2)  # type: _coconut_matched_fields  #427 (line in Coconut source)
                    if _coconut_match_temp_122 is not None:  #427 (line in Coconut source)
                        _coconut_match_set_name_decl = _coconut_match_temp_122[1]  #427 (line in Coconut source)
                        if not _coconut_match_kwargs:  #427 (line in Coconut source)
                            _coconut_match_check_15 = True  #427 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_122 is None:  #427 (line in Coconut source)
                        _coconut_match_check_15 = None  #427 (line in Coconut source)
                        _coconut_match_left_out_9 = (_coconut_match_temp_121, JSModuleExportDeclaration, 'JSModuleExportDeclaration', 2, ())  #427 (line in Coconut source)
            if _coconut_match_check_15:  #427 (line in Coconut source)
                semi = _coconut_match_set_name_semi  #427 (line in Coconut source)
                decl = _coconut_match_set_name_decl  #427 (line in Coconut source)

                return _coconut_tail_call_of(JSModuleExportDeclaration)(  #428 (line in Coconut source)
                    _EMPTY, T.cast(T.Any, _fix(_EMPTY, decl))._replace(semi=semi))  #429 (line in Coconut source)



        if not _coconut_match_check_15:  #418 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _module_item', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_15 is None and _coconut_match_left_out_9)  #418 (line in Coconut source)




__all__ = [  #433 (line in Coconut source)
    "minifyJS",]  #434 (line in Coconut source)
