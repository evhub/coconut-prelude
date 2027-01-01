#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x92de6f9d

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Text/DocTemplates/Parser.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.DocTemplates.Parser: templates from text.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.classes import mconcat  #7 (line in Coconut source)
from prelude.base.classes import pure  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Nothing  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.Control.Monad import when  #10 (line in Coconut source)
from prelude.System.FilePath import replaceBaseName  #11 (line in Coconut source)
from prelude.System.FilePath import replaceFileName  #11 (line in Coconut source)
from prelude.System.FilePath import takeExtension  #11 (line in Coconut source)
from prelude.Text.DocLayout import BreakingSpace  #12 (line in Coconut source)
from prelude.Text.DocLayout import hcat  #12 (line in Coconut source)
from prelude.Text.DocLayout import literal  #12 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import Alignment  #13 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import AllButLast  #13 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import Block  #13 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import Border  #13 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import Centered  #13 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import Chomp  #13 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import Conditional  #13 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import Empty  #13 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import FirstItem  #13 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import Interpolate  #13 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import Iterate  #13 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import LastItem  #13 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import LeftAligned  #13 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import Literal  #13 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import Nested  #13 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import NoWrap  #13 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import Partial  #13 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import Pipe  #13 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import Rest  #13 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import Reverse  #13 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import RightAligned  #13 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import Template  #13 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import ToAlpha  #13 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import ToLength  #13 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import ToLowercase  #13 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import ToPairs  #13 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import ToRoman  #13 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import ToUppercase  #13 (line in Coconut source)
from prelude.Text.DocTemplates.Internal import Variable  #13 (line in Coconut source)
from prelude.Text.Parsec import anyChar  #44 (line in Coconut source)
from prelude.Text.Parsec import char  #44 (line in Coconut source)
from prelude.Text.Parsec import choice  #44 (line in Coconut source)
from prelude.Text.Parsec import digit  #44 (line in Coconut source)
from prelude.Text.Parsec import eof  #44 (line in Coconut source)
from prelude.Text.Parsec import getInput  #44 (line in Coconut source)
from prelude.Text.Parsec import getPosition  #44 (line in Coconut source)
from prelude.Text.Parsec import getState  #44 (line in Coconut source)
from prelude.Text.Parsec import incSourceColumn  #44 (line in Coconut source)
from prelude.Text.Parsec import initialPos  #44 (line in Coconut source)
from prelude.Text.Parsec import lazy  #44 (line in Coconut source)
from prelude.Text.Parsec import letter  #44 (line in Coconut source)
from prelude.Text.Parsec import lookAhead  #44 (line in Coconut source)
from prelude.Text.Parsec import many  #44 (line in Coconut source)
from prelude.Text.Parsec import many1  #44 (line in Coconut source)
from prelude.Text.Parsec import modifyState  #44 (line in Coconut source)
from prelude.Text.Parsec import noneOf  #44 (line in Coconut source)
from prelude.Text.Parsec import notFollowedBy  #44 (line in Coconut source)
from prelude.Text.Parsec import oneOf  #44 (line in Coconut source)
from prelude.Text.Parsec import option  #44 (line in Coconut source)
from prelude.Text.Parsec import optional  #44 (line in Coconut source)
from prelude.Text.Parsec import Parsec  #44 (line in Coconut source)
from prelude.Text.Parsec import parserFail  #44 (line in Coconut source)
from prelude.Text.Parsec import parserZero  #44 (line in Coconut source)
from prelude.Text.Parsec import putState  #44 (line in Coconut source)
from prelude.Text.Parsec import runParser  #44 (line in Coconut source)
from prelude.Text.Parsec import satisfy  #44 (line in Coconut source)
from prelude.Text.Parsec import setInput  #44 (line in Coconut source)
from prelude.Text.Parsec import setPosition  #44 (line in Coconut source)
from prelude.Text.Parsec import skipMany  #44 (line in Coconut source)
from prelude.Text.Parsec import SourcePos  #44 (line in Coconut source)
from prelude.Text.Parsec import space  #44 (line in Coconut source)
from prelude.Text.Parsec import string  #44 (line in Coconut source)
from prelude.Text.Parsec import try_  #44 (line in Coconut source)
from prelude.Text.Parsec import alphaNum  #44 (line in Coconut source)
from prelude.Text.Parsec import _coconut_op_U3c_U3f_U3e  #44 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a  #82 (line in Coconut source)
from prelude.base.operators import _coconut_op_U2a_U3e  #82 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #82 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U24  #82 (line in Coconut source)


class _State(_coconut.NamedTuple("_State", [("getPartial", '_coconut.typing.Callable[[str], str]'), ("templatePath", 'str'), ("partialNesting", 'int'), ("breakingSpaces", 'bool'), ("firstNonspace", 'SourcePos'), ("nestedCol", 'Maybe[int]'), ("insideDirective", 'bool')])):  #85 (line in Coconut source)
    """
    What the parser keeps track of: how to read a partial, the file that it's
    in and how many partials that's inside of, whether spaces are breakable,
    where the line's text starts, and the column that lines are nested at.
    """  #98 (line in Coconut source)


    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('getPartial', 'templatePath', 'partialNesting', 'breakingSpaces', 'firstNonspace', 'nestedCol', 'insideDirective')  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        getPartial: _coconut.typing.Callable[[str], str]  #85 (line in Coconut source)
        templatePath: str  #85 (line in Coconut source)
        partialNesting: int  #85 (line in Coconut source)
        breakingSpaces: bool  #85 (line in Coconut source)
        firstNonspace: SourcePos  #85 (line in Coconut source)
        nestedCol: Maybe[int]  #85 (line in Coconut source)
        insideDirective: bool  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPartial, templatePath, partialNesting, breakingSpaces, firstNonspace, nestedCol, insideDirective,) = _coconut.data_field_getters(7)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getPartial', 'templatePath', 'partialNesting', 'breakingSpaces', 'firstNonspace', 'nestedCol', 'insideDirective'))  #85 (line in Coconut source)

@_coconut_tco  #101 (line in Coconut source)
def _update(**changes: T.Any) -> Parsec[Unit]:  #101 (line in Coconut source)
    return _coconut_tail_call_of(modifyState)(_coconut.operator.methodcaller("_replace", **changes))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_update)  #101 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def compileTemplateWith(  #104 (line in Coconut source)
    getPartial: _coconut.typing.Callable[[str], str],  #105 (line in Coconut source)
    path: str,  #106 (line in Coconut source)
    template: str  #107 (line in Coconut source)
    ) -> Either[str, Template]:  #108 (line in Coconut source)
    """
    Compile a template, where getPartial(path) is the text of the partial in
    that file, which is next to the template's path. Haskell's compileTemplate
    gets them from a TemplateMonad; with const("") for getPartial, this is what
    it does in Identity.
    """  #114 (line in Coconut source)
    start = _State(getPartial, path, 1, False, initialPos(path), nothing, False)  #115 (line in Coconut source)
    _coconut_case_match_to_0 = runParser((_coconut_op_U3c_U2a)(_template, eof), start, path, template)  #116 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #117 (line in Coconut source)
    if TYPE_CHECKING:  #117 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #117 (line in Coconut source)
        _coconut_match_set_name_err = _coconut.unmatched  #117 (line in Coconut source)
        err = _coconut.unmatched  #117 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #117 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #117 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_0[0]  #117 (line in Coconut source)
            _coconut_case_match_check_0 = True  #117 (line in Coconut source)
    if _coconut_case_match_check_0:  #117 (line in Coconut source)
        err = _coconut_match_set_name_err  #117 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #117 (line in Coconut source)
        return _coconut_tail_call_of(Left)(str(err))  #118 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #119 (line in Coconut source)
        if TYPE_CHECKING:  #119 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #119 (line in Coconut source)
            _coconut_match_set_name_result = _coconut.unmatched  #119 (line in Coconut source)
            result = _coconut.unmatched  #119 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #119 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #119 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_1[0]  #119 (line in Coconut source)
                _coconut_case_match_check_0 = True  #119 (line in Coconut source)
        if _coconut_case_match_check_0:  #119 (line in Coconut source)
            result = _coconut_match_set_name_result  #119 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #119 (line in Coconut source)
            return _coconut_tail_call_of(Right)(result)  #120 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #116 (line in Coconut source)
        if TYPE_CHECKING:  #116 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #116 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #116 (line in Coconut source)
                _coconut.match_already_handled()  #116 (line in Coconut source)
            else:  #116 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #116 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #116 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(compileTemplateWith)  #104 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def _require(cond: bool) -> Parsec[Unit]:  #123 (line in Coconut source)
    if cond:  #123 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #123 (line in Coconut source)
    return parserZero  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_require)  #123 (line in Coconut source)


_blank = satisfy(_coconut_complex_partial(_coconut_in, {1: " \t"}, 2, ()))  #126 (line in Coconut source)
_line_ending = (_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(string("\n"), try_(string("\r\n"))), string("\r"))  #127 (line in Coconut source)
_newline_or_eof = (_coconut_op_U3c_U7c_U3e)(((_coconut_op_U3c_U24)((), _line_ending)), eof)  #128 (line in Coconut source)


@lazy  #131 (line in Coconut source)
@do  #132 (line in Coconut source)
@_coconut_lazy_annotated  #133 (line in Coconut source)
async def _comment() -> Parsec[Unit]:  #133 (line in Coconut source)
    pos = await getPosition  #134 (line in Coconut source)
    await try_(string("$--"))  #135 (line in Coconut source)
    await skipMany(satisfy(_coconut_complex_partial(_coconut.operator.ne, {1: "\n"}, 2, ())))  #136 (line in Coconut source)
    return when(pos.sourceColumn == 1, _newline_or_eof)  #137 (line in Coconut source)



@lazy  #140 (line in Coconut source)
@_coconut_tco  #141 (line in Coconut source)
@_coconut_lazy_annotated  #141 (line in Coconut source)
def _template() -> Parsec[Template]:  #141 (line in Coconut source)
    return _coconut_tail_call_of(((_coconut_op_U2a_U3e)(skipMany(_comment),  #142 (line in Coconut source)
        many((_coconut_op_U3c_U2a)(choice([_literal, _newline, _directive, _escape]), skipMany(_comment))))  #143 (line in Coconut source)
        ).__fmap__)(lambda parts: mconcat([*parts, Empty()]))  #144 (line in Coconut source)


# Text:



@lazy  #150 (line in Coconut source)
@do  #151 (line in Coconut source)
@_coconut_lazy_annotated  #152 (line in Coconut source)
async def _end_of_line() -> Parsec[str]:  #152 (line in Coconut source)
    """
    The end of a line, and the spaces that the next one is nested by. (Going
    back to before a column that isn't reached ends what was nested there.)
    """  #156 (line in Coconut source)
    ending = await _line_ending  #157 (line in Coconut source)
    state = await getState  #158 (line in Coconut source)
    _coconut_case_match_to_1 = state.nestedCol  #159 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #160 (line in Coconut source)
    if TYPE_CHECKING:  #160 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #160 (line in Coconut source)
        _coconut_match_set_name_column = _coconut.unmatched  #160 (line in Coconut source)
        column = _coconut.unmatched  #160 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #160 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #160 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #160 (line in Coconut source)
            _coconut_match_set_name_column = _coconut_match_temp_2[0]  #160 (line in Coconut source)
            _coconut_case_match_check_1 = True  #160 (line in Coconut source)
    if _coconut_case_match_check_1:  #160 (line in Coconut source)
        column = _coconut_match_set_name_column  #160 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #160 (line in Coconut source)
        await skipMany((_coconut_op_U2a_U3e)(  #161 (line in Coconut source)
            getPosition.__bind__(lambda pos: _require(pos.sourceColumn < column)),  #162 (line in Coconut source)
            _blank))  #163 (line in Coconut source)
        pos = await getPosition  #165 (line in Coconut source)
        await _require(state.insideDirective or pos.sourceColumn >= column)  #166 (line in Coconut source)
    else:  #167 (line in Coconut source)
        if TYPE_CHECKING:  #167 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #167 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #167 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #167 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #167 (line in Coconut source)
                _coconut_case_match_check_1 = True  #167 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #167 (line in Coconut source)
            pass  #168 (line in Coconut source)
        else:  #159 (line in Coconut source)
            if TYPE_CHECKING:  #159 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #159 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #159 (line in Coconut source)
                    _coconut.match_already_handled()  #159 (line in Coconut source)
                else:  #159 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #159 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #159 (line in Coconut source)

    return pure(ending)  #169 (line in Coconut source)



_blank_line = try_((_coconut_op_U3c_U2a)(_line_ending, lookAhead(_newline_or_eof))).__fmap__(  #172 (line in Coconut source)
    _coconut_base_compose(literal, (Literal, 0, False)))  #173 (line in Coconut source)


@lazy  #177 (line in Coconut source)
@do  #178 (line in Coconut source)
@_coconut_lazy_annotated  #179 (line in Coconut source)
async def _newline_() -> Parsec[Template]:  #179 (line in Coconut source)
    ending = await try_(_end_of_line)  #180 (line in Coconut source)
    spaces = await many(_blank)  #181 (line in Coconut source)
    pos = await getPosition  #182 (line in Coconut source)
    await _update(firstNonspace=pos)  #183 (line in Coconut source)
    state = await getState  #184 (line in Coconut source)
    return pure(Literal(  #185 (line in Coconut source)
        BreakingSpace() if state.breakingSpaces else literal(ending + "".join(spaces))))  #186 (line in Coconut source)



_newline = try_(_newline_)  #190 (line in Coconut source)


@lazy  #193 (line in Coconut source)
@do  #194 (line in Coconut source)
@_coconut_lazy_annotated  #195 (line in Coconut source)
async def _literal() -> Parsec[Template]:  #195 (line in Coconut source)
    text = "".join(await many1(satisfy(_coconut_complex_partial(_coconut_not_in, {1: "$\n\r"}, 2, ()))))  #196 (line in Coconut source)
    pos = await getPosition  #197 (line in Coconut source)
    if not text.strip(" \t") and pos.sourceLine == 1:  #198 (line in Coconut source)
        await _update(firstNonspace=pos)  #199 (line in Coconut source)
    state = await getState  #200 (line in Coconut source)
    return pure(Literal(_breakable(text) if state.breakingSpaces else literal(text)))  #201 (line in Coconut source)



@_coconut_tco  #204 (line in Coconut source)
def _breakable(text: str) -> T.Any:  #204 (line in Coconut source)
    return _coconut_tail_call_of(hcat)(  #204 (line in Coconut source)
        (BreakingSpace() if is_space else "".join(cs)  #205 (line in Coconut source)
        for is_space, cs in _runs(text)))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_breakable)  #204 (line in Coconut source)


def _runs(text: str) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[bool, _coconut.typing.Sequence[str]])]:  #210 (line in Coconut source)
    """Whether each run of characters is space."""  #211 (line in Coconut source)
    from itertools import groupby  #212 (line in Coconut source)
    return (map)(lambda run: (run[0], tuple(run[1])), groupby(text, (_coconut_complex_partial(_coconut_in, {1: " \n\r\t"}, 2, ()))))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_runs)  #210 (line in Coconut source)


_escape = ((_coconut_op_U3c_U24)(  #216 (line in Coconut source)
    Literal(literal("$")), try_((_coconut_op_U2a_U3e)(  #217 (line in Coconut source)
        string("$$"),  #218 (line in Coconut source)
        getPosition.__bind__(lambda pos: setPosition(incSourceColumn(pos, -1)))))))  #219 (line in Coconut source)


# Directives, which are between $ and $, or between ${ and }:


_close_dollar = (_coconut_op_U3c_U24)((), char("$"))  #227 (line in Coconut source)
_close_brace = (_coconut_op_U3c_U24)((), try_(char("}")))  #228 (line in Coconut source)

#: what opens a directive, which gives a parser of what closes it
_open: Parsec[Parsec[Unit]] = (  #231 (line in Coconut source)
    (_coconut_op_U3c_U7c_U3e)(((_coconut_op_U3c_U24)(_close_dollar, try_((_coconut_op_U3c_U2a)(char("$"), notFollowedBy(oneOf("${")))))), ((_coconut_op_U3c_U24)(  #232 (line in Coconut source)
    _close_brace, try_((_coconut_op_U3c_U2a)(string("${"), notFollowedBy(char("}"))))))))  #233 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #231 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #237 (line in Coconut source)

@_coconut_tco  #238 (line in Coconut source)
def _enclosed(parser: Parsec[_coconut_typevar_A_0]) -> Parsec[_coconut_typevar_A_0]:  #237 (line in Coconut source)
    @lazy  #238 (line in Coconut source)
    @do  #239 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Parsec": lambda: not TYPE_CHECKING and Parsec, "_coconut_typevar_A_0": lambda: not TYPE_CHECKING and _coconut_typevar_A_0})  #240 (line in Coconut source)
    async def enclosed() -> Parsec[_coconut_typevar_A_0]:  #240 (line in Coconut source)
        close = await _open  #241 (line in Coconut source)
        await skipMany(_blank)  #242 (line in Coconut source)
        result = await parser  #243 (line in Coconut source)
        await skipMany(_blank)  #244 (line in Coconut source)
        await close  #245 (line in Coconut source)
        return pure(result)  #246 (line in Coconut source)


    return _coconut_tail_call_of(try_)(enclosed)  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_enclosed)  #237 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def _keyword(word: str) -> Parsec[str]:  #251 (line in Coconut source)
    return _coconut_tail_call_of(_enclosed)(string(word))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keyword)  #251 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def _of_variable(word: str) -> Parsec[Variable]:  #254 (line in Coconut source)
    """A directive with a variable in parentheses, such as $if(variable)$."""  #255 (line in Coconut source)
    return _coconut_tail_call_of(_enclosed)((_coconut_op_U2a_U3e)(try_(string(word)), ((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(char("("), _variable), char(")")))))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_variable)  #254 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def _inside(parser: Parsec[Template]) -> Parsec[Template]:  #259 (line in Coconut source)
    @do  #260 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Parsec": lambda: not TYPE_CHECKING and Parsec, "Template": lambda: not TYPE_CHECKING and Template})  #261 (line in Coconut source)
    async def inside() -> Parsec[Template]:  #261 (line in Coconut source)
        state = await getState  #262 (line in Coconut source)
        await _update(insideDirective=True)  #263 (line in Coconut source)
        result = await parser  #264 (line in Coconut source)
        await _update(insideDirective=state.insideDirective)  #265 (line in Coconut source)
        return pure(result)  #266 (line in Coconut source)


    return _coconut_tail_call_of(lazy)(inside)  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inside)  #259 (line in Coconut source)


@lazy  #271 (line in Coconut source)
@do  #272 (line in Coconut source)
@_coconut_lazy_annotated  #273 (line in Coconut source)
async def _skip_end_of_line() -> Parsec[bool]:  #273 (line in Coconut source)
    """The end of a line, after which what's in a directive starts (True)."""  #274 (line in Coconut source)
    await try_(_end_of_line)  #275 (line in Coconut source)
    pos = await lookAhead((_coconut_op_U2a_U3e)(skipMany(_blank), getPosition))  #276 (line in Coconut source)
    await _update(firstNonspace=pos)  #277 (line in Coconut source)
    return pure(True)  #278 (line in Coconut source)



_multiline = option(False, _skip_end_of_line)  #281 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def _finish(multiline: bool) -> Parsec[Unit]:  #284 (line in Coconut source)
    return _coconut_tail_call_of(when)(  #284 (line in Coconut source)
        multiline, optional(_skip_end_of_line))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finish)  #284 (line in Coconut source)


@lazy  #289 (line in Coconut source)
@_coconut_tco  #290 (line in Coconut source)
@_coconut_lazy_annotated  #290 (line in Coconut source)
def _conditional() -> Parsec[Template]:  #290 (line in Coconut source)
    return _coconut_tail_call_of(_of_variable("if").__bind__)(lambda variable: _inside(_branches(variable, _end_if)))  #291 (line in Coconut source)



@_coconut_tco  #294 (line in Coconut source)
def _end_if(multiline: bool) -> Parsec[Unit]:  #294 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2a_U3e))(_keyword("endif"), _finish(multiline))  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_end_if)  #294 (line in Coconut source)


@do  #297 (line in Coconut source)
@_coconut_lazy_annotated  #298 (line in Coconut source)
async def _branches(  #298 (line in Coconut source)
    variable: Variable,  #299 (line in Coconut source)
    finish: _coconut.typing.Callable[[bool], Parsec[Unit]]  #300 (line in Coconut source)
    ) -> Parsec[Template]:  #301 (line in Coconut source)
    multiline = await _multiline  #302 (line in Coconut source)
    if_true = await _template  #303 (line in Coconut source)
    if_false = await option(Empty(), (_coconut_op_U3c_U7c_U3e)(_else(multiline), _else_if))  #304 (line in Coconut source)
    await finish(multiline)  #305 (line in Coconut source)
    return pure(Conditional(variable, if_true, if_false))  #306 (line in Coconut source)



@_coconut_tco  #309 (line in Coconut source)
def _else(multiline: bool) -> Parsec[Template]:  #309 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2a_U3e))((_coconut_op_U2a_U3e)(_keyword("else"), _finish(multiline)), _template)  #310 (line in Coconut source)


# (an elseif has no endif of its own)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_else)  #309 (line in Coconut source)


@lazy  #314 (line in Coconut source)
@_coconut_tco  #315 (line in Coconut source)
@_coconut_lazy_annotated  #315 (line in Coconut source)
def _else_if() -> Parsec[Template]:  #315 (line in Coconut source)
    return _coconut_tail_call_of(_of_variable("elseif").__bind__)(  #315 (line in Coconut source)
        lambda variable: _branches(variable, const(pure(()))))  #316 (line in Coconut source)



@lazy  #320 (line in Coconut source)
@_coconut_tco  #321 (line in Coconut source)
@_coconut_lazy_annotated  #321 (line in Coconut source)
def _loop() -> Parsec[Template]:  #321 (line in Coconut source)
    return _coconut_tail_call_of(_of_variable("for").__bind__)(lambda variable: _inside(_iterations(variable)))  #322 (line in Coconut source)



@do  #325 (line in Coconut source)
@_coconut_lazy_annotated  #326 (line in Coconut source)
async def _iterations(variable: Variable) -> Parsec[Template]:  #326 (line in Coconut source)
    multiline = await _multiline  #327 (line in Coconut source)
    contents = await _template  #328 (line in Coconut source)
    separator = await option(Empty(), (_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(_keyword("sep"), _finish(multiline)), _template))  #329 (line in Coconut source)
    await _keyword("endfor")  #330 (line in Coconut source)
    await _finish(multiline)  #331 (line in Coconut source)
    return pure(Iterate(variable, contents, separator))  #332 (line in Coconut source)



@lazy  #335 (line in Coconut source)
@do  #336 (line in Coconut source)
@_coconut_lazy_annotated  #337 (line in Coconut source)
async def _toggle_breaking() -> Parsec[Template]:  #337 (line in Coconut source)
    await _enclosed(char("~"))  #338 (line in Coconut source)
    await modifyState(lambda st: st._replace(breakingSpaces=not st.breakingSpaces))  #339 (line in Coconut source)
    return pure(Empty())  #340 (line in Coconut source)



@lazy  #343 (line in Coconut source)
@do  #344 (line in Coconut source)
@_coconut_lazy_annotated  #345 (line in Coconut source)
async def _nested() -> Parsec[Template]:  #345 (line in Coconut source)
    pos = await getPosition  #346 (line in Coconut source)
    await _enclosed(char("^"))  #347 (line in Coconut source)
    state = await getState  #348 (line in Coconut source)
    await _update(nestedCol=Just(pos.sourceColumn))  #349 (line in Coconut source)
    first = await _template  #350 (line in Coconut source)
    rest = await many(try_(_after_blank_lines))  #351 (line in Coconut source)
    await _update(nestedCol=state.nestedCol)  #352 (line in Coconut source)
    return pure(Nested(mconcat([first, *rest])))  #353 (line in Coconut source)



@lazy  #356 (line in Coconut source)
@do  #357 (line in Coconut source)
@_coconut_lazy_annotated  #358 (line in Coconut source)
async def _after_blank_lines() -> Parsec[Template]:  #358 (line in Coconut source)
    blanks = await many1(_blank_line)  #359 (line in Coconut source)
    after = await _template  #360 (line in Coconut source)
    return pure(mconcat([*blanks, after]))  #361 (line in Coconut source)



@lazy  #364 (line in Coconut source)
@do  #365 (line in Coconut source)
@_coconut_lazy_annotated  #366 (line in Coconut source)
async def _interpolated() -> Parsec[Template]:  #366 (line in Coconut source)
    pos = await getPosition  #367 (line in Coconut source)
    close, variable = await try_(_open.__bind__(lambda close: ((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(  #368 (line in Coconut source)
        skipMany(_blank), _variable), notFollowedBy(char("(")))).__fmap__(_coconut_partial((_coconut_comma_op), close))))  #369 (line in Coconut source)
    result = await choice([(_coconut_op_U2a_U3e)(  #371 (line in Coconut source)
        char(":"), _partial_name.__bind__(_coconut_partial(_partial, Just(variable)))),  #372 (line in Coconut source)
        _separator.__fmap__(  #373 (line in Coconut source)
            lambda sep: Iterate(variable, Interpolate(Variable(("it",), ())), sep)),  #374 (line in Coconut source)
        pure(Interpolate(variable))])  #376 (line in Coconut source)
    await skipMany(_blank)  #378 (line in Coconut source)
    await close  #379 (line in Coconut source)
    return _nested_if_alone(False, pos, result)  #380 (line in Coconut source)



@lazy  #383 (line in Coconut source)
@do  #384 (line in Coconut source)
@_coconut_lazy_annotated  #385 (line in Coconut source)
async def _bare_partial() -> Parsec[Template]:  #385 (line in Coconut source)
    pos = await getPosition  #386 (line in Coconut source)
    close, name = await try_(_open.__bind__(lambda close: ((_coconut_op_U2a_U3e)(  #387 (line in Coconut source)
        skipMany(_blank), _partial_name)).__fmap__(_coconut_partial((_coconut_comma_op), close))))  #388 (line in Coconut source)
    result = await _partial(nothing, name)  #390 (line in Coconut source)
    await skipMany(_blank)  #391 (line in Coconut source)
    await close  #392 (line in Coconut source)
    return _nested_if_alone(True, pos, result)  #393 (line in Coconut source)



@do  #396 (line in Coconut source)
@_coconut_lazy_annotated  #397 (line in Coconut source)
async def _nested_if_alone(  #397 (line in Coconut source)
    skip_newline: bool,  #398 (line in Coconut source)
    pos: SourcePos,  #399 (line in Coconut source)
    template: Template  #400 (line in Coconut source)
    ) -> Parsec[Template]:  #401 (line in Coconut source)
    """A variable or a partial, which is nested if it has a line to itself."""  #402 (line in Coconut source)
    state = await getState  #403 (line in Coconut source)
    starts = state.firstNonspace == pos  #404 (line in Coconut source)
    ends = await option(False, (_coconut_op_U3c_U24)(True, lookAhead(_newline_or_eof)))  #405 (line in Coconut source)
    await when(skip_newline and starts, optional(_skip_end_of_line))  #406 (line in Coconut source)
    column = pos.sourceColumn  #407 (line in Coconut source)
    already = (  #408 (line in Coconut source)
        (isinstance)(template, Nested) or column == 1 or state.nestedCol == Just(column))  #409 (line in Coconut source)
    return pure(Nested(template) if starts and ends and not already else template)  #411 (line in Coconut source)


# Partials:



_partial_name = try_((_coconut_op_U3c_U2a)(  #417 (line in Coconut source)
    many1((_coconut_op_U3c_U7c_U3e)(alphaNum, oneOf("_-./\\"))), string("()"))  #418 (line in Coconut source)
    ).__fmap__("".join)  #419 (line in Coconut source)


@do  #422 (line in Coconut source)
@_coconut_lazy_annotated  #423 (line in Coconut source)
async def _partial(variable: Maybe[Variable], name: str) -> Parsec[Template]:  #423 (line in Coconut source)
    state = await getState  #424 (line in Coconut source)
    separator = await option(Empty(), _separator)  #425 (line in Coconut source)
    path = (replaceFileName if takeExtension(name) else replaceBaseName)(  #426 (line in Coconut source)
        state.templatePath, name)  #427 (line in Coconut source)
    contents = (  #429 (line in Coconut source)
        pure(Literal(literal("(loop)"))) if state.partialNesting > 50 else  #430 (line in Coconut source)
        _contents_of(state, path))  #431 (line in Coconut source)
    template = await contents  #433 (line in Coconut source)
    await putState(state)  #434 (line in Coconut source)
    pipes = await many(_pipe)  #435 (line in Coconut source)
    whole = Partial(tuple(pipes), template)  #436 (line in Coconut source)
    _coconut_case_match_to_2 = variable  #437 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #438 (line in Coconut source)
    if TYPE_CHECKING:  #438 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #438 (line in Coconut source)
        _coconut_match_set_name_var = _coconut.unmatched  #438 (line in Coconut source)
        var = _coconut.unmatched  #438 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #438 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #438 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #438 (line in Coconut source)
            _coconut_match_set_name_var = _coconut_match_temp_4[0]  #438 (line in Coconut source)
            _coconut_case_match_check_2 = True  #438 (line in Coconut source)
    if _coconut_case_match_check_2:  #438 (line in Coconut source)
        var = _coconut_match_set_name_var  #438 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #438 (line in Coconut source)
        return pure(Iterate(var, whole, separator))  #439 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #440 (line in Coconut source)
        if TYPE_CHECKING:  #440 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #440 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #440 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #440 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #440 (line in Coconut source)
                _coconut_case_match_check_2 = True  #440 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #440 (line in Coconut source)
            return pure(whole)  #441 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #437 (line in Coconut source)
        if TYPE_CHECKING:  #437 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #437 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #437 (line in Coconut source)
                _coconut.match_already_handled()  #437 (line in Coconut source)
            else:  #437 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #437 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #437 (line in Coconut source)
            assert not _coconut.isinstance(variable, (_coconut.unhandled_data_type(Just, 1)[0] or Just, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing))  #437 (line in Coconut source)


@do  #444 (line in Coconut source)
@_coconut_lazy_annotated  #445 (line in Coconut source)
async def _contents_of(state: _State, path: str) -> Parsec[Template]:  #445 (line in Coconut source)
    """A partial, parsed in place of the input, which is put back after it."""  #446 (line in Coconut source)
    text = state.getPartial(path)  #447 (line in Coconut source)
    rest = await getInput  #448 (line in Coconut source)
    pos = await getPosition  #449 (line in Coconut source)
    await setInput(text[:-1] if text.endswith("\n") else text)  #450 (line in Coconut source)
    await setPosition(initialPos(path))  #451 (line in Coconut source)
    await _update(partialNesting=state.partialNesting + 1, nestedCol=nothing)  #452 (line in Coconut source)
    template = await _template  #453 (line in Coconut source)
    await eof  #454 (line in Coconut source)
    await setInput(rest)  #455 (line in Coconut source)
    await setPosition(pos)  #456 (line in Coconut source)
    return pure(template)  #457 (line in Coconut source)



_separator = (  #460 (line in Coconut source)
    ((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(char("["), many(satisfy(_coconut_complex_partial(_coconut.operator.ne, {1: "]"}, 2, ())))), char("]")))  #461 (line in Coconut source)
    .__fmap__(_coconut_base_compose("".join, (literal, 0, False), (Literal, 0, False))))  #462 (line in Coconut source)


# Variables and pipes:


_reserved = ("if", "else", "endif", "elseif", "for", "endfor", "sep", "it")  #469 (line in Coconut source)


@lazy  #472 (line in Coconut source)
@do  #473 (line in Coconut source)
@_coconut_lazy_annotated  #474 (line in Coconut source)
async def _identifier() -> Parsec[str]:  #474 (line in Coconut source)
    first = await letter  #475 (line in Coconut source)
    rest = await many(satisfy(lambda c: c.isalnum() or c in "_-"))  #476 (line in Coconut source)
    name = first + "".join(rest)  #477 (line in Coconut source)
    await _require(name not in _reserved)  #478 (line in Coconut source)
    return pure(name)  #479 (line in Coconut source)



@lazy  #482 (line in Coconut source)
@do  #483 (line in Coconut source)
@_coconut_lazy_annotated  #484 (line in Coconut source)
async def _variable() -> Parsec[Variable]:  #484 (line in Coconut source)
    first = await ((_coconut_op_U3c_U7c_U3e)(try_(_identifier), try_(string("it"))))  #485 (line in Coconut source)
    rest = await many((_coconut_op_U2a_U3e)(char("."), try_(_identifier)))  #486 (line in Coconut source)
    pipes = await many(_pipe)  #487 (line in Coconut source)
    return pure(Variable((first, *rest), tuple(pipes)))  #488 (line in Coconut source)



_pipes = {  #491 (line in Coconut source)
    "uppercase": ToUppercase(),  #492 (line in Coconut source)
    "lowercase": ToLowercase(),  #493 (line in Coconut source)
    "pairs": ToPairs(),  #494 (line in Coconut source)
    "length": ToLength(),  #495 (line in Coconut source)
    "alpha": ToAlpha(),  #496 (line in Coconut source)
    "roman": ToRoman(),  #497 (line in Coconut source)
    "reverse": Reverse(),  #498 (line in Coconut source)
    "first": FirstItem(),  #499 (line in Coconut source)
    "rest": Rest(),  #500 (line in Coconut source)
    "last": LastItem(),  #501 (line in Coconut source)
    "allbutlast": AllButLast(),  #502 (line in Coconut source)
    "chomp": Chomp(),  #503 (line in Coconut source)
    "nowrap": NoWrap()}  #504 (line in Coconut source)

_alignments = {"left": LeftAligned(), "right": RightAligned(), "center": Centered()}  #507 (line in Coconut source)


@lazy  #510 (line in Coconut source)
@do  #511 (line in Coconut source)
@_coconut_lazy_annotated  #512 (line in Coconut source)
async def _pipe() -> Parsec[Pipe]:  #512 (line in Coconut source)
    await char("/")  #513 (line in Coconut source)
    name = "".join(await many1(letter))  #514 (line in Coconut source)
    await notFollowedBy(letter)  #515 (line in Coconut source)
    if name in _pipes:  #516 (line in Coconut source)
        return pure(_pipes[name])  #517 (line in Coconut source)
    if name in _alignments:  #518 (line in Coconut source)
        return _block(_alignments[name])  #519 (line in Coconut source)
    return parserFail(f"Unknown pipe {name}")  #520 (line in Coconut source)



_width: Parsec[int] = ((_coconut_op_U3c_U3f_U3e)(  #523 (line in Coconut source)
    try_((_coconut_op_U2a_U3e)(many1(space), many1(digit))).__fmap__(_coconut_base_compose("".join, (int, 0, False))),  #524 (line in Coconut source)
    "integer parameter for pipe"))  #525 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #523 (line in Coconut source)

_border: Parsec[str] = ((_coconut_op_U3c_U2a)((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(  #528 (line in Coconut source)
    char('"'),  #529 (line in Coconut source)
    many((_coconut_op_U3c_U7c_U3e)(noneOf('"\\'), ((_coconut_op_U2a_U3e)(char("\\"), anyChar))))),  #530 (line in Coconut source)
    char('"')),  #531 (line in Coconut source)
    skipMany(space))  #532 (line in Coconut source)
    ).__fmap__("".join)  #533 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #528 (line in Coconut source)


@do  #536 (line in Coconut source)
@_coconut_lazy_annotated  #537 (line in Coconut source)
async def _block(alignment: Alignment) -> Parsec[Pipe]:  #537 (line in Coconut source)
    width = await _width  #538 (line in Coconut source)
    await skipMany(space)  #539 (line in Coconut source)
    left = await option("", _border)  #540 (line in Coconut source)
    right = await option("", _border)  #541 (line in Coconut source)
    return pure(Block(alignment, width, Border(left, right)))  #542 (line in Coconut source)



_directive = choice([  #545 (line in Coconut source)
    _conditional, _loop, _toggle_breaking, _nested, _interpolated, _bare_partial])  #546 (line in Coconut source)


__all__ = ["compileTemplateWith",]  #550 (line in Coconut source)
