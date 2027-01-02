#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x10f781ff

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Language/JavaScript/Parser/Parser.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.JavaScript.Parser.Parser: parsing programs and modules.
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



from prelude.base.io import IO  #5 (line in Coconut source)
from prelude.base.show import show  #6 (line in Coconut source)
from prelude.base.types import Either  #7 (line in Coconut source)
from prelude.base.types import Left  #7 (line in Coconut source)
from prelude.base.types import Right  #7 (line in Coconut source)
from prelude.base.types import error  #7 (line in Coconut source)
from prelude.Language.JavaScript.Parser import Grammar7  #8 (line in Coconut source)
from prelude.Language.JavaScript.Parser.AST import JSAST  #9 (line in Coconut source)
from prelude.Language.JavaScript.Parser.AST import showStripped  #9 (line in Coconut source)


@_coconut_tco  #12 (line in Coconut source)
def parseUsing(  #12 (line in Coconut source)
    parser: _coconut.typing.Callable[[str], Either[str, JSAST]],  #13 (line in Coconut source)
    source: str,  #14 (line in Coconut source)
    _srcName: str  #15 (line in Coconut source)
    ) -> Either[str, JSAST]:  #16 (line in Coconut source)
    """
    parseUsing :: Alex JSAST -> String -> String -> Either String JSAST
    -- with one of Grammar7's parsers
    """  #20 (line in Coconut source)
    return _coconut_tail_call_of(parser)(source)  #21 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseUsing)  #12 (line in Coconut source)


@_coconut_tco  #24 (line in Coconut source)
def parse(source: str, srcName: str) -> Either[str, JSAST]:  #24 (line in Coconut source)
    """
    parse :: String -> String -> Either String JSAST
    -- a program, and its file's name, or what's wrong with it
    """  #28 (line in Coconut source)
    return _coconut_tail_call_of(parseUsing)(Grammar7.parseProgram, source, srcName)  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse)  #24 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def parseModule(source: str, srcName: str) -> Either[str, JSAST]:  #32 (line in Coconut source)
    """
    parseModule :: String -> String -> Either String JSAST
    -- the same for modules, which can import and export things
    """  #36 (line in Coconut source)
    return _coconut_tail_call_of(parseUsing)(Grammar7.parseModule, source, srcName)  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseModule)  #32 (line in Coconut source)


if TYPE_CHECKING:  #40 (line in Coconut source)
    @_coconut_tco  #40 (line in Coconut source)
    def _tree(result: Either[str, JSAST]) -> JSAST:  #40 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #40 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #40 (line in Coconut source)
                pass  #40 (line in Coconut source)
            else:  #40 (line in Coconut source)
                _coconut.match_must_be_total(result)  #40 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #42 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #43 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #42 (line in Coconut source)
            tree = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #42 (line in Coconut source)
            return tree  #42 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #43 (line in Coconut source)
            problem = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #43 (line in Coconut source)
            return error(problem)  #43 (line in Coconut source)


        raise _coconut.NotImplementedError  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    @_coconut_tco  #40 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[str, JSAST]', "return": 'JSAST'})  #40 (line in Coconut source)
    def _tree(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #40 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #40 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #40 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #40 (line in Coconut source)
        if not _coconut_match_check_0:  #42 (line in Coconut source)
            if _coconut_match_args_len == 1:  #42 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #42 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #42 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #42 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #42 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_1[0]  #42 (line in Coconut source)
                        if not _coconut_match_kwargs:  #42 (line in Coconut source)
                            _coconut_match_check_0 = True  #42 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #42 (line in Coconut source)
                        _coconut_match_check_0 = None  #42 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Right, 'Right', 1, ())  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #42 (line in Coconut source)

                return tree  #42 (line in Coconut source)

        if not _coconut_match_check_0:  #43 (line in Coconut source)
            if _coconut_match_args_len == 1:  #43 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #43 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #43 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #43 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #43 (line in Coconut source)
                        _coconut_match_set_name_problem = _coconut_match_temp_3[0]  #43 (line in Coconut source)
                        if not _coconut_match_kwargs:  #43 (line in Coconut source)
                            _coconut_match_check_0 = True  #43 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #43 (line in Coconut source)
                        _coconut_match_check_0 = None  #43 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Left, 'Left', 1, ())  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                problem = _coconut_match_set_name_problem  #43 (line in Coconut source)

                return _coconut_tail_call_of(error)(problem)  #43 (line in Coconut source)



        if not _coconut_match_check_0:  #40 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tree', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #40 (line in Coconut source)




@_coconut_tco  #46 (line in Coconut source)
def readJs(source: str) -> JSAST:  #46 (line in Coconut source)
    """
    readJs :: String -> JSAST
    -- a program, or an error if something's wrong with it
    """  #50 (line in Coconut source)
    return _coconut_tail_call_of(_tree)(parse(source, "src"))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readJs)  #46 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def readJsModule(source: str) -> JSAST:  #54 (line in Coconut source)
    """
    readJsModule :: String -> JSAST
    """  #57 (line in Coconut source)
    return _coconut_tail_call_of(_tree)(parseModule(source, "src"))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readJsModule)  #54 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def parseFile(path: str) -> IO[JSAST]:  #61 (line in Coconut source)
    """
    parseFile :: FilePath -> IO JSAST
    -- a file's program, in UTF-8 wherever this runs
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(parseFileUtf8)(path)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFile)  #61 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def parseFileUtf8(path: str) -> IO[JSAST]:  #69 (line in Coconut source)
    """
    parseFileUtf8 :: FilePath -> IO JSAST
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_parsed_file, path))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFileUtf8)  #69 (line in Coconut source)


def _parsed_file(path: str) -> JSAST:  #76 (line in Coconut source)
    with open(path, encoding="utf-8", newline="") as file:  #77 (line in Coconut source)
        return readJs(file.read())  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed_file)  #76 (line in Coconut source)


if TYPE_CHECKING:  #81 (line in Coconut source)
    def showStrippedMaybe(result: Either[str, JSAST]) -> str:  #81 (line in Coconut source)
        """
    showStrippedMaybe :: Show a => Either a JSAST -> String
    """  #81 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #81 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #81 (line in Coconut source)
                pass  #81 (line in Coconut source)
            else:  #81 (line in Coconut source)
                _coconut.match_must_be_total(result)  #81 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #86 (line in Coconut source)
            tree = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #86 (line in Coconut source)
            return f"Right ({showStripped(tree)})"  #86 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #87 (line in Coconut source)
            problem = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #87 (line in Coconut source)
            return f"Left ({show(problem)})"  #87 (line in Coconut source)


        raise _coconut.NotImplementedError  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[str, JSAST]', "return": 'str'})  #81 (line in Coconut source)
    def showStrippedMaybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #81 (line in Coconut source)
        """
    showStrippedMaybe :: Show a => Either a JSAST -> String
    """  #81 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #81 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #81 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
        if not _coconut_match_check_1:  #86 (line in Coconut source)
            if _coconut_match_args_len == 1:  #86 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #86 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Right, 'Right', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #86 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_5[0]  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_1 = True  #86 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #86 (line in Coconut source)
                        _coconut_match_check_1 = None  #86 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_4, Right, 'Right', 1, ())  #86 (line in Coconut source)
            if _coconut_match_check_1:  #86 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #86 (line in Coconut source)

                return f"Right ({showStripped(tree)})"  #86 (line in Coconut source)

        if not _coconut_match_check_1:  #87 (line in Coconut source)
            if _coconut_match_args_len == 1:  #87 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #87 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #87 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Left, 'Left', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #87 (line in Coconut source)
                        _coconut_match_set_name_problem = _coconut_match_temp_7[0]  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_1 = True  #87 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #87 (line in Coconut source)
                        _coconut_match_check_1 = None  #87 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, Left, 'Left', 1, ())  #87 (line in Coconut source)
            if _coconut_match_check_1:  #87 (line in Coconut source)
                problem = _coconut_match_set_name_problem  #87 (line in Coconut source)

                return f"Left ({show(problem)})"  #87 (line in Coconut source)



        if not _coconut_match_check_1:  #81 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def showStrippedMaybe', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #81 (line in Coconut source)




__all__ = [  #90 (line in Coconut source)
    "parse",  #91 (line in Coconut source)
    "parseFile",  #92 (line in Coconut source)
    "parseFileUtf8",  #93 (line in Coconut source)
    "parseModule",  #94 (line in Coconut source)
    "parseUsing",  #95 (line in Coconut source)
    "readJs",  #96 (line in Coconut source)
    "readJsModule",  #97 (line in Coconut source)
    "showStrippedMaybe"]  #98 (line in Coconut source)
