#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x872eaf8f

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Text/Ginger/Parse.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Ginger.Parse: templates from text.

The functions take a resolver, an IncludeResolver: a function from the name of
a template to an action, in any monad, that gives Just its source, or nothing.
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



import re  #8 (line in Coconut source)
if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.do_notation import do  #12 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a  #13 (line in Coconut source)
from prelude.base.operators import _coconut_op_U2a_U3e  #13 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #13 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U24  #13 (line in Coconut source)
from prelude.base.types import either  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import maybe  #14 (line in Coconut source)
from prelude.base.types import Nothing  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import ExceptT  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import throwE  #17 (line in Coconut source)
from prelude.Data.Generics.Uniplate import transformBiM  #18 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #19 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #20 (line in Coconut source)
from prelude.System.FilePath import takeDirectory  #21 (line in Coconut source)
from prelude.System.FilePath import _coconut_op_U3c_U2f_U3e  #21 (line in Coconut source)
from prelude.Text.Ginger.AST import BlockRefS  #22 (line in Coconut source)
from prelude.Text.Ginger.AST import Block  #22 (line in Coconut source)
from prelude.Text.Ginger.AST import BoolLiteralE  #22 (line in Coconut source)
from prelude.Text.Ginger.AST import CallE  #22 (line in Coconut source)
from prelude.Text.Ginger.AST import CatchBlock  #22 (line in Coconut source)
from prelude.Text.Ginger.AST import DefMacroS  #22 (line in Coconut source)
from prelude.Text.Ginger.AST import DoE  #22 (line in Coconut source)
from prelude.Text.Ginger.AST import Expression  #22 (line in Coconut source)
from prelude.Text.Ginger.AST import ExpressionS  #22 (line in Coconut source)
from prelude.Text.Ginger.AST import ForS  #22 (line in Coconut source)
from prelude.Text.Ginger.AST import IfS  #22 (line in Coconut source)
from prelude.Text.Ginger.AST import IndentS  #22 (line in Coconut source)
from prelude.Text.Ginger.AST import InterpolationS  #22 (line in Coconut source)
from prelude.Text.Ginger.AST import LambdaE  #22 (line in Coconut source)
from prelude.Text.Ginger.AST import ListE  #22 (line in Coconut source)
from prelude.Text.Ginger.AST import LiteralS  #22 (line in Coconut source)
from prelude.Text.Ginger.AST import Macro  #22 (line in Coconut source)
from prelude.Text.Ginger.AST import MemberLookupE  #22 (line in Coconut source)
from prelude.Text.Ginger.AST import MultiS  #22 (line in Coconut source)
from prelude.Text.Ginger.AST import NullLiteralE  #22 (line in Coconut source)
from prelude.Text.Ginger.AST import NullS  #22 (line in Coconut source)
from prelude.Text.Ginger.AST import NumberLiteralE  #22 (line in Coconut source)
from prelude.Text.Ginger.AST import ObjectE  #22 (line in Coconut source)
from prelude.Text.Ginger.AST import PreprocessedIncludeS  #22 (line in Coconut source)
from prelude.Text.Ginger.AST import ScopedS  #22 (line in Coconut source)
from prelude.Text.Ginger.AST import SetVarS  #22 (line in Coconut source)
from prelude.Text.Ginger.AST import Statement  #22 (line in Coconut source)
from prelude.Text.Ginger.AST import StringLiteralE  #22 (line in Coconut source)
from prelude.Text.Ginger.AST import SwitchS  #22 (line in Coconut source)
from prelude.Text.Ginger.AST import Template  #22 (line in Coconut source)
from prelude.Text.Ginger.AST import TernaryE  #22 (line in Coconut source)
from prelude.Text.Ginger.AST import TryCatchS  #22 (line in Coconut source)
from prelude.Text.Ginger.AST import VarE  #22 (line in Coconut source)
from prelude.Text.Ginger.Html import unsafeRawHtml  #29 (line in Coconut source)
from prelude.Text.Parsec import _matching  # NOQA (private)  #30 (line in Coconut source)
from prelude.Text.Parsec import between  # NOQA (private)  #30 (line in Coconut source)
from prelude.Text.Parsec import char  # NOQA (private)  #30 (line in Coconut source)
from prelude.Text.Parsec import choice  # NOQA (private)  #30 (line in Coconut source)
from prelude.Text.Parsec import eof  # NOQA (private)  #30 (line in Coconut source)
from prelude.Text.Parsec import getInput  # NOQA (private)  #30 (line in Coconut source)
from prelude.Text.Parsec import getPosition  # NOQA (private)  #30 (line in Coconut source)
from prelude.Text.Parsec import getState  # NOQA (private)  #30 (line in Coconut source)
from prelude.Text.Parsec import lazy  # NOQA (private)  #30 (line in Coconut source)
from prelude.Text.Parsec import many  # NOQA (private)  #30 (line in Coconut source)
from prelude.Text.Parsec import modifyState  # NOQA (private)  #30 (line in Coconut source)
from prelude.Text.Parsec import option  # NOQA (private)  #30 (line in Coconut source)
from prelude.Text.Parsec import optional  # NOQA (private)  #30 (line in Coconut source)
from prelude.Text.Parsec import optionMaybe  # NOQA (private)  #30 (line in Coconut source)
from prelude.Text.Parsec import Parsec  # NOQA (private)  #30 (line in Coconut source)
from prelude.Text.Parsec import parserZero  # NOQA (private)  #30 (line in Coconut source)
from prelude.Text.Parsec import runParser  # NOQA (private)  #30 (line in Coconut source)
from prelude.Text.Parsec import sepBy  # NOQA (private)  #30 (line in Coconut source)
from prelude.Text.Parsec import showErrorMessages  # NOQA (private)  #30 (line in Coconut source)
from prelude.Text.Parsec import skipMany  # NOQA (private)  #30 (line in Coconut source)
from prelude.Text.Parsec import SourcePos  # NOQA (private)  #30 (line in Coconut source)
from prelude.Text.Parsec import spaces  # NOQA (private)  #30 (line in Coconut source)
from prelude.Text.Parsec import string  # NOQA (private)  #30 (line in Coconut source)
from prelude.Text.Parsec import string_  # NOQA (private)  #30 (line in Coconut source)
from prelude.Text.Parsec import try_  # NOQA (private)  #30 (line in Coconut source)
from prelude.Text.Parsec import unexpected  # NOQA (private)  #30 (line in Coconut source)
from prelude.Text.Parsec import _coconut_op_U3c_U3f_U3e  # NOQA (private)  #30 (line in Coconut source)
from prelude.Text.Read import read  #37 (line in Coconut source)
from prelude.base.show import show  #38 (line in Coconut source)

if TYPE_CHECKING:  #40 (line in Coconut source)
    Source = _coconut.TypeAliasType("Source", 'str')  # type: _coconut.typing.TypeAlias  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    Source = _coconut_type_alias('Source', 'str', _coconut.globals())  #40 (line in Coconut source)

if TYPE_CHECKING:  #41 (line in Coconut source)
    SourceName = _coconut.TypeAliasType("SourceName", 'str')  # type: _coconut.typing.TypeAlias  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    SourceName = _coconut_type_alias('SourceName', 'str', _coconut.globals())  #41 (line in Coconut source)

if TYPE_CHECKING:  #42 (line in Coconut source)
    IncludeResolver = _coconut.TypeAliasType("IncludeResolver", '_coconut.typing.Callable[[str], T.Any]')  # type: _coconut.typing.TypeAlias  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    IncludeResolver = _coconut_type_alias('IncludeResolver', '_coconut.typing.Callable[[str], T.Any]', _coconut.globals())  #42 (line in Coconut source)

if TYPE_CHECKING:  #43 (line in Coconut source)
    _Expr = _coconut.TypeAliasType("_Expr", 'Expression[SourcePos]')  # type: _coconut.typing.TypeAlias  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    _Expr = _coconut_type_alias('_Expr', 'Expression[SourcePos]', _coconut.globals())  #43 (line in Coconut source)

if TYPE_CHECKING:  #44 (line in Coconut source)
    _Stmt = _coconut.TypeAliasType("_Stmt", 'Statement[SourcePos]')  # type: _coconut.typing.TypeAlias  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    _Stmt = _coconut_type_alias('_Stmt', 'Statement[SourcePos]', _coconut.globals())  #44 (line in Coconut source)



# Options and errors:


class Delimiters(_coconut.NamedTuple("Delimiters", [("delimOpenInterpolation", 'str'), ("delimCloseInterpolation", 'str'), ("delimOpenTag", 'str'), ("delimCloseTag", 'str'), ("delimOpenComment", 'str'), ("delimCloseComment", 'str')])):  #50 (line in Coconut source)
    """
    data Delimiters
    -- what's around the different kinds of tags
    """  #61 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('delimOpenInterpolation', 'delimCloseInterpolation', 'delimOpenTag', 'delimCloseTag', 'delimOpenComment', 'delimCloseComment')  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        delimOpenInterpolation: str  #50 (line in Coconut source)
        delimCloseInterpolation: str  #50 (line in Coconut source)
        delimOpenTag: str  #50 (line in Coconut source)
        delimCloseTag: str  #50 (line in Coconut source)
        delimOpenComment: str  #50 (line in Coconut source)
        delimCloseComment: str  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (delimOpenInterpolation, delimCloseInterpolation, delimOpenTag, delimCloseTag, delimOpenComment, delimCloseComment,) = _coconut.data_field_getters(6)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    def __new__(cls,  #50 (line in Coconut source)
        delimOpenInterpolation: str="{{",  #51 (line in Coconut source)
        delimCloseInterpolation: str="}}",  #52 (line in Coconut source)
        delimOpenTag: str="{%",  #53 (line in Coconut source)
        delimCloseTag: str="%}",  #54 (line in Coconut source)
        delimOpenComment: str="{#",  #55 (line in Coconut source)
        delimCloseComment: str="#}"):  #56 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (delimOpenInterpolation, delimCloseInterpolation, delimOpenTag, delimCloseTag, delimOpenComment, delimCloseComment))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #50 (line in Coconut source)
        _field_defaults = {"delimOpenInterpolation": __new__.__defaults__[0], "delimCloseInterpolation": __new__.__defaults__[1], "delimOpenTag": __new__.__defaults__[2], "delimCloseTag": __new__.__defaults__[3], "delimOpenComment": __new__.__defaults__[4], "delimCloseComment": __new__.__defaults__[5]}  #50 (line in Coconut source)
    __record_syntax__ = True  #62 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('delimOpenInterpolation', 'delimCloseInterpolation', 'delimOpenTag', 'delimCloseTag', 'delimOpenComment', 'delimCloseComment'))  #62 (line in Coconut source)

defDelimiters = Delimiters()  #65 (line in Coconut source)


class ParserOptions(_coconut.NamedTuple("ParserOptions", [("poIncludeResolver", '_coconut.typing.Callable[[str], T.Any]'), ("poSourceName", 'Maybe[str]'), ("poKeepTrailingNewline", 'bool'), ("poLStripBlocks", 'bool'), ("poTrimBlocks", 'bool'), ("poDelimiters", 'Delimiters')])):  #68 (line in Coconut source)
    """
    data ParserOptions m
    -- how to load templates, the name of this one (which others' names are
    --  relative to), whether to keep the newline after a {% tag %}, and
    --  whether to take away the whitespace before and after every tag, as
    --  {%- and -%} do ({%+ and +%} keep it)
    """  #82 (line in Coconut source)


    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('poIncludeResolver', 'poSourceName', 'poKeepTrailingNewline', 'poLStripBlocks', 'poTrimBlocks', 'poDelimiters')  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        poIncludeResolver: _coconut.typing.Callable[[str], T.Any]  #68 (line in Coconut source)
        poSourceName: Maybe[str]  #68 (line in Coconut source)
        poKeepTrailingNewline: bool  #68 (line in Coconut source)
        poLStripBlocks: bool  #68 (line in Coconut source)
        poTrimBlocks: bool  #68 (line in Coconut source)
        poDelimiters: Delimiters  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (poIncludeResolver, poSourceName, poKeepTrailingNewline, poLStripBlocks, poTrimBlocks, poDelimiters,) = _coconut.data_field_getters(6)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)
    def __new__(cls,  #68 (line in Coconut source)
        poIncludeResolver: _coconut.typing.Callable[[str], T.Any],  #69 (line in Coconut source)
        poSourceName: Maybe[str]=nothing,  #70 (line in Coconut source)
        poKeepTrailingNewline: bool=False,  #71 (line in Coconut source)
        poLStripBlocks: bool=False,  #72 (line in Coconut source)
        poTrimBlocks: bool=False,  #73 (line in Coconut source)
        poDelimiters: Delimiters=defDelimiters):  #74 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (poIncludeResolver, poSourceName, poKeepTrailingNewline, poLStripBlocks, poTrimBlocks, poDelimiters))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4]}  #68 (line in Coconut source)
        _field_defaults = {"poSourceName": __new__.__defaults__[0], "poKeepTrailingNewline": __new__.__defaults__[1], "poLStripBlocks": __new__.__defaults__[2], "poTrimBlocks": __new__.__defaults__[3], "poDelimiters": __new__.__defaults__[4]}  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('poIncludeResolver', 'poSourceName', 'poKeepTrailingNewline', 'poLStripBlocks', 'poTrimBlocks', 'poDelimiters'))  #68 (line in Coconut source)

def mkParserOptions(resolver: _coconut.typing.Callable[[str], T.Any]) -> ParserOptions:  #85 (line in Coconut source)
    """
    mkParserOptions :: Monad m => IncludeResolver m -> ParserOptions m
    """  #88 (line in Coconut source)
    return ParserOptions(resolver)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkParserOptions)  #85 (line in Coconut source)


class ParserError(Exception):  #92 (line in Coconut source)
    """
    data ParserError = ParserError
        { peErrorMessage :: String, peSourcePosition :: Maybe SourcePos }
    """  #96 (line in Coconut source)

    def __init__(  #98 (line in Coconut source)
        self,  #99 (line in Coconut source)
        peErrorMessage: str,  #100 (line in Coconut source)
        peSourcePosition: Maybe[SourcePos]=nothing  #101 (line in Coconut source)
        ) -> None:  #102 (line in Coconut source)
        super().__init__(peErrorMessage, peSourcePosition)  #103 (line in Coconut source)


    @property  #105 (line in Coconut source)
    def peErrorMessage(self) -> str:  #106 (line in Coconut source)
        return self.args[0]  #106 (line in Coconut source)


    @property  #108 (line in Coconut source)
    def peSourcePosition(self) -> Maybe[SourcePos]:  #109 (line in Coconut source)
        return self.args[1]  #109 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #111 (line in Coconut source)
        return ((_coconut.isinstance)(other, ParserError) and self.args == other.args)  #112 (line in Coconut source)


    def __hash__(self) -> int:  #115 (line in Coconut source)
        return hash(self.args)  #115 (line in Coconut source)


    @_coconut_tco  #117 (line in Coconut source)
    def __str__(self) -> str:  #117 (line in Coconut source)
        return _coconut_tail_call_of(formatParserError(nothing, self).rstrip)("\n")  #117 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #117 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #117 (line in Coconut source)

def formatParserError(source: Maybe[str], err: ParserError) -> str:  #120 (line in Coconut source)
    """
    formatParserError :: Maybe String -> ParserError -> String
    -- where the error is, that line (if there's a source) with the place
    --  marked, and the message
    """  #125 (line in Coconut source)
    _coconut_where_parts_0 = [  #127 (line in Coconut source)
        *maybe([], lambda pos: [_location(pos),], err.peSourcePosition),  #128 (line in Coconut source)
        *maybe(  #129 (line in Coconut source)
            [], lambda pos: maybe([], _coconut_partial(_marked, pos), source), err.peSourcePosition),  #130 (line in Coconut source)
        err.peErrorMessage]  #132 (line in Coconut source)


    return "".join([part + "\n" for part in _coconut_where_parts_0])  #126 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatParserError)  #120 (line in Coconut source)


def _location(pos: SourcePos) -> str:  #136 (line in Coconut source)
    return f"{pos.sourceName}:{pos.sourceLine}:{pos.sourceColumn}"  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_location)  #136 (line in Coconut source)


def _marked(pos: SourcePos, source: str) -> T.List[str]:  #140 (line in Coconut source)
    _coconut_where_there_0 = source.split("\n")[pos.sourceLine - 1:pos.sourceLine]  #142 (line in Coconut source)


    # Parsing:


    return [line + "\n" + " " * (pos.sourceColumn - 1) + "^\n" for line in _coconut_where_there_0]  #141 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_marked)  #140 (line in Coconut source)


class _State(_coconut.NamedTuple("_State", [("options", 'ParserOptions'), ("blocks", 'frozendict[str, Block[SourcePos]]'), ("stripIndent", 'str')])):  #148 (line in Coconut source)
    """
    What the parser knows: its options, the blocks so far, and the
    indentation to take away from each line.
    """  #156 (line in Coconut source)

    __slots__ = ()  #148 (line in Coconut source)
    _coconut_is_data = True  #148 (line in Coconut source)
    __match_args__ = ('options', 'blocks', 'stripIndent')  #148 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #148 (line in Coconut source)
    def __eq__(self, other):  #148 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #148 (line in Coconut source)
    def __hash__(self):  #148 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #148 (line in Coconut source)
    if not TYPE_CHECKING:  #148 (line in Coconut source)
        options: ParserOptions  #148 (line in Coconut source)
        blocks: frozendict[str, Block[SourcePos]]  #148 (line in Coconut source)
        stripIndent: str  #148 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #148 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #148 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #148 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #148 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #148 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (options, blocks, stripIndent,) = _coconut.data_field_getters(3)  #148 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #148 (line in Coconut source)
    def __new__(cls,  #148 (line in Coconut source)
        options: ParserOptions,  #149 (line in Coconut source)
        blocks: frozendict[str, Block[SourcePos]]=_coconut_frozendict(),  #150 (line in Coconut source)
        stripIndent: str=""):  #151 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (options, blocks, stripIndent))  #148 (line in Coconut source)
    if not TYPE_CHECKING:  #148 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  #148 (line in Coconut source)
        _field_defaults = {"blocks": __new__.__defaults__[0], "stripIndent": __new__.__defaults__[1]}  #148 (line in Coconut source)

    @property  #158 (line in Coconut source)
    def delimiters(self) -> Delimiters:  #159 (line in Coconut source)
        return self.options.poDelimiters  #159 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('options', 'blocks', 'stripIndent'))  #159 (line in Coconut source)

class _Include(_coconut.NamedTuple("_Include", [("name", 'str'), ("at", 'SourcePos')])):  #162 (line in Coconut source)
    """A template that's to be loaded once the one that it's in is parsed."""  #163 (line in Coconut source)


    __slots__ = ()  #162 (line in Coconut source)
    _coconut_is_data = True  #162 (line in Coconut source)
    __match_args__ = ('name', 'at')  #162 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #162 (line in Coconut source)
    def __eq__(self, other):  #162 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #162 (line in Coconut source)
    def __hash__(self):  #162 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #162 (line in Coconut source)
    if not TYPE_CHECKING:  #162 (line in Coconut source)
        name: str  #162 (line in Coconut source)
        at: SourcePos  #162 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #162 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #162 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #162 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #162 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #162 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, at,) = _coconut.data_field_getters(2)  #162 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #162 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'at'))  #162 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #166 (line in Coconut source)

@_coconut_tco  #166 (line in Coconut source)
def _inState(func: _coconut.typing.Callable[[_State], Parsec[_coconut_typevar_A_0]]) -> Parsec[_coconut_typevar_A_0]:  #166 (line in Coconut source)
    return _coconut_tail_call_of(getState.__bind__)(func)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inState)  #166 (line in Coconut source)


_IDENT = "[A-Za-z_][A-Za-z_0-9]*"  #169 (line in Coconut source)
_END = "(?![A-Za-z_0-9])"  #170 (line in Coconut source)

#: whitespace, and comments of a script, from a # to the end of a line
_BLANK = r"(?:[ \t\r\n]+|#(?!\})[^\n]*\n)*"  #173 (line in Coconut source)

_identifier = _matching(_IDENT, "identifier")  #175 (line in Coconut source)
_blank = _matching(_BLANK)  #176 (line in Coconut source)


@memoize()  #179 (line in Coconut source)
@_coconut_tco  #180 (line in Coconut source)
@_coconut_lazy_annotated  #180 (line in Coconut source)
def _keyword(name: str) -> Parsec[str]:  #180 (line in Coconut source)
    return _coconut_tail_call_of(_matching)(name + _END, name)  #180 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #183 (line in Coconut source)

@_coconut_tco  #183 (line in Coconut source)
def _token(p: Parsec[_coconut_typevar_A_1]) -> Parsec[_coconut_typevar_A_1]:  #183 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U2a))(p, _blank)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token)  #183 (line in Coconut source)


@memoize()  #186 (line in Coconut source)
@_coconut_tco  #187 (line in Coconut source)
@_coconut_lazy_annotated  #187 (line in Coconut source)
def _sign(c: str) -> Parsec[str]:  #187 (line in Coconut source)
    return _coconut_tail_call_of(_token)(_matching(re.escape(c), show(c)))  #187 (line in Coconut source)



@memoize()  #190 (line in Coconut source)
@_coconut_tco  #191 (line in Coconut source)
@_coconut_lazy_annotated  #191 (line in Coconut source)
def _opening(c: str, strip: bool, inside: str, expected: str) -> Parsec[str]:  #191 (line in Coconut source)
    """
    What starts a tag: c, or c- and the whitespace before it (which goes away
    anyway, if it's to be stripped), or c+; and then what matches inside.
    """  #195 (line in Coconut source)
    _coconut_where_sign_0 = re.escape(c)  #199 (line in Coconut source)
    _coconut_where_space_0 = r"\s*" if strip else ""  #200 (line in Coconut source)


    return _coconut_tail_call_of(_matching)(  #196 (line in Coconut source)
        fr"(?:\s*{_coconut_where_sign_0}-|{_coconut_where_sign_0}\+|{_coconut_where_space_0}{_coconut_where_sign_0}(?![+-])){_BLANK}{inside}", expected)  #197 (line in Coconut source)


@memoize()  #203 (line in Coconut source)
@_coconut_tco  #204 (line in Coconut source)
@_coconut_lazy_annotated  #204 (line in Coconut source)
def _closing(c: str, strip: bool, after: str) -> Parsec[str]:  #204 (line in Coconut source)
    """What ends a tag, in the same way, and then after."""  #205 (line in Coconut source)
    _coconut_where_sign_1 = re.escape(c)  #207 (line in Coconut source)
    _coconut_where_space_1 = r"\s*" if strip else ""  #208 (line in Coconut source)


    return _coconut_tail_call_of(_matching)(fr"{_BLANK}(?:-{_coconut_where_sign_1}\s*|\+{_coconut_where_sign_1}|{_coconut_where_sign_1}{_coconut_where_space_1}){after}", show(c))  #206 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def _open(which: _coconut.typing.Callable[[Delimiters], str], inside: str="") -> Parsec[str]:  #211 (line in Coconut source)
    return _coconut_tail_call_of(_inState)(  #211 (line in Coconut source)
        lambda st: _opening(  #212 (line in Coconut source)
            which(st.delimiters),  #213 (line in Coconut source)
            st.options.poLStripBlocks,  #214 (line in Coconut source)
            inside,  #215 (line in Coconut source)
            show(which(st.delimiters))))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open)  #211 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def _close(which: _coconut.typing.Callable[[Delimiters], str]) -> Parsec[str]:  #221 (line in Coconut source)
    return _coconut_tail_call_of(_inState)(lambda st: _closing(which(st.delimiters), st.options.poTrimBlocks, ""))  #222 (line in Coconut source)


#: the end of a tag, and of its line, and the indentation of the next line that
#: is to be taken away
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_close)  #221 (line in Coconut source)


_close_tag = _inState(lambda st: _closing(  #227 (line in Coconut source)
    st.delimiters.delimCloseTag,  #228 (line in Coconut source)
    st.options.poTrimBlocks,  #229 (line in Coconut source)
    "" if st.options.poKeepTrailingNewline  #230 (line in Coconut source)
    else fr"(?:\n(?:{re.escape(st.stripIndent)})?)?"))  #231 (line in Coconut source)


@memoize()  #235 (line in Coconut source)
@_coconut_tco  #236 (line in Coconut source)
@_coconut_lazy_annotated  #236 (line in Coconut source)
def _start_tag(name: str) -> Parsec[str]:  #236 (line in Coconut source)
    return _coconut_tail_call_of(_inState)(lambda st: _opening(  #236 (line in Coconut source)
        st.delimiters.delimOpenTag,  #237 (line in Coconut source)
        st.options.poLStripBlocks,  #238 (line in Coconut source)
        name + _END + _BLANK,  #239 (line in Coconut source)
        show(f"{st.delimiters.delimOpenTag} {name}")))  #240 (line in Coconut source)



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #244 (line in Coconut source)

@_coconut_tco  #245 (line in Coconut source)
def _tag(name: str, inside: Parsec[_coconut_typevar_A_2]) -> Parsec[_coconut_typevar_A_2]:  #244 (line in Coconut source)
    """{% name inside %}"""  #245 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U2a))((_coconut_op_U2a_U3e)(_start_tag(name), inside), _close_tag)  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tag)  #244 (line in Coconut source)


_nothing_inside: Parsec[Unit] = pure(())  #249 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #249 (line in Coconut source)


@memoize()  #252 (line in Coconut source)
@_coconut_tco  #253 (line in Coconut source)
@_coconut_lazy_annotated  #253 (line in Coconut source)
def _simple_tag(name: str) -> Parsec[Unit]:  #253 (line in Coconut source)
    return _coconut_tail_call_of(_tag)(name, _nothing_inside)  #253 (line in Coconut source)



_null: Parsec[_Stmt] = getPosition.__fmap__(NullS)  #256 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #256 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def _joined(pos: SourcePos, statements: _coconut.typing.Sequence[_Stmt]) -> _Stmt:  #259 (line in Coconut source)
    """Statements as one, without those that do nothing."""  #260 (line in Coconut source)
    _coconut_where_real_0 = [s for s in statements if not (isinstance)(s, NullS)]  #266 (line in Coconut source)


    if not _coconut_where_real_0:  #262 (line in Coconut source)
        return _coconut_tail_call_of(NullS)(pos)  #262 (line in Coconut source)
    if len(_coconut_where_real_0) == 1:  #263 (line in Coconut source)
        return _coconut_where_real_0[0]  #263 (line in Coconut source)
    return _coconut_tail_call_of(MultiS)(pos, _coconut_where_real_0)  #264 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #259 (line in Coconut source)


@lazy  #269 (line in Coconut source)
@do  #270 (line in Coconut source)
@_coconut_lazy_annotated  #271 (line in Coconut source)
async def _template() -> Parsec[Template[SourcePos]]:  #271 (line in Coconut source)
    pos = await getPosition  #272 (line in Coconut source)
    parent = await optionMaybe((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(  #273 (line in Coconut source)
        try_((_coconut_op_U2a_U3e)(spaces, _start_tag("extends"))), _string_literal), _close_tag))  #274 (line in Coconut source)
    _coconut_case_match_to_0 = parent  #276 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #277 (line in Coconut source)
    if TYPE_CHECKING:  #277 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #277 (line in Coconut source)
        _coconut_match_set_name_name = _coconut.unmatched  #277 (line in Coconut source)
        name = _coconut.unmatched  #277 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #277 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #277 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #277 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_0[0]  #277 (line in Coconut source)
            _coconut_case_match_check_0 = True  #277 (line in Coconut source)
    if _coconut_case_match_check_0:  #277 (line in Coconut source)
        name = _coconut_match_set_name_name  #277 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #277 (line in Coconut source)
        own = await ((_coconut_op_U2a_U3e)(_between_blocks, many((_coconut_op_U3c_U2a)(_block, _between_blocks))))  #278 (line in Coconut source)
        return getState.__fmap__(lambda st: Template(  #279 (line in Coconut source)
            NullS(pos),  #280 (line in Coconut source)
            (frozendict)({**st.blocks, **dict(own)}),  #281 (line in Coconut source)
            T.cast(T.Any, Just(_Include(name, pos)))))  #282 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #284 (line in Coconut source)
        if TYPE_CHECKING:  #284 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #284 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #284 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #284 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #284 (line in Coconut source)
                _coconut_case_match_check_0 = True  #284 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #284 (line in Coconut source)
            body = await _statements  #285 (line in Coconut source)
            return getState.__fmap__(lambda st: Template(body, st.blocks))  #286 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #276 (line in Coconut source)
        if TYPE_CHECKING:  #276 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #276 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #276 (line in Coconut source)
                _coconut.match_already_handled()  #276 (line in Coconut source)
            else:  #276 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #276 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #276 (line in Coconut source)
            assert not _coconut.isinstance(parent, (_coconut.unhandled_data_type(Just, 1)[0] or Just, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing))  #276 (line in Coconut source)


_between_blocks = lazy(lambda: (_coconut_op_U2a_U3e)(spaces, skipMany((_coconut_op_U2a_U3e)(_comment, spaces))))  #289 (line in Coconut source)


_statements: Parsec[_Stmt] = lazy(lambda: getPosition.__bind__(  #292 (line in Coconut source)
    lambda pos: many(try_(_statement)).__fmap__(_coconut_partial(_joined, pos))))  #293 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #292 (line in Coconut source)


_statement: Parsec[_Stmt] = lazy(lambda: ((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(  #297 (line in Coconut source)
    _interpolation, _comment), _tag_statement), _literal)))  #298 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #297 (line in Coconut source)


@lazy  #302 (line in Coconut source)
@do  #303 (line in Coconut source)
@_coconut_lazy_annotated  #304 (line in Coconut source)
async def _interpolation() -> Parsec[_Stmt]:  #304 (line in Coconut source)
    pos = await getPosition  #305 (line in Coconut source)
    await _open(((lambda _coconut_obj: _coconut_obj.delimOpenInterpolation) if TYPE_CHECKING else _coconut.operator.attrgetter("delimOpenInterpolation")))  #306 (line in Coconut source)
    expr = await _token(_expression)  #307 (line in Coconut source)
    await _close(((lambda _coconut_obj: _coconut_obj.delimCloseInterpolation) if TYPE_CHECKING else _coconut.operator.attrgetter("delimCloseInterpolation")))  #308 (line in Coconut source)
    return pure(InterpolationS(pos, expr))  #309 (line in Coconut source)



@memoize()  #312 (line in Coconut source)
@_coconut_tco  #313 (line in Coconut source)
@_coconut_lazy_annotated  #313 (line in Coconut source)
def _any_opening(delimiters: Delimiters) -> re.Pattern[str]:  #313 (line in Coconut source)
    return _coconut_tail_call_of(re.compile)("|".join([re.escape(c) for c in sorted((  #314 (line in Coconut source)
        delimiters.delimOpenInterpolation,  #315 (line in Coconut source)
        delimiters.delimOpenTag,  #316 (line in Coconut source)
        delimiters.delimOpenComment)  #317 (line in Coconut source)
        , key=len, reverse=True)]))  #318 (line in Coconut source)



@_coconut_tco  #321 (line in Coconut source)
def _literal_of(state: _State, rest: str) -> str:  #321 (line in Coconut source)
    """The text up to the next tag, and the whitespace that it takes away."""  #322 (line in Coconut source)
    found = _any_opening(state.delimiters).search(rest)  #323 (line in Coconut source)
    if found is None:  #324 (line in Coconut source)
        return rest  #325 (line in Coconut source)
    text = rest[:found.start()]  #326 (line in Coconut source)
    sign = rest[found.end():found.end() + 1]  #327 (line in Coconut source)
    strips = sign == "-" or (state.options.poLStripBlocks and sign != "+")  #328 (line in Coconut source)
    if strips:  #329 (line in Coconut source)
        return _coconut_tail_call_of(text.rstrip)()  #329 (line in Coconut source)
    return text  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_literal_of)  #321 (line in Coconut source)


@lazy  #332 (line in Coconut source)
@do  #333 (line in Coconut source)
@_coconut_lazy_annotated  #334 (line in Coconut source)
async def _literal() -> Parsec[_Stmt]:  #334 (line in Coconut source)
    pos = await getPosition  #335 (line in Coconut source)
    state = await getState  #336 (line in Coconut source)
    rest = await getInput  #337 (line in Coconut source)
    text = _literal_of(state, rest)  #338 (line in Coconut source)
    if not text:  #339 (line in Coconut source)
        return unexpected(repr(rest[:2])) if rest else parserZero  #340 (line in Coconut source)
    await string(text)  #341 (line in Coconut source)
    return pure(LiteralS(  #342 (line in Coconut source)
        pos, unsafeRawHtml(text.replace("\n" + state.stripIndent, "\n"))))  #343 (line in Coconut source)



@lazy  #347 (line in Coconut source)
@do  #348 (line in Coconut source)
@_coconut_lazy_annotated  #349 (line in Coconut source)
async def _comment() -> Parsec[_Stmt]:  #349 (line in Coconut source)
    pos = await getPosition  #350 (line in Coconut source)
    await _open(((lambda _coconut_obj: _coconut_obj.delimOpenComment) if TYPE_CHECKING else _coconut.operator.attrgetter("delimOpenComment")))  #351 (line in Coconut source)
    state = await getState  #352 (line in Coconut source)
    rest = await getInput  #353 (line in Coconut source)
    end = re.search(f"[-+]?{re.escape(state.delimiters.delimCloseComment)}", rest)  #354 (line in Coconut source)
    await string(rest if end is None else rest[:end.start()])  #355 (line in Coconut source)
    await _close(((lambda _coconut_obj: _coconut_obj.delimCloseComment) if TYPE_CHECKING else _coconut.operator.attrgetter("delimCloseComment")))  #356 (line in Coconut source)
    return pure(NullS(pos))  #357 (line in Coconut source)



@lazy  #360 (line in Coconut source)
@do  #361 (line in Coconut source)
@_coconut_lazy_annotated  #362 (line in Coconut source)
async def _tag_statement() -> Parsec[_Stmt]:  #362 (line in Coconut source)
    """
    Any statement in a tag: the tag's name says which parser to go on with.
    """  #365 (line in Coconut source)
    pos = await getPosition  #366 (line in Coconut source)
    name = await try_(  #367 (line in Coconut source)
        ((_coconut_op_U2a_U3e)(_open(((lambda _coconut_obj: _coconut_obj.delimOpenTag) if TYPE_CHECKING else _coconut.operator.attrgetter("delimOpenTag"))), _token(_identifier))).__bind__(lambda name: (  #368 (line in Coconut source)
            pure(name) if name in _STATEMENTS else unexpected(f"tag {show(name)}"))))  #369 (line in Coconut source)
    return _STATEMENTS[name](pos)  #372 (line in Coconut source)



@do  #375 (line in Coconut source)
@_coconut_lazy_annotated  #376 (line in Coconut source)
async def _if(pos: SourcePos) -> Parsec[_Stmt]:  #376 (line in Coconut source)
    condition = await ((_coconut_op_U3c_U2a)(_expression, _close_tag))  #377 (line in Coconut source)
    yes = await _statements  #378 (line in Coconut source)
    no = await _else_branch  #379 (line in Coconut source)
    await _simple_tag("endif")  #380 (line in Coconut source)
    return pure(IfS(pos, condition, yes, no))  #381 (line in Coconut source)



@lazy  #384 (line in Coconut source)
@do  #385 (line in Coconut source)
@_coconut_lazy_annotated  #386 (line in Coconut source)
async def _elif() -> Parsec[_Stmt]:  #386 (line in Coconut source)
    pos = await getPosition  #387 (line in Coconut source)
    condition = await _tag("elif", _expression)  #388 (line in Coconut source)
    yes = await _statements  #389 (line in Coconut source)
    no = await _else_branch  #390 (line in Coconut source)
    return pure(IfS(pos, condition, yes, no))  #391 (line in Coconut source)



_else = lazy(lambda: (_coconut_op_U2a_U3e)(_simple_tag("else"), _statements))  #394 (line in Coconut source)
_else_branch: Parsec[_Stmt] = lazy(lambda: (_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(_elif, _else), _null))  #395 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #395 (line in Coconut source)


@do  #398 (line in Coconut source)
@_coconut_lazy_annotated  #399 (line in Coconut source)
async def _try(pos: SourcePos) -> Parsec[_Stmt]:  #399 (line in Coconut source)
    await _close_tag  #400 (line in Coconut source)
    tried = await _statements  #401 (line in Coconut source)
    catches = await many(_catch)  #402 (line in Coconut source)
    last = await ((_coconut_op_U3c_U7c_U3e)((_coconut_op_U2a_U3e)(_simple_tag("finally"), _statements), _null))  #403 (line in Coconut source)
    await _simple_tag("endtry")  #404 (line in Coconut source)
    return pure(TryCatchS(pos, tried, catches, last))  #405 (line in Coconut source)



@lazy  #408 (line in Coconut source)
@do  #409 (line in Coconut source)
@_coconut_lazy_annotated  #410 (line in Coconut source)
async def _catch() -> Parsec[CatchBlock[SourcePos]]:  #410 (line in Coconut source)
    await _start_tag("catch")  #411 (line in Coconut source)
    what, name = await option((nothing, nothing), _catch_head)  #412 (line in Coconut source)
    await _close_tag  #413 (line in Coconut source)
    body = await _statements  #414 (line in Coconut source)
    return pure(CatchBlock(what, name, body))  #415 (line in Coconut source)



@lazy  #418 (line in Coconut source)
@do  #419 (line in Coconut source)
@_coconut_lazy_annotated  #420 (line in Coconut source)
async def _catch_head() -> Parsec[(_coconut.typing.Tuple[Maybe[str], Maybe[str]])]:  #420 (line in Coconut source)
    what = await _token(  #421 (line in Coconut source)
        (_coconut_op_U3c_U7c_U3e)(((_coconut_op_U3c_U24)(nothing, char("*"))), ((_coconut_op_U3c_U7c_U3e)(_string_literal, _identifier)).__fmap__(Just)))  #422 (line in Coconut source)
    name = await optionMaybe((_coconut_op_U2a_U3e)(_token(_keyword("as")), _identifier))  #424 (line in Coconut source)
    return pure((what, name))  #425 (line in Coconut source)



@do  #428 (line in Coconut source)
@_coconut_lazy_annotated  #429 (line in Coconut source)
async def _switch(pos: SourcePos) -> Parsec[_Stmt]:  #429 (line in Coconut source)
    pivot = await ((_coconut_op_U3c_U2a)(_expression, _close_tag))  #430 (line in Coconut source)
    cases = await ((_coconut_op_U2a_U3e)(spaces, many((_coconut_op_U3c_U2a)(_case, spaces))))  #431 (line in Coconut source)
    default = await ((_coconut_op_U3c_U7c_U3e)(  #432 (line in Coconut source)
        between(_simple_tag("default"), (_coconut_op_U3c_U2a)(_simple_tag("enddefault"), spaces), _statements),  #433 (line in Coconut source)
        _null))  #434 (line in Coconut source)
    await _simple_tag("endswitch")  #436 (line in Coconut source)
    return pure(SwitchS(pos, pivot, cases, default))  #437 (line in Coconut source)



@lazy  #440 (line in Coconut source)
@do  #441 (line in Coconut source)
@_coconut_lazy_annotated  #442 (line in Coconut source)
async def _case() -> Parsec[(_coconut.typing.Tuple[_Expr, _Stmt])]:  #442 (line in Coconut source)
    value = await _tag("case", _expression)  #443 (line in Coconut source)
    body = await _statements  #444 (line in Coconut source)
    await _simple_tag("endcase")  #445 (line in Coconut source)
    return pure((value, body))  #446 (line in Coconut source)



@do  #449 (line in Coconut source)
@_coconut_lazy_annotated  #450 (line in Coconut source)
async def _assignment(pos: SourcePos) -> Parsec[_Stmt]:  #450 (line in Coconut source)
    name = await _token(_identifier)  #451 (line in Coconut source)
    await _sign("=")  #452 (line in Coconut source)
    value = await _token(_expression)  #453 (line in Coconut source)
    return pure(SetVarS(pos, name, value))  #454 (line in Coconut source)



@do  #457 (line in Coconut source)
@_coconut_lazy_annotated  #458 (line in Coconut source)
async def _block_statement(pos: SourcePos) -> Parsec[_Stmt]:  #458 (line in Coconut source)
    name, block = await _rest_of_block  #459 (line in Coconut source)
    await modifyState(lambda st: st._replace(blocks=st.blocks | {name: block}))  #460 (line in Coconut source)
    return pure(BlockRefS(pos, name))  #461 (line in Coconut source)



_block = lazy(lambda: (_coconut_op_U2a_U3e)(_start_tag("block"), _rest_of_block))  #464 (line in Coconut source)


@lazy  #467 (line in Coconut source)
@do  #468 (line in Coconut source)
@_coconut_lazy_annotated  #469 (line in Coconut source)
async def _rest_of_block() -> Parsec[(_coconut.typing.Tuple[str, Block[SourcePos]])]:  #469 (line in Coconut source)
    name = await ((_coconut_op_U3c_U2a)(_identifier, _close_tag))  #470 (line in Coconut source)
    body = await _statements  #471 (line in Coconut source)
    await _end_of("endblock", name)  #472 (line in Coconut source)
    return pure((name, Block(body)))  #473 (line in Coconut source)



@_coconut_tco  #476 (line in Coconut source)
def _end_of(tag: str, name: str) -> Parsec[Unit]:  #476 (line in Coconut source)
    """{% endblock %}, or {% endblock name %}"""  #477 (line in Coconut source)
    return _coconut_tail_call_of(_tag)(tag, optional(_token(string_(name))))  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_end_of)  #476 (line in Coconut source)


_params = option([], lazy(lambda: _group("(", ")", _identifier)))  #481 (line in Coconut source)


@do  #484 (line in Coconut source)
@_coconut_lazy_annotated  #485 (line in Coconut source)
async def _macro(pos: SourcePos) -> Parsec[_Stmt]:  #485 (line in Coconut source)
    name = await _token(_identifier)  #486 (line in Coconut source)
    params = await ((_coconut_op_U3c_U2a)(_params, _close_tag))  #487 (line in Coconut source)
    body = await _statements  #488 (line in Coconut source)
    await _end_of("endmacro", name)  #489 (line in Coconut source)
    return pure(DefMacroS(pos, name, Macro(params, body)))  #490 (line in Coconut source)



@do  #493 (line in Coconut source)
@_coconut_lazy_annotated  #494 (line in Coconut source)
async def _call(pos: SourcePos) -> Parsec[_Stmt]:  #494 (line in Coconut source)
    params = await _params  #495 (line in Coconut source)
    called = await ((_coconut_op_U3c_U2a)(_expression, _close_tag))  #496 (line in Coconut source)
    body = await _statements  #497 (line in Coconut source)
    await _simple_tag("endcall")  #498 (line in Coconut source)
    return pure(ScopedS(pos, MultiS(pos, [  #499 (line in Coconut source)
        DefMacroS(pos, "caller", Macro(params, body)),  #500 (line in Coconut source)
        InterpolationS(pos, called)])))  #501 (line in Coconut source)



@_coconut_tco  #505 (line in Coconut source)
def _enclosed(  #505 (line in Coconut source)
    name: str,  #506 (line in Coconut source)
    make: _coconut.typing.Callable[[SourcePos, _Stmt], _Stmt],  #507 (line in Coconut source)
    inside: Parsec[_Stmt],  #508 (line in Coconut source)
    pos: SourcePos  #509 (line in Coconut source)
    ) -> Parsec[_Stmt]:  #510 (line in Coconut source)
    """{% name %}inside{% endname %}"""  #511 (line in Coconut source)
    return _coconut_tail_call_of(((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(_close_tag, inside), _simple_tag("end" + name))).__fmap__)(_coconut_partial(make, pos))  #512 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_enclosed)  #505 (line in Coconut source)


@do  #515 (line in Coconut source)
@_coconut_lazy_annotated  #516 (line in Coconut source)
async def _indent(pos: SourcePos) -> Parsec[_Stmt]:  #516 (line in Coconut source)
    indentation = await (  #517 (line in Coconut source)
        (_coconut_op_U3c_U2a)(((_coconut_op_U3c_U7c_U3e)(_expression, pure(StringLiteralE(pos, "  ")))), _close_tag))  #518 (line in Coconut source)
    before = await _matching(r"[ \t]*")  #520 (line in Coconut source)
    outside = await getState  #521 (line in Coconut source)
    await modifyState(_coconut.operator.methodcaller("_replace", stripIndent=before))  #522 (line in Coconut source)
    body = await _statements  #523 (line in Coconut source)
    await modifyState(_coconut.operator.methodcaller("_replace", stripIndent=outside.stripIndent))  #524 (line in Coconut source)
    await _simple_tag("endindent")  #525 (line in Coconut source)
    return pure(IndentS(pos, indentation, body))  #526 (line in Coconut source)



@do  #529 (line in Coconut source)
@_coconut_lazy_annotated  #530 (line in Coconut source)
async def _for(pos: SourcePos) -> Parsec[_Stmt]:  #530 (line in Coconut source)
    head = await ((_coconut_op_U3c_U2a)(_for_head, _close_tag))  #531 (line in Coconut source)
    body = await _statements  #532 (line in Coconut source)
    otherwise = await optionMaybe(_else)  #533 (line in Coconut source)
    await _simple_tag("endfor")  #534 (line in Coconut source)
    return pure(_loop(pos, head, body, otherwise))  #535 (line in Coconut source)



if TYPE_CHECKING:  #538 (line in Coconut source)
    _ForHead = _coconut.TypeAliasType("_ForHead", '(_coconut.typing.Tuple[_Expr, str, Maybe[str]])')  # type: _coconut.typing.TypeAlias  #538 (line in Coconut source)
else:  #538 (line in Coconut source)
    _ForHead = _coconut_type_alias('_ForHead', '(_coconut.typing.Tuple[_Expr, str, Maybe[str]])', _coconut.globals())  #538 (line in Coconut source)



@_coconut_tco  #541 (line in Coconut source)
def _loop(  #541 (line in Coconut source)
    pos: SourcePos,  #542 (line in Coconut source)
    head: _ForHead,  #543 (line in Coconut source)
    body: _Stmt,  #544 (line in Coconut source)
    otherwise: Maybe[_Stmt]  #545 (line in Coconut source)
    ) -> _Stmt:  #546 (line in Coconut source)
    _coconut_where_iteree_0, _coconut_where_name_0, _coconut_where_index_0 = head  #548 (line in Coconut source)
    _coconut_where_loop_0: _Stmt = ForS(pos, _coconut_where_index_0, _coconut_where_name_0, _coconut_where_iteree_0, body)  #549 (line in Coconut source)


    return _coconut_tail_call_of(maybe)(_coconut_where_loop_0, lambda no: IfS(pos, _coconut_where_iteree_0, _coconut_where_loop_0, no), otherwise)  #547 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_loop)  #541 (line in Coconut source)


@_coconut_tco  #552 (line in Coconut source)
def _include(pos: SourcePos, name: str) -> _Stmt:  #552 (line in Coconut source)
    return _coconut_tail_call_of(PreprocessedIncludeS)(pos, T.cast(T.Any, _Include(name, pos)))  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_include)  #552 (line in Coconut source)


@lazy  #556 (line in Coconut source)
@do  #557 (line in Coconut source)
@_coconut_lazy_annotated  #558 (line in Coconut source)
async def _for_head() -> Parsec[_ForHead]:  #558 (line in Coconut source)
    head = await ((_coconut_op_U3c_U7c_U3e)(try_(_for_in), _for_as))  #559 (line in Coconut source)
    await optional(_token(_keyword("recursive")))  #560 (line in Coconut source)
    return pure(head)  #561 (line in Coconut source)



@lazy  #564 (line in Coconut source)
@do  #565 (line in Coconut source)
@_coconut_lazy_annotated  #566 (line in Coconut source)
async def _iterator() -> Parsec[(_coconut.typing.Tuple[str, Maybe[str]])]:  #566 (line in Coconut source)
    first = await _token(_identifier)  #567 (line in Coconut source)
    second = await optionMaybe((_coconut_op_U2a_U3e)(_sign(","), _token(_identifier)))  #568 (line in Coconut source)
    return pure(maybe((first, nothing), lambda name: (name, Just(first)), second))  #569 (line in Coconut source)



@lazy  #572 (line in Coconut source)
@do  #573 (line in Coconut source)
@_coconut_lazy_annotated  #574 (line in Coconut source)
async def _for_in() -> Parsec[_ForHead]:  #574 (line in Coconut source)
    name, index = await ((_coconut_op_U3c_U3f_U3e)(_iterator, "iteration variables"))  #575 (line in Coconut source)
    await _token(_keyword("in"))  #576 (line in Coconut source)
    iteree = await _expression  #577 (line in Coconut source)
    return pure((iteree, name, index))  #578 (line in Coconut source)



@lazy  #581 (line in Coconut source)
@do  #582 (line in Coconut source)
@_coconut_lazy_annotated  #583 (line in Coconut source)
async def _for_as() -> Parsec[_ForHead]:  #583 (line in Coconut source)
    iteree = await _token(_expression)  #584 (line in Coconut source)
    await _token(_keyword("as"))  #585 (line in Coconut source)
    name, index = await ((_coconut_op_U3c_U3f_U3e)(_iterator, "iteration variables"))  #586 (line in Coconut source)
    return pure((iteree, name, index))  #587 (line in Coconut source)



_STATEMENTS: T.Dict[str, _coconut.typing.Callable[[SourcePos], Parsec[_Stmt]]] = {  #590 (line in Coconut source)
    "if": _if,  #591 (line in Coconut source)
    "try": _try,  #592 (line in Coconut source)
    "switch": _switch,  #593 (line in Coconut source)
    "set": lambda pos: (_coconut_op_U3c_U2a)(_assignment(pos), _close_tag),  #594 (line in Coconut source)
    "for": _for,  #595 (line in Coconut source)
    "include": lambda pos: ((_coconut_op_U3c_U2a)(_string_literal, _close_tag)).__fmap__(_coconut_partial(_include, pos)),  #596 (line in Coconut source)
    "macro": _macro,  #597 (line in Coconut source)
    "block": _block_statement,  #598 (line in Coconut source)
    "call": _call,  #599 (line in Coconut source)
    "scope": _coconut_partial(_enclosed, "scope", ScopedS, _statements),  #600 (line in Coconut source)
    "indent": _indent,  #601 (line in Coconut source)
    "script": _coconut_lambda_partial(_enclosed, "script", lambda _, s: s, lazy(lambda: _script_statements))}  #602 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #590 (line in Coconut source)


# Scripts:


_script_statements: Parsec[_Stmt] = lazy(lambda: (_coconut_op_U2a_U3e)(_blank, getPosition.__bind__(  #609 (line in Coconut source)
    lambda pos: many(try_(_script_statement)).__fmap__(_coconut_partial(_joined, pos)))))  #610 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #609 (line in Coconut source)


_script_statement: Parsec[_Stmt] = lazy(lambda: ((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(  #614 (line in Coconut source)
    between(_sign("{"), _sign("}"), _script_statements),  #615 (line in Coconut source)
    _script_keyword),  #616 (line in Coconut source)
    _script_expression)))  #617 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #614 (line in Coconut source)


@lazy  #621 (line in Coconut source)
@do  #622 (line in Coconut source)
@_coconut_lazy_annotated  #623 (line in Coconut source)
async def _script_keyword() -> Parsec[_Stmt]:  #623 (line in Coconut source)
    pos = await getPosition  #624 (line in Coconut source)
    name = await choice([_keyword(name) for name in _SCRIPT_STATEMENTS])  #625 (line in Coconut source)
    await _blank  #626 (line in Coconut source)
    return _SCRIPT_STATEMENTS[name](pos)  #627 (line in Coconut source)



@lazy  #630 (line in Coconut source)
@do  #631 (line in Coconut source)
@_coconut_lazy_annotated  #632 (line in Coconut source)
async def _script_expression() -> Parsec[_Stmt]:  #632 (line in Coconut source)
    pos = await getPosition  #633 (line in Coconut source)
    expr = await ((_coconut_op_U3c_U2a)(_token(_expression), _sign(";")))  #634 (line in Coconut source)
    return pure(ExpressionS(pos, expr))  #635 (line in Coconut source)



_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #638 (line in Coconut source)

@_coconut_tco  #639 (line in Coconut source)
def _parenthesized(p: Parsec[_coconut_typevar_A_3]) -> Parsec[_coconut_typevar_A_3]:  #638 (line in Coconut source)
    return _coconut_tail_call_of(between)(_sign("("), _sign(")"), _token(p))  #639 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parenthesized)  #638 (line in Coconut source)


@do  #642 (line in Coconut source)
@_coconut_lazy_annotated  #643 (line in Coconut source)
async def _script_if(pos: SourcePos) -> Parsec[_Stmt]:  #643 (line in Coconut source)
    condition = await _parenthesized(_expression)  #644 (line in Coconut source)
    yes = await _script_statement  #645 (line in Coconut source)
    no = await ((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(  #646 (line in Coconut source)
        getPosition.__bind__(lambda pos: (_coconut_op_U2a_U3e)(_token(_keyword("elif")), _script_if(pos))),  #647 (line in Coconut source)
        _script_else),  #648 (line in Coconut source)
        _null))  #649 (line in Coconut source)
    return pure(IfS(pos, condition, yes, no))  #651 (line in Coconut source)



_script_else = lazy(lambda: (_coconut_op_U2a_U3e)(_token(_keyword("else")), _script_statement))  #654 (line in Coconut source)


@do  #657 (line in Coconut source)
@_coconut_lazy_annotated  #658 (line in Coconut source)
async def _script_switch(pos: SourcePos) -> Parsec[_Stmt]:  #658 (line in Coconut source)
    pivot = await _parenthesized(_expression)  #659 (line in Coconut source)
    await _sign("{")  #660 (line in Coconut source)
    cases = await many(_script_case)  #661 (line in Coconut source)
    default = await (  #662 (line in Coconut source)
        (_coconut_op_U3c_U7c_U3e)(((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(_token(_keyword("default")), _sign(":")), _script_statement)), _null))  #663 (line in Coconut source)
    await _sign("}")  #665 (line in Coconut source)
    return pure(SwitchS(pos, pivot, cases, default))  #666 (line in Coconut source)



@lazy  #669 (line in Coconut source)
@do  #670 (line in Coconut source)
@_coconut_lazy_annotated  #671 (line in Coconut source)
async def _script_case() -> Parsec[(_coconut.typing.Tuple[_Expr, _Stmt])]:  #671 (line in Coconut source)
    await _token(_keyword("case"))  #672 (line in Coconut source)
    value = await _token(_expression)  #673 (line in Coconut source)
    await _sign(":")  #674 (line in Coconut source)
    body = await _script_statement  #675 (line in Coconut source)
    return pure((value, body))  #676 (line in Coconut source)



@do  #679 (line in Coconut source)
@_coconut_lazy_annotated  #680 (line in Coconut source)
async def _script_macro(pos: SourcePos) -> Parsec[_Stmt]:  #680 (line in Coconut source)
    name = await _token(_identifier)  #681 (line in Coconut source)
    params = await _token(_params)  #682 (line in Coconut source)
    body = await _script_statement  #683 (line in Coconut source)
    return pure(DefMacroS(pos, name, Macro(params, body)))  #684 (line in Coconut source)



@do  #687 (line in Coconut source)
@_coconut_lazy_annotated  #688 (line in Coconut source)
async def _script_for(pos: SourcePos) -> Parsec[_Stmt]:  #688 (line in Coconut source)
    head = await _parenthesized(_for_head)  #689 (line in Coconut source)
    body = await _script_statement  #690 (line in Coconut source)
    otherwise = await optionMaybe(_script_else)  #691 (line in Coconut source)
    return pure(_loop(pos, head, body, otherwise))  #692 (line in Coconut source)



_SCRIPT_STATEMENTS: T.Dict[str, _coconut.typing.Callable[[SourcePos], Parsec[_Stmt]]] = {  #695 (line in Coconut source)
    "echo": lambda pos: ((_coconut_op_U3c_U2a)(  #696 (line in Coconut source)
        _parenthesized(_expression), _sign(";"))).  #697 (line in Coconut source)
    __fmap__(_coconut_partial(InterpolationS, pos)),  #698 (line in Coconut source)
    "if": _script_if,  #699 (line in Coconut source)
    "switch": _script_switch,  #700 (line in Coconut source)
    "set": lambda pos: (_coconut_op_U3c_U2a)(_assignment(pos), _sign(";")),  #701 (line in Coconut source)
    "for": _script_for,  #702 (line in Coconut source)
    "include": lambda pos: ((_coconut_op_U3c_U2a)(  #703 (line in Coconut source)
        _parenthesized(_string_literal), _sign(";"))).  #704 (line in Coconut source)
    __fmap__(_coconut_partial(_include, pos)),  #705 (line in Coconut source)
    "macro": _script_macro,  #706 (line in Coconut source)
    "scope": lambda pos: _script_statement.__fmap__(lambda s: ScopedS(pos, s))}  #707 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #695 (line in Coconut source)


# Expressions:


_expression: Parsec[_Expr] = lazy(lambda: (_coconut_op_U3c_U7c_U3e)(_lambda, _ternary))  #714 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #714 (line in Coconut source)


@lazy  #717 (line in Coconut source)
@do  #718 (line in Coconut source)
@_coconut_lazy_annotated  #719 (line in Coconut source)
async def _lambda() -> Parsec[_Expr]:  #719 (line in Coconut source)
    pos = await getPosition  #720 (line in Coconut source)
    params = await try_((_coconut_op_U3c_U2a)(_group("(", ")", _identifier), _sign("->")))  #721 (line in Coconut source)
    body = await _expression  #722 (line in Coconut source)
    return pure(LambdaE(pos, params, body))  #723 (line in Coconut source)



@lazy  #726 (line in Coconut source)
@do  #727 (line in Coconut source)
@_coconut_lazy_annotated  #728 (line in Coconut source)
async def _ternary() -> Parsec[_Expr]:  #728 (line in Coconut source)
    pos = await getPosition  #729 (line in Coconut source)
    first = await _token(_boolean)  #730 (line in Coconut source)
    return (_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(_c_ternary(pos, first), _python_ternary(pos, first)), pure(first))  #731 (line in Coconut source)



@do  #734 (line in Coconut source)
@_coconut_lazy_annotated  #735 (line in Coconut source)
async def _c_ternary(pos: SourcePos, condition: _Expr) -> Parsec[_Expr]:  #735 (line in Coconut source)
    yes = await try_((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(_sign("?"), _token(_expression)), _sign(":")))  #736 (line in Coconut source)
    no = await _expression  #737 (line in Coconut source)
    return pure(TernaryE(pos, condition, yes, no))  #738 (line in Coconut source)



@do  #741 (line in Coconut source)
@_coconut_lazy_annotated  #742 (line in Coconut source)
async def _python_ternary(pos: SourcePos, yes: _Expr) -> Parsec[_Expr]:  #742 (line in Coconut source)
    await _token(_keyword("if"))  #743 (line in Coconut source)
    condition = await _token(_boolean)  #744 (line in Coconut source)
    await _token(_keyword("else"))  #745 (line in Coconut source)
    no = await _expression  #746 (line in Coconut source)
    return pure(TernaryE(pos, condition, yes, no))  #747 (line in Coconut source)



@_coconut_tco  #750 (line in Coconut source)
def _call_of(pos: SourcePos, name: str, *args: _Expr) -> _Expr:  #750 (line in Coconut source)
    return _coconut_tail_call_of(CallE)(pos, VarE(pos, name), [(nothing, arg) for arg in args])  #751 (line in Coconut source)


#: the operators, each of them a function, from the ones that bind tightest
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call_of)  #750 (line in Coconut source)


_OPERATORS: T.Tuple[T.Dict[str, str], ...] = (  #755 (line in Coconut source)
    {"*": "product", "//": "int_ratio", "/": "ratio", "%": "modulo"},  #756 (line in Coconut source)
    {"+": "sum", "-": "difference", "~": "concat"}, {  #757 (line in Coconut source)
        "==": "equals",  #759 (line in Coconut source)
        "!=": "nequals",  #760 (line in Coconut source)
        ">=": "greaterEquals",  #761 (line in Coconut source)
        "<=": "lessEquals",  #762 (line in Coconut source)
        ">": "greater",  #763 (line in Coconut source)
        "<": "less"},  #764 (line in Coconut source)
    {"or": "any", "||": "any", "and": "all", "&&": "all"})  #766 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #755 (line in Coconut source)


def _any_of(table: T.Dict[str, str]) -> str:  #770 (line in Coconut source)
    """A pattern for operators that none of the same kind's characters follow."""  #771 (line in Coconut source)
    _coconut_where_signs_0 = "|".join(map(re.escape, table))  #773 (line in Coconut source)
    _coconut_where_others_0 = re.escape("".join(table))  #774 (line in Coconut source)


    return f"(?:{_coconut_where_signs_0})(?![{_coconut_where_others_0}])"  #772 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_any_of)  #770 (line in Coconut source)


_operator = _matching("|".join(map(_any_of, _OPERATORS)), "operator")  #777 (line in Coconut source)

#: an operator and its position, which starts an operand does, and the operand
if TYPE_CHECKING:  #780 (line in Coconut source)
    _Term = _coconut.TypeAliasType("_Term", '(_coconut.typing.Tuple[(_coconut.typing.Tuple[SourcePos, str]), SourcePos, _Expr])')  # type: _coconut.typing.TypeAlias  #780 (line in Coconut source)
else:  #780 (line in Coconut source)
    _Term = _coconut_type_alias('_Term', '(_coconut.typing.Tuple[(_coconut.typing.Tuple[SourcePos, str]), SourcePos, _Expr])', _coconut.globals())  #780 (line in Coconut source)



@lazy  #783 (line in Coconut source)
@do  #784 (line in Coconut source)
@_coconut_lazy_annotated  #785 (line in Coconut source)
async def _term() -> Parsec[_Term]:  #785 (line in Coconut source)
    at = await getPosition  #786 (line in Coconut source)
    sign = await _token(_operator)  #787 (line in Coconut source)
    start = await getPosition  #788 (line in Coconut source)
    right = await _token(_postfix)  #789 (line in Coconut source)
    return pure(((at, sign), start, right))  #790 (line in Coconut source)



@lazy  #793 (line in Coconut source)
@do  #794 (line in Coconut source)
@_coconut_lazy_annotated  #795 (line in Coconut source)
async def _boolean() -> Parsec[_Expr]:  #795 (line in Coconut source)
    """Operands with operators between them."""  #796 (line in Coconut source)
    pos = await getPosition  #797 (line in Coconut source)
    first = await _token(_postfix)  #798 (line in Coconut source)
    rest = await many(try_(_term))  #799 (line in Coconut source)
    if not rest:  #800 (line in Coconut source)
        return pure(first)  #801 (line in Coconut source)
    return pure(reduce(_grouped, _OPERATORS, (((pos, ""), pos, first), *rest))[0][2])  #802 (line in Coconut source)



def _grouped(  #805 (line in Coconut source)
    terms: T.Tuple[_Term, ...],  #806 (line in Coconut source)
    table: T.Dict[str, str]  #807 (line in Coconut source)
    ) -> T.Tuple[_Term, ...]:  #808 (line in Coconut source)
    """Terms with those that one kind of operators joins put together."""  #809 (line in Coconut source)
    def _coconut_where_join_0(done: T.Tuple[_Term, ...], term: _Term) -> T.Tuple[_Term, ...]:  #811 (line in Coconut source)
        (at, sign), _, right = term  #812 (line in Coconut source)
        if sign not in table:  #813 (line in Coconut source)
            return (*done, term)  #814 (line in Coconut source)
        before, start, left = done[-1]  #815 (line in Coconut source)
        called: _Expr = CallE(  #816 (line in Coconut source)
            start, VarE(at, table[sign]), [(nothing, left), (nothing, right)])  #817 (line in Coconut source)
        return (*done[:-1], (before, start, called))  #819 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_join_0, None, lambda: {"T": lambda: T, "_Term": lambda: _Term})  #811 (line in Coconut source)


    return reduce(_coconut_where_join_0, terms, ())  #810 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_grouped)  #805 (line in Coconut source)


@lazy  #822 (line in Coconut source)
@do  #823 (line in Coconut source)
@_coconut_lazy_annotated  #824 (line in Coconut source)
async def _postfix() -> Parsec[_Expr]:  #824 (line in Coconut source)
    pos = await getPosition  #825 (line in Coconut source)
    base = await _token(_atom)  #826 (line in Coconut source)
    changes = await many(try_(_token(_postfix_operator(pos))))  #827 (line in Coconut source)
    return pure(reduce(lambda e, change: change(e), changes, base))  #828 (line in Coconut source)



if TYPE_CHECKING:  #831 (line in Coconut source)
    _Change = _coconut.TypeAliasType("_Change", '_coconut.typing.Callable[[_Expr], _Expr]')  # type: _coconut.typing.TypeAlias  #831 (line in Coconut source)
else:  #831 (line in Coconut source)
    _Change = _coconut_type_alias('_Change', '_coconut.typing.Callable[[_Expr], _Expr]', _coconut.globals())  #831 (line in Coconut source)

if TYPE_CHECKING:  #832 (line in Coconut source)
    _Args = _coconut.TypeAliasType("_Args", '_coconut.typing.Sequence[(_coconut.typing.Tuple[Maybe[str], _Expr])]')  # type: _coconut.typing.TypeAlias  #832 (line in Coconut source)
else:  #832 (line in Coconut source)
    _Args = _coconut_type_alias('_Args', '_coconut.typing.Sequence[(_coconut.typing.Tuple[Maybe[str], _Expr])]', _coconut.globals())  #832 (line in Coconut source)



@do  #835 (line in Coconut source)
@_coconut_lazy_annotated  #836 (line in Coconut source)
async def _postfix_operator(pos: SourcePos) -> Parsec[_Change]:  #836 (line in Coconut source)
    at = await getPosition  #837 (line in Coconut source)
    sign = await _token(_matching(fr"[.\[(]|\|(?!\|)|is{_END}", "operator"))  #838 (line in Coconut source)
    return _POSTFIX[sign](pos, at)  #839 (line in Coconut source)



@do  #842 (line in Coconut source)
@_coconut_lazy_annotated  #843 (line in Coconut source)
async def _member(pos: SourcePos, _: SourcePos) -> Parsec[_Change]:  #843 (line in Coconut source)
    at = await getPosition  #844 (line in Coconut source)
    name = await _identifier  #845 (line in Coconut source)
    return pure(lambda e: MemberLookupE(pos, e, StringLiteralE(at, name)))  #846 (line in Coconut source)



_end_or_null = lazy(lambda: (_coconut_op_U3c_U7c_U3e)(try_(_expression), getPosition.__fmap__(NullLiteralE)))  #849 (line in Coconut source)


@_coconut_tco  #852 (line in Coconut source)
def _subscript(_: SourcePos, at: SourcePos) -> Parsec[_Change]:  #852 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U2a))(((_coconut_op_U3c_U7c_U3e)(try_(_slice(at)), _index(at))), _sign("]"))  #853 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_subscript)  #852 (line in Coconut source)


@do  #856 (line in Coconut source)
@_coconut_lazy_annotated  #857 (line in Coconut source)
async def _slice(pos: SourcePos) -> Parsec[_Change]:  #857 (line in Coconut source)
    start = await _token(_end_or_null)  #858 (line in Coconut source)
    await _sign(":")  #859 (line in Coconut source)
    length = await _token(_end_or_null)  #860 (line in Coconut source)
    return pure(lambda e: _call_of(pos, "slice", e, start, length))  #861 (line in Coconut source)



@do  #864 (line in Coconut source)
@_coconut_lazy_annotated  #865 (line in Coconut source)
async def _index(pos: SourcePos) -> Parsec[_Change]:  #865 (line in Coconut source)
    i = await _token(_expression)  #866 (line in Coconut source)
    return pure(lambda e: MemberLookupE(pos, e, i))  #867 (line in Coconut source)



_rest_of_arguments: Parsec[_Args] = lazy(lambda: (_coconut_op_U3c_U2a)(  #870 (line in Coconut source)
    sepBy(_token(_argument), _sign(",")), _sign(")")))  #871 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #870 (line in Coconut source)
_arguments = (_coconut_op_U2a_U3e)(_sign("("), _rest_of_arguments)  #873 (line in Coconut source)


@lazy  #876 (line in Coconut source)
@do  #877 (line in Coconut source)
@_coconut_lazy_annotated  #878 (line in Coconut source)
async def _argument() -> Parsec[(_coconut.typing.Tuple[Maybe[str], _Expr])]:  #878 (line in Coconut source)
    name = await optionMaybe(  #879 (line in Coconut source)
        try_((_coconut_op_U3c_U2a)(_token(_identifier), _token(_matching("=(?!=)")))))  #880 (line in Coconut source)
    value = await _expression  #882 (line in Coconut source)
    return pure((name, value))  #883 (line in Coconut source)



@_coconut_tco  #886 (line in Coconut source)
def _call_postfix(_: SourcePos, at: SourcePos) -> Parsec[_Change]:  #886 (line in Coconut source)
    return _coconut_tail_call_of(_rest_of_arguments.__fmap__)(lambda args: lambda e: CallE(at, e, args))  #887 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call_postfix)  #886 (line in Coconut source)


@do  #890 (line in Coconut source)
@_coconut_lazy_annotated  #891 (line in Coconut source)
async def _filter(_: SourcePos, pos: SourcePos) -> Parsec[_Change]:  #891 (line in Coconut source)
    func = await _token(_atom)  #892 (line in Coconut source)
    args = await option([], _arguments)  #893 (line in Coconut source)
    return pure(lambda e: CallE(pos, func, [(nothing, e), *args]))  #894 (line in Coconut source)



@do  #897 (line in Coconut source)
@_coconut_lazy_annotated  #898 (line in Coconut source)
async def _test(_: SourcePos, pos: SourcePos) -> Parsec[_Change]:  #898 (line in Coconut source)
    test = await _token(_atom)  #899 (line in Coconut source)
    args = await ((_coconut_op_U3c_U7c_U3e)(_arguments, option([], try_(_argument).__fmap__(lambda a: [a,]))))  #900 (line in Coconut source)
    return pure(lambda e: CallE(pos, _is_(test), [(nothing, e), *args]))  #901 (line in Coconut source)



_POSTFIX: T.Dict[str, _coconut.typing.Callable[[SourcePos, SourcePos], Parsec[_Change]]] = {  #904 (line in Coconut source)
    ".": _member,  #905 (line in Coconut source)
    "[": _subscript,  #906 (line in Coconut source)
    "(": _call_postfix,  #907 (line in Coconut source)
    "|": _filter,  #908 (line in Coconut source)
    "is": _test}  #909 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #904 (line in Coconut source)


if TYPE_CHECKING:  #913 (line in Coconut source)
    @_coconut_tco  #913 (line in Coconut source)
    def _is_(test: _Expr) -> _Expr:  #913 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, VarE, 'VarE', 2)  # type: _coconut_matched_fields  #915 (line in Coconut source)
        if _coconut.isinstance(test, VarE):  #915 (line in Coconut source)
            at = _coconut.data_fields_tuple(_coconut.fields_of(VarE)(test))[0]  #915 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(VarE)(test))[1]  #915 (line in Coconut source)
            return VarE(at, "is_" + name)  #915 (line in Coconut source)
        return test  #916 (line in Coconut source)


else:  #913 (line in Coconut source)
    @_coconut_tco  #913 (line in Coconut source)
    @_coconut_match_params('0 test', {"test": '_Expr', "return": '_Expr'})  #913 (line in Coconut source)
    def _is_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #913 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #913 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #913 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #913 (line in Coconut source)
        if not _coconut_match_check_0:  #915 (line in Coconut source)
            if _coconut_match_args_len == 1:  #915 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #915 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, VarE if TYPE_CHECKING or _coconut_type(VarE) is _coconut_type else _coconut_checkable(VarE)):  #915 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, VarE, 'VarE', 2)  # type: _coconut_matched_fields  #915 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #915 (line in Coconut source)
                        _coconut_match_set_name_at = _coconut_match_temp_3[0]  #915 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_3[1]  #915 (line in Coconut source)
                        if not _coconut_match_kwargs:  #915 (line in Coconut source)
                            _coconut_match_check_0 = True  #915 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #915 (line in Coconut source)
                        _coconut_match_check_0 = None  #915 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, VarE, 'VarE', 2, ())  #915 (line in Coconut source)
            if _coconut_match_check_0:  #915 (line in Coconut source)
                at = _coconut_match_set_name_at  #915 (line in Coconut source)
                name = _coconut_match_set_name_name  #915 (line in Coconut source)

                return _coconut_tail_call_of(VarE)(at, "is_" + name)  #915 (line in Coconut source)

        if not _coconut_match_check_0:  #916 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("test" in _coconut_match_kwargs)):  #916 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("test")  #916 (line in Coconut source)
                _coconut_match_set_name_test = _coconut_match_temp_4  #916 (line in Coconut source)
                if not _coconut_match_kwargs:  #916 (line in Coconut source)
                    _coconut_match_check_0 = True  #916 (line in Coconut source)
            if _coconut_match_check_0:  #916 (line in Coconut source)
                test = _coconut_match_set_name_test  #916 (line in Coconut source)

                return test  #916 (line in Coconut source)



        if not _coconut_match_check_0:  #913 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #913 (line in Coconut source)




_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #919 (line in Coconut source)

@_coconut_tco  #920 (line in Coconut source)
def _group(start: str, end: str, inside: Parsec[_coconut_typevar_A_4]) -> Parsec[T.List[_coconut_typevar_A_4]]:  #919 (line in Coconut source)
    return _coconut_tail_call_of(between)(_sign(start), _sign(end), sepBy(_token(inside), _sign(",")))  #920 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_group)  #919 (line in Coconut source)


@lazy  #923 (line in Coconut source)
@do  #924 (line in Coconut source)
@_coconut_lazy_annotated  #925 (line in Coconut source)
async def _pair() -> Parsec[(_coconut.typing.Tuple[_Expr, _Expr])]:  #925 (line in Coconut source)
    key = await _token(_expression)  #926 (line in Coconut source)
    await _sign(":")  #927 (line in Coconut source)
    value = await _expression  #928 (line in Coconut source)
    return pure((key, value))  #929 (line in Coconut source)



@lazy  #932 (line in Coconut source)
@do  #933 (line in Coconut source)
@_coconut_lazy_annotated  #934 (line in Coconut source)
async def _do() -> Parsec[_Expr]:  #934 (line in Coconut source)
    pos = await getPosition  #935 (line in Coconut source)
    await _token(_keyword("do"))  #936 (line in Coconut source)
    statement = await _script_statement  #937 (line in Coconut source)
    return pure(DoE(pos, statement))  #938 (line in Coconut source)



_atom: Parsec[_Expr] = lazy(lambda: ((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(  #941 (line in Coconut source)
    _do,  #942 (line in Coconut source)
    between(_sign("("), _sign(")"), _token(_expression))),  #943 (line in Coconut source)
    _with_position(ObjectE, _group("{", "}", _pair))),  #944 (line in Coconut source)
    _with_position(ListE, _group("[", "]", _expression))),  #945 (line in Coconut source)
    _with_position(StringLiteralE, _string_literal)),  #946 (line in Coconut source)
    _with_position(NumberLiteralE, _number)),  #947 (line in Coconut source)
    _with_position(_named, _identifier))))  #948 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #941 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #952 (line in Coconut source)

@_coconut_tco  #953 (line in Coconut source)
def _with_position(make: _coconut.typing.Callable[[SourcePos, _coconut_typevar_A_5], _Expr], p: Parsec[_coconut_typevar_A_5]) -> Parsec[_Expr]:  #952 (line in Coconut source)
    return _coconut_tail_call_of(getPosition.__bind__)(lambda pos: p.__fmap__(_coconut_partial(make, pos)))  #953 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_position)  #952 (line in Coconut source)


if TYPE_CHECKING:  #956 (line in Coconut source)
    @_coconut_tco  #956 (line in Coconut source)
    def _named(pos: SourcePos, name: str) -> _Expr:  #956 (line in Coconut source)

        if (name == "True" or name == "true"):  #958 (line in Coconut source)
            return BoolLiteralE(pos, True)  #958 (line in Coconut source)
        if (name == "False" or name == "false"):  #959 (line in Coconut source)
            return BoolLiteralE(pos, False)  #959 (line in Coconut source)
        if name == "null":  #960 (line in Coconut source)
            return NullLiteralE(pos)  #960 (line in Coconut source)
        return VarE(pos, name)  #961 (line in Coconut source)


else:  #956 (line in Coconut source)
    @_coconut_tco  #956 (line in Coconut source)
    @_coconut_match_params('0 pos, name', {"pos": 'SourcePos', "name": 'str', "return": '_Expr'})  #956 (line in Coconut source)
    def _named(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #956 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #956 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #956 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #956 (line in Coconut source)
        if not _coconut_match_check_1:  #958 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pos" not in _coconut_match_kwargs):  #958 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_match_args[0]  #958 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #958 (line in Coconut source)
                if not _coconut_match_kwargs:  #958 (line in Coconut source)
                    _coconut_match_check_1 = True  #958 (line in Coconut source)
            if _coconut_match_check_1:  #958 (line in Coconut source)
                _coconut_match_check_1 = False  #958 (line in Coconut source)
                if not _coconut_match_check_1:  #958 (line in Coconut source)
                    if _coconut_match_temp_5 == "True":  #958 (line in Coconut source)
                        _coconut_match_check_1 = True  #958 (line in Coconut source)

                if not _coconut_match_check_1:  #958 (line in Coconut source)
                    if _coconut_match_temp_5 == "true":  #958 (line in Coconut source)
                        _coconut_match_check_1 = True  #958 (line in Coconut source)

            if _coconut_match_check_1:  #958 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #958 (line in Coconut source)

                return _coconut_tail_call_of(BoolLiteralE)(pos, True)  #958 (line in Coconut source)

        if not _coconut_match_check_1:  #959 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pos" not in _coconut_match_kwargs):  #959 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_match_args[0]  #959 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #959 (line in Coconut source)
                if not _coconut_match_kwargs:  #959 (line in Coconut source)
                    _coconut_match_check_1 = True  #959 (line in Coconut source)
            if _coconut_match_check_1:  #959 (line in Coconut source)
                _coconut_match_check_1 = False  #959 (line in Coconut source)
                if not _coconut_match_check_1:  #959 (line in Coconut source)
                    if _coconut_match_temp_6 == "False":  #959 (line in Coconut source)
                        _coconut_match_check_1 = True  #959 (line in Coconut source)

                if not _coconut_match_check_1:  #959 (line in Coconut source)
                    if _coconut_match_temp_6 == "false":  #959 (line in Coconut source)
                        _coconut_match_check_1 = True  #959 (line in Coconut source)

            if _coconut_match_check_1:  #959 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #959 (line in Coconut source)

                return _coconut_tail_call_of(BoolLiteralE)(pos, False)  #959 (line in Coconut source)

        if not _coconut_match_check_1:  #960 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pos" not in _coconut_match_kwargs):  #960 (line in Coconut source)
                if _coconut_match_args[1] == "null":  #960 (line in Coconut source)
                    _coconut_match_set_name_pos = _coconut_match_args[0]  #960 (line in Coconut source)
                    if not _coconut_match_kwargs:  #960 (line in Coconut source)
                        _coconut_match_check_1 = True  #960 (line in Coconut source)
            if _coconut_match_check_1:  #960 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #960 (line in Coconut source)

                return _coconut_tail_call_of(NullLiteralE)(pos)  #960 (line in Coconut source)

        if not _coconut_match_check_1:  #961 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("pos" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)):  #961 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pos")  #961 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #961 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_match_temp_7  #961 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_8  #961 (line in Coconut source)
                if not _coconut_match_kwargs:  #961 (line in Coconut source)
                    _coconut_match_check_1 = True  #961 (line in Coconut source)
            if _coconut_match_check_1:  #961 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #961 (line in Coconut source)
                name = _coconut_match_set_name_name  #961 (line in Coconut source)

                return _coconut_tail_call_of(VarE)(pos, name)  #961 (line in Coconut source)



        if _coconut_match_check_1 is False:  #956 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _named', _coconut_match_args, _coconut_match_kwargs)  #956 (line in Coconut source)




_ESCAPED = {"n": "\n", "r": "\r", "b": "\b", "v": "\v", "0": "\0", "t": "\t"}  #964 (line in Coconut source)


@_coconut_tco  #967 (line in Coconut source)
def _unescaped(text: str) -> str:  #967 (line in Coconut source)
    return _coconut_tail_call_of(re.sub)(r"(?s)\\(.)", lambda found: _ESCAPED.get(found[1], found[1]), text)  #968 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unescaped)  #967 (line in Coconut source)


@lazy  #971 (line in Coconut source)
@do  #972 (line in Coconut source)
@_coconut_lazy_annotated  #973 (line in Coconut source)
async def _string_literal() -> Parsec[str]:  #973 (line in Coconut source)
    text = await _matching(r"""'(?:[^'\\]|\\.)*|"(?:[^"\\]|\\.)*""", "string")  #974 (line in Coconut source)
    await char(text[0])  #975 (line in Coconut source)
    return pure(_unescaped(text[1:]))  #976 (line in Coconut source)



_number = _matching(r"-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?", "number").__fmap__(  #979 (line in Coconut source)
    _coconut_complex_partial(read, {1: Scientific}, 2, ()))  #980 (line in Coconut source)


# Loading:


def _from_parsec(err: T.Any) -> ParserError:  #987 (line in Coconut source)
    return ParserError(showErrorMessages(err.messages).lstrip("\n"), Just(err.errorPos))  #988 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_parsec)  #987 (line in Coconut source)


@_coconut_tco  #991 (line in Coconut source)
def parseGinger_(  #991 (line in Coconut source)
    opts: ParserOptions,  #992 (line in Coconut source)
    source: str  #993 (line in Coconut source)
    ) -> T.Any:  #994 (line in Coconut source)
    """
    parseGinger' :: Monad m => ParserOptions m -> Source -> m (Either ParserError (Template SourcePos))
    """  #997 (line in Coconut source)
    return _coconut_tail_call_of(runExceptT)(_parse(opts, (), source))  #998 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseGinger_)  #991 (line in Coconut source)


@_coconut_tco  #1001 (line in Coconut source)
def _parse(opts: ParserOptions, inside: _coconut.typing.Sequence[str], source: str) -> T.Any:  #1001 (line in Coconut source)
    """
    An ExceptT of a template, with those that it includes, when it's inside of
    some others itself.
    """  #1005 (line in Coconut source)
    return _coconut_tail_call_of(either)(_coconut_base_compose(  #1006 (line in Coconut source)
        _from_parsec, (throwE, 0, False)),  #1007 (line in Coconut source)
        _coconut_partial(transformBiM, _Include, _coconut_partial(_load, opts, inside)) if (  #1008 (line in Coconut source)
            "include" in source or "extends" in source  #1009 (line in Coconut source)
        ) else pure,  #1010 (line in Coconut source)
        runParser((_coconut_op_U3c_U2a)(  #1011 (line in Coconut source)
            _template, eof),  #1012 (line in Coconut source)
            _State(opts),  #1013 (line in Coconut source)
            fromMaybe("<<unknown>>", opts.poSourceName),  #1014 (line in Coconut source)
            source))  #1015 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #1001 (line in Coconut source)


@_coconut_tco  #1020 (line in Coconut source)
def _load(opts: ParserOptions, inside: _coconut.typing.Sequence[str], include: _Include) -> T.Any:  #1020 (line in Coconut source)
    _coconut_where_path_0 = (_coconut_op_U3c_U2f_U3e)(takeDirectory(fromMaybe("", opts.poSourceName)), include.name)  #1024 (line in Coconut source)
    _coconut_where_here_0 = Just(include.at)  #1025 (line in Coconut source)


    if _coconut_where_path_0 in inside:  #1021 (line in Coconut source)
        return _coconut_tail_call_of(throwE)(ParserError(f"{_coconut_where_path_0} includes itself", _coconut_where_here_0))  #1021 (line in Coconut source)
    return _coconut_tail_call_of(_read)(opts, (*inside, _coconut_where_path_0), _coconut_where_here_0, _coconut_where_path_0)  #1022 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_load)  #1020 (line in Coconut source)


@_coconut_tco  #1028 (line in Coconut source)
def _read(  #1028 (line in Coconut source)
    opts: ParserOptions,  #1029 (line in Coconut source)
    inside: _coconut.typing.Sequence[str],  #1030 (line in Coconut source)
    here: Maybe[SourcePos],  #1031 (line in Coconut source)
    path: str  #1032 (line in Coconut source)
    ) -> T.Any:  #1033 (line in Coconut source)
    return _coconut_tail_call_of(ExceptT(opts.poIncludeResolver(path).__fmap__(Right)).__bind__)(_coconut_partial(maybe,  #1034 (line in Coconut source)
        throwE(ParserError("Template source not found: " + path, here)),  #1035 (line in Coconut source)
        _coconut_partial(_parse, opts._replace(poSourceName=Just(path)), inside)))  #1036 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #1028 (line in Coconut source)


@_coconut_tco  #1040 (line in Coconut source)
def parseGingerFile_(  #1040 (line in Coconut source)
    opts: ParserOptions,  #1041 (line in Coconut source)
    path: str  #1042 (line in Coconut source)
    ) -> T.Any:  #1043 (line in Coconut source)
    """
    parseGingerFile' :: Monad m => ParserOptions m -> SourceName -> m (Either ParserError (Template SourcePos))
    """  #1046 (line in Coconut source)
    return _coconut_tail_call_of(runExceptT)(_read(opts, (path,), nothing, path))  #1047 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseGingerFile_)  #1040 (line in Coconut source)


@_coconut_tco  #1050 (line in Coconut source)
def parseGinger(  #1050 (line in Coconut source)
    resolver: _coconut.typing.Callable[[str], T.Any],  #1051 (line in Coconut source)
    sourceName: Maybe[str],  #1052 (line in Coconut source)
    source: str  #1053 (line in Coconut source)
    ) -> T.Any:  #1054 (line in Coconut source)
    """
    parseGinger :: Monad m => IncludeResolver m -> Maybe SourceName -> Source -> m (Either ParserError (Template SourcePos))
    -- a template from its source
    """  #1058 (line in Coconut source)
    return _coconut_tail_call_of(parseGinger_)(ParserOptions(resolver, sourceName), source)  #1059 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseGinger)  #1050 (line in Coconut source)


@_coconut_tco  #1062 (line in Coconut source)
def parseGingerFile(  #1062 (line in Coconut source)
    resolver: _coconut.typing.Callable[[str], T.Any],  #1063 (line in Coconut source)
    path: str  #1064 (line in Coconut source)
    ) -> T.Any:  #1065 (line in Coconut source)
    """
    parseGingerFile :: Monad m => IncludeResolver m -> SourceName -> m (Either ParserError (Template SourcePos))
    -- a template that the resolver finds, whose includes are relative to it
    """  #1069 (line in Coconut source)
    return _coconut_tail_call_of(parseGingerFile_)(ParserOptions(resolver), path)  #1070 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseGingerFile)  #1062 (line in Coconut source)


__all__ = [  #1073 (line in Coconut source)
    "defDelimiters",  #1074 (line in Coconut source)
    "Delimiters",  #1075 (line in Coconut source)
    "formatParserError",  #1076 (line in Coconut source)
    "IncludeResolver",  #1077 (line in Coconut source)
    "mkParserOptions",  #1078 (line in Coconut source)
    "parseGinger",  #1079 (line in Coconut source)
    "parseGinger_",  #1080 (line in Coconut source)
    "parseGingerFile",  #1081 (line in Coconut source)
    "parseGingerFile_",  #1082 (line in Coconut source)
    "ParserError",  #1083 (line in Coconut source)
    "ParserOptions",  #1084 (line in Coconut source)
    "Source",  #1085 (line in Coconut source)
    "SourceName"]  #1086 (line in Coconut source)
