#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd28af08f

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Text/Shakespeare/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Shakespeare (the shakespeare package): templates of any kind of text, with
a few things to put in them:

    #{x}        a value
    @{url}      a URL, which is turned into text when the template is rendered,
    @?{pair}    and one with a query
    ^{other}    another template of the same kind

Text.Shakespeare.Text and Text.Julius (JavaScript) are made from this module's
functions, by way of settings. Text.Hamlet (HTML) and Text.Lucius and
Text.Cassius (CSS) have languages of their own, but the same expressions, which
prelude.Text.Shakespeare.Base describes, along with how templates are given the
names that they use.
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

from prelude.base.classes import mappend  #19 (line in Coconut source)
from prelude.base.classes import pure  #19 (line in Coconut source)
from prelude.base.deriving import Bounded  #20 (line in Coconut source)
from prelude.base.deriving import deriving  #20 (line in Coconut source)
from prelude.base.deriving import Enum  #20 (line in Coconut source)
from prelude.base.deriving import Ord  #20 (line in Coconut source)
from prelude.base.deriving import Read  #20 (line in Coconut source)
from prelude.base.do_notation import do  #21 (line in Coconut source)
from prelude.base.io import IO  #22 (line in Coconut source)
from prelude.base.io import unIO  #22 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import Left  #23 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import Nothing  #23 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)
from prelude.base.types import Right  #23 (line in Coconut source)
from prelude.base.types import either  #23 (line in Coconut source)
from prelude.base.types import error  #23 (line in Coconut source)
from prelude.base.types import maybe  #23 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #34 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #35 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #35 (line in Coconut source)
from prelude.System.Process import readProcessWithExitCode  #36 (line in Coconut source)
from prelude.Text.Parsec import Parsec  #37 (line in Coconut source)
from prelude.Text.Parsec import char  #37 (line in Coconut source)
from prelude.Text.Parsec import choice  #37 (line in Coconut source)
from prelude.Text.Parsec import many  #37 (line in Coconut source)
from prelude.Text.Parsec import many1  #37 (line in Coconut source)
from prelude.Text.Parsec import noneOf  #37 (line in Coconut source)
from prelude.Text.Parsec import oneOf  #37 (line in Coconut source)
from prelude.Text.Parsec import parse  #37 (line in Coconut source)
from prelude.Text.Parsec import try_  #37 (line in Coconut source)
from prelude.Text.Shakespeare.Base import Deref  #48 (line in Coconut source)
from prelude.Text.Shakespeare.Base import Scope  #48 (line in Coconut source)
from prelude.Text.Shakespeare.Base import derefValue  #48 (line in Coconut source)
from prelude.Text.Shakespeare.Base import make_scope  #48 (line in Coconut source)
from prelude.Text.Shakespeare.Base import parseInt  #48 (line in Coconut source)
from prelude.Text.Shakespeare.Base import parseIntString  #48 (line in Coconut source)
from prelude.Text.Shakespeare.Base import parseUrl  #48 (line in Coconut source)
from prelude.Text.Shakespeare.Base import parseUrlString  #48 (line in Coconut source)
from prelude.Text.Shakespeare.Base import parseVar  #48 (line in Coconut source)
from prelude.Text.Shakespeare.Base import parseVarString  #48 (line in Coconut source)
from prelude.Text.Shakespeare.Base import read_template  #48 (line in Coconut source)


#: type QueryParameters = [(Text, Text)]
if TYPE_CHECKING:  #64 (line in Coconut source)
    QueryParameters = _coconut.TypeAliasType("QueryParameters", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]')  # type: _coconut.typing.TypeAlias  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    QueryParameters = _coconut_type_alias('QueryParameters', '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]', _coconut.globals())  #64 (line in Coconut source)

#: type RenderUrl url = url -> QueryParameters -> Text
_coconut_typevar_U_0 = _coconut.typing.TypeVar("_coconut_typevar_U_0", infer_variance=True)  #66 (line in Coconut source)
if TYPE_CHECKING:  #66 (line in Coconut source)
    RenderUrl = _coconut.TypeAliasType("RenderUrl", '_coconut.typing.Callable[[_coconut_typevar_U_0, QueryParameters], str]', type_params=(_coconut_typevar_U_0,))  # type: _coconut.typing.TypeAlias  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    RenderUrl = _coconut_type_alias('RenderUrl', '_coconut.typing.Callable[[_coconut_typevar_U_0, QueryParameters], str]', _coconut.globals(), None, None, (_coconut_typevar_U_0,))  #66 (line in Coconut source)

#: type Shakespeare url = RenderUrl url -> Builder
_coconut_typevar_U_1 = _coconut.typing.TypeVar("_coconut_typevar_U_1", infer_variance=True)  #68 (line in Coconut source)
if TYPE_CHECKING:  #68 (line in Coconut source)
    Shakespeare = _coconut.TypeAliasType("Shakespeare", '_coconut.typing.Callable[[RenderUrl[_coconut_typevar_U_1]], T.Any]', type_params=(_coconut_typevar_U_1,))  # type: _coconut.typing.TypeAlias  #68 (line in Coconut source)
else:  #68 (line in Coconut source)
    Shakespeare = _coconut_type_alias('Shakespeare', '_coconut.typing.Callable[[RenderUrl[_coconut_typevar_U_1]], T.Any]', _coconut.globals(), None, None, (_coconut_typevar_U_1,))  #68 (line in Coconut source)



# Settings:


class _coconut_union_PreConversion(_coconut.union_base):  #74 (line in Coconut source)
    """
    data PreConversion = ReadProcess String [String] | Id
    -- a command that converts a template, or nothing but the wrapping of
    --  what's put into it
    """  #79 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    if TYPE_CHECKING:  #74 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ReadProcess], _coconut.typing.Type[Id]], ...]]'  #74 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PreConversion]]'  #74 (line in Coconut source)
    else:  #74 (line in Coconut source)
        _coconut_union_variants = ('ReadProcess', 'Id')  #74 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_PreConversion = _coconut.class_named(_coconut_py_str('PreConversion'))(_coconut_union_PreConversion)  #74 (line in Coconut source)
class ReadProcess(_coconut_union_PreConversion, _coconut.NamedTuple("ReadProcess", [("command", 'str'), ("args", '_coconut.typing.Sequence[str]')]), _coconut.union_variant):  #80 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('command', 'args')  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        command: str  #80 (line in Coconut source)
        args: _coconut.typing.Sequence[str]  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (command, args,) = _coconut.data_field_getters(2)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('command', 'args'))  #80 (line in Coconut source)
class Id(_coconut_union_PreConversion, _coconut.collections.namedtuple("Id", ()), _coconut.union_variant):  #81 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ()  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)



if TYPE_CHECKING:  #74 (line in Coconut source)
    PreConversion: _coconut.typing.TypeAlias = ReadProcess | Id  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    _coconut_union_PreConversion.__union_variants__ = (ReadProcess, Id)  #74 (line in Coconut source)
    _coconut_union_PreConversion.__union__ = _coconut_union_PreConversion  #74 (line in Coconut source)
    PreConversion = _coconut_union_PreConversion  #74 (line in Coconut source)

class WrapInsertion(_coconut.NamedTuple("WrapInsertion", [("wrapInsertionIndent", 'Maybe[str]'), ("wrapInsertionStartBegin", 'str'), ("wrapInsertionSeparator", 'str'), ("wrapInsertionStartClose", 'str'), ("wrapInsertionEnd", 'str'), ("wrapInsertionAddParens", 'bool')])):  #84 (line in Coconut source)
    """
    data WrapInsertion = WrapInsertion
        { wrapInsertionIndent :: Maybe String
        , wrapInsertionStartBegin :: String
        , wrapInsertionSeparator :: String
        , wrapInsertionStartClose :: String
        , wrapInsertionEnd :: String
        , wrapInsertionAddParens :: Bool
        }
    -- how to wrap a template in a function of what's put into it, which a
    --  compiler can read, unlike #{x}
    """  #103 (line in Coconut source)


    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ('wrapInsertionIndent', 'wrapInsertionStartBegin', 'wrapInsertionSeparator', 'wrapInsertionStartClose', 'wrapInsertionEnd', 'wrapInsertionAddParens')  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        wrapInsertionIndent: Maybe[str]  #84 (line in Coconut source)
        wrapInsertionStartBegin: str  #84 (line in Coconut source)
        wrapInsertionSeparator: str  #84 (line in Coconut source)
        wrapInsertionStartClose: str  #84 (line in Coconut source)
        wrapInsertionEnd: str  #84 (line in Coconut source)
        wrapInsertionAddParens: bool  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (wrapInsertionIndent, wrapInsertionStartBegin, wrapInsertionSeparator, wrapInsertionStartClose, wrapInsertionEnd, wrapInsertionAddParens,) = _coconut.data_field_getters(6)  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('wrapInsertionIndent', 'wrapInsertionStartBegin', 'wrapInsertionSeparator', 'wrapInsertionStartClose', 'wrapInsertionEnd', 'wrapInsertionAddParens'))  #84 (line in Coconut source)

class PreConvert(_coconut.NamedTuple("PreConvert", [("preConvert", 'PreConversion'), ("preEscapeIgnoreBalanced", 'str'), ("preEscapeIgnoreLine", 'str'), ("wrapInsertion", 'Maybe[WrapInsertion]')])):  #106 (line in Coconut source)
    """
    data PreConvert = PreConvert
        { preConvert :: PreConversion
        , preEscapeIgnoreBalanced :: [Char]
        , preEscapeIgnoreLine :: [Char]
        , wrapInsertion :: Maybe WrapInsertion
        }
    -- a conversion of templates before they're read, and the characters that
    --  start what it should leave alone: quotes, and comments
    """  #121 (line in Coconut source)


    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ('preConvert', 'preEscapeIgnoreBalanced', 'preEscapeIgnoreLine', 'wrapInsertion')  #106 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        preConvert: PreConversion  #106 (line in Coconut source)
        preEscapeIgnoreBalanced: str  #106 (line in Coconut source)
        preEscapeIgnoreLine: str  #106 (line in Coconut source)
        wrapInsertion: Maybe[WrapInsertion]  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (preConvert, preEscapeIgnoreBalanced, preEscapeIgnoreLine, wrapInsertion,) = _coconut.data_field_getters(4)  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('preConvert', 'preEscapeIgnoreBalanced', 'preEscapeIgnoreLine', 'wrapInsertion'))  #106 (line in Coconut source)

class ShakespeareSettings(_coconut.NamedTuple("ShakespeareSettings", [("toBuilder", '_coconut.typing.Callable[[T.Any], T.Any]'), ("wrap", '_coconut.typing.Callable[[str], T.Any]'), ("unwrap", '_coconut.typing.Callable[[T.Any], str]'), ("varChar", 'str'), ("urlChar", 'str'), ("intChar", 'str'), ("justVarInterpolation", 'bool'), ("preConversion", 'Maybe[PreConvert]'), ("modifyFinalValue", 'Maybe[_coconut.typing.Callable[[T.Any], T.Any]]')])):  #124 (line in Coconut source)
    """
    data ShakespeareSettings = ShakespeareSettings
        { varChar :: Char
        , urlChar :: Char
        , intChar :: Char
        , toBuilder :: Exp
        , wrap :: Exp
        , unwrap :: Exp
        , justVarInterpolation :: Bool
        , preConversion :: Maybe PreConvert
        , modifyFinalValue :: Maybe Exp
        }
    -- a kind of template: toBuilder makes its type of text from a value, and
    --  wrap from a str. (These are functions, rather than functions' names.)
    """  #149 (line in Coconut source)


    #: defaultShakespeareSettings :: ShakespeareSettings
    __slots__ = ()  #124 (line in Coconut source)
    _coconut_is_data = True  #124 (line in Coconut source)
    __match_args__ = ('toBuilder', 'wrap', 'unwrap', 'varChar', 'urlChar', 'intChar', 'justVarInterpolation', 'preConversion', 'modifyFinalValue')  #124 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #124 (line in Coconut source)
    def __eq__(self, other):  #124 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #124 (line in Coconut source)
    def __hash__(self):  #124 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #124 (line in Coconut source)
    if not TYPE_CHECKING:  #124 (line in Coconut source)
        toBuilder: _coconut.typing.Callable[[T.Any], T.Any]  #124 (line in Coconut source)
        wrap: _coconut.typing.Callable[[str], T.Any]  #124 (line in Coconut source)
        unwrap: _coconut.typing.Callable[[T.Any], str]  #124 (line in Coconut source)
        varChar: str  #124 (line in Coconut source)
        urlChar: str  #124 (line in Coconut source)
        intChar: str  #124 (line in Coconut source)
        justVarInterpolation: bool  #124 (line in Coconut source)
        preConversion: Maybe[PreConvert]  #124 (line in Coconut source)
        modifyFinalValue: Maybe[_coconut.typing.Callable[[T.Any], T.Any]]  #124 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #124 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #124 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #124 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #124 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #124 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (toBuilder, wrap, unwrap, varChar, urlChar, intChar, justVarInterpolation, preConversion, modifyFinalValue,) = _coconut.data_field_getters(9)  #124 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #124 (line in Coconut source)
    def __new__(cls,  #124 (line in Coconut source)
        toBuilder: _coconut.typing.Callable[[T.Any], T.Any]=ident,  #125 (line in Coconut source)
        wrap: _coconut.typing.Callable[[str], T.Any]=ident,  #126 (line in Coconut source)
        unwrap: _coconut.typing.Callable[[T.Any], str]=ident,  #127 (line in Coconut source)
        varChar: str="#",  #128 (line in Coconut source)
        urlChar: str="@",  #129 (line in Coconut source)
        intChar: str="^",  #130 (line in Coconut source)
        justVarInterpolation: bool=False,  #131 (line in Coconut source)
        preConversion: Maybe[PreConvert]=nothing,  #132 (line in Coconut source)
        modifyFinalValue: Maybe[_coconut.typing.Callable[[T.Any], T.Any]]=nothing):  #133 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (toBuilder, wrap, unwrap, varChar, urlChar, intChar, justVarInterpolation, preConversion, modifyFinalValue))  #124 (line in Coconut source)
    if not TYPE_CHECKING:  #124 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8]}  #124 (line in Coconut source)
        _field_defaults = {"toBuilder": __new__.__defaults__[0], "wrap": __new__.__defaults__[1], "unwrap": __new__.__defaults__[2], "varChar": __new__.__defaults__[3], "urlChar": __new__.__defaults__[4], "intChar": __new__.__defaults__[5], "justVarInterpolation": __new__.__defaults__[6], "preConversion": __new__.__defaults__[7], "modifyFinalValue": __new__.__defaults__[8]}  #124 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('toBuilder', 'wrap', 'unwrap', 'varChar', 'urlChar', 'intChar', 'justVarInterpolation', 'preConversion', 'modifyFinalValue'))  #124 (line in Coconut source)

defaultShakespeareSettings = ShakespeareSettings()  #153 (line in Coconut source)


# What's in a template:


class _coconut_union_Content(_coconut.union_base):  #159 (line in Coconut source)
    """
    data Content = ContentRaw String | ContentVar Deref | ContentUrl Deref
        | ContentUrlParam Deref | ContentMix Deref
    """  #163 (line in Coconut source)
    __slots__ = ()  #159 (line in Coconut source)
    if TYPE_CHECKING:  #159 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ContentRaw], _coconut.typing.Type[ContentVar], _coconut.typing.Type[ContentUrl], _coconut.typing.Type[ContentUrlParam], _coconut.typing.Type[ContentMix]], ...]]'  #159 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Content]]'  #159 (line in Coconut source)
    else:  #159 (line in Coconut source)
        _coconut_union_variants = ('ContentRaw', 'ContentVar', 'ContentUrl', 'ContentUrlParam', 'ContentMix')  #159 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Content = _coconut.class_named(_coconut_py_str('Content'))(_coconut_union_Content)  #159 (line in Coconut source)
class ContentRaw(_coconut_union_Content, _coconut.NamedTuple("ContentRaw", [("text", 'str')]), _coconut.union_variant):  #164 (line in Coconut source)
    __slots__ = ()  #164 (line in Coconut source)
    _coconut_is_data = True  #164 (line in Coconut source)
    __match_args__ = ('text',)  #164 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #164 (line in Coconut source)
    def __eq__(self, other):  #164 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #164 (line in Coconut source)
    def __hash__(self):  #164 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #164 (line in Coconut source)
    if not TYPE_CHECKING:  #164 (line in Coconut source)
        text: str  #164 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #164 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #164 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #164 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #164 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #164 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #164 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #164 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #164 (line in Coconut source)
class ContentVar(_coconut_union_Content, _coconut.NamedTuple("ContentVar", [("deref", 'Deref')]), _coconut.union_variant):  #165 (line in Coconut source)
    __slots__ = ()  #165 (line in Coconut source)
    _coconut_is_data = True  #165 (line in Coconut source)
    __match_args__ = ('deref',)  #165 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #165 (line in Coconut source)
    def __eq__(self, other):  #165 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #165 (line in Coconut source)
    def __hash__(self):  #165 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #165 (line in Coconut source)
    if not TYPE_CHECKING:  #165 (line in Coconut source)
        deref: Deref  #165 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #165 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #165 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #165 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #165 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #165 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (deref,) = _coconut.data_field_getters(1)  #165 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #165 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('deref',))  #165 (line in Coconut source)
class ContentUrl(_coconut_union_Content, _coconut.NamedTuple("ContentUrl", [("deref", 'Deref')]), _coconut.union_variant):  #166 (line in Coconut source)
    __slots__ = ()  #166 (line in Coconut source)
    _coconut_is_data = True  #166 (line in Coconut source)
    __match_args__ = ('deref',)  #166 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #166 (line in Coconut source)
    def __eq__(self, other):  #166 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #166 (line in Coconut source)
    def __hash__(self):  #166 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #166 (line in Coconut source)
    if not TYPE_CHECKING:  #166 (line in Coconut source)
        deref: Deref  #166 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #166 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #166 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #166 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #166 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #166 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (deref,) = _coconut.data_field_getters(1)  #166 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #166 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('deref',))  #166 (line in Coconut source)
class ContentUrlParam(_coconut_union_Content, _coconut.NamedTuple("ContentUrlParam", [("deref", 'Deref')]), _coconut.union_variant):  #167 (line in Coconut source)
    __slots__ = ()  #167 (line in Coconut source)
    _coconut_is_data = True  #167 (line in Coconut source)
    __match_args__ = ('deref',)  #167 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #167 (line in Coconut source)
    def __eq__(self, other):  #167 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #167 (line in Coconut source)
    def __hash__(self):  #167 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #167 (line in Coconut source)
    if not TYPE_CHECKING:  #167 (line in Coconut source)
        deref: Deref  #167 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #167 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #167 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #167 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #167 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #167 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (deref,) = _coconut.data_field_getters(1)  #167 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #167 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('deref',))  #167 (line in Coconut source)
class ContentMix(_coconut_union_Content, _coconut.NamedTuple("ContentMix", [("deref", 'Deref')]), _coconut.union_variant):  #168 (line in Coconut source)
    __slots__ = ()  #168 (line in Coconut source)
    _coconut_is_data = True  #168 (line in Coconut source)
    __match_args__ = ('deref',)  #168 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #168 (line in Coconut source)
    def __eq__(self, other):  #168 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #168 (line in Coconut source)
    def __hash__(self):  #168 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #168 (line in Coconut source)
    if not TYPE_CHECKING:  #168 (line in Coconut source)
        deref: Deref  #168 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #168 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #168 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #168 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #168 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #168 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (deref,) = _coconut.data_field_getters(1)  #168 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #168 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('deref',))  #168 (line in Coconut source)


if TYPE_CHECKING:  #159 (line in Coconut source)
    Content: _coconut.typing.TypeAlias = ContentRaw | ContentVar | ContentUrl | ContentUrlParam | ContentMix  #159 (line in Coconut source)
else:  #159 (line in Coconut source)
    _coconut_union_Content.__union_variants__ = (ContentRaw, ContentVar, ContentUrl, ContentUrlParam, ContentMix)  #159 (line in Coconut source)
    _coconut_union_Content.__union__ = _coconut_union_Content  #159 (line in Coconut source)
    Content = _coconut_union_Content  #159 (line in Coconut source)

@memoize(maxsize=256)  #171 (line in Coconut source)
@_coconut_tco  #172 (line in Coconut source)
@_coconut_lazy_annotated  #172 (line in Coconut source)
def _contents(var_char: str, url_char: str, int_char: str, s: str) -> _coconut.typing.Sequence[Content]:  #172 (line in Coconut source)
    """contentFromString :: ShakespeareSettings -> String -> [Content]"""  #173 (line in Coconut source)
    content = ((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(  #174 (line in Coconut source)
        parseVar(var_char).__fmap__(_coconut_partial(either, ContentRaw, ContentVar)),  #175 (line in Coconut source)
        parseUrl(url_char, "?").__fmap__(_coconut_partial(either, ContentRaw, _url_content))),  #176 (line in Coconut source)
        parseInt(int_char).__fmap__(_coconut_partial(either, ContentRaw, ContentMix))),  #177 (line in Coconut source)
        many1(noneOf(var_char + url_char + int_char)).__fmap__(  #178 (line in Coconut source)
            _coconut_base_compose("".join, (ContentRaw, 0, False)))))  #179 (line in Coconut source)
    _coconut_case_match_to_0 = parse(many(content), s, s)  #182 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #183 (line in Coconut source)
    if TYPE_CHECKING:  #183 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #183 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut.unmatched  #183 (line in Coconut source)
        contents = _coconut.unmatched  #183 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #183 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #183 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #183 (line in Coconut source)
            _coconut_match_set_name_contents = _coconut_match_temp_0[0]  #183 (line in Coconut source)
            _coconut_case_match_check_0 = True  #183 (line in Coconut source)
    if _coconut_case_match_check_0:  #183 (line in Coconut source)
        contents = _coconut_match_set_name_contents  #183 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #183 (line in Coconut source)
        return contents  #184 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #185 (line in Coconut source)
        if TYPE_CHECKING:  #185 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #185 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #185 (line in Coconut source)
            err = _coconut.unmatched  #185 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #185 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #185 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #185 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_1[0]  #185 (line in Coconut source)
                _coconut_case_match_check_0 = True  #185 (line in Coconut source)
        if _coconut_case_match_check_0:  #185 (line in Coconut source)
            err = _coconut_match_set_name_err  #185 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #185 (line in Coconut source)
            return _coconut_tail_call_of(error)(str(err))  #186 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #182 (line in Coconut source)
        if TYPE_CHECKING:  #182 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #182 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #182 (line in Coconut source)
                _coconut.match_already_handled()  #182 (line in Coconut source)
            else:  #182 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #182 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #182 (line in Coconut source)


def _url_content(found: (_coconut.typing.Tuple[Deref, bool])) -> Content:  #189 (line in Coconut source)
    return (ContentUrlParam(found[0]) if found[1] else ContentUrl(found[0]))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_url_content)  #189 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def _contents_of(settings: ShakespeareSettings, s: str) -> _coconut.typing.Sequence[Content]:  #194 (line in Coconut source)
    return _coconut_tail_call_of(_contents)(settings.varChar, settings.urlChar, settings.intChar, s)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_contents_of)  #194 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def _run_contents(  #198 (line in Coconut source)
    settings: ShakespeareSettings,  #199 (line in Coconut source)
    contents: _coconut.typing.Sequence[Content],  #200 (line in Coconut source)
    scope: Scope  #201 (line in Coconut source)
    ) -> T.Any:  #202 (line in Coconut source)
    @_coconut_tco  #203 (line in Coconut source)
    def render_all(render: RenderUrl[T.Any]) -> T.Any:  #203 (line in Coconut source)
        pieces = [_run_content(settings, render, scope, c) for c in contents]  #204 (line in Coconut source)
        if pieces:  #205 (line in Coconut source)
            return reduce(mappend, pieces)  #205 (line in Coconut source)
        return _coconut_tail_call_of(settings.wrap)("")  #205 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(render_all, None, lambda: {"RenderUrl": lambda: RenderUrl, "T": lambda: T})  #203 (line in Coconut source)


    finish = maybe(ident, ident, settings.modifyFinalValue)  #207 (line in Coconut source)
    return _coconut_tail_call_of(finish)(  #208 (line in Coconut source)
        render_all(_no_urls) if settings.justVarInterpolation else render_all)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_contents)  #198 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def _no_urls(url: T.Any, query: QueryParameters) -> str:  #213 (line in Coconut source)
    return _coconut_tail_call_of(error)("This kind of template can't have URLs in it")  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_urls)  #213 (line in Coconut source)


if TYPE_CHECKING:  #217 (line in Coconut source)
    @_coconut_tco  #217 (line in Coconut source)
    def _run_content(settings: ShakespeareSettings, render: RenderUrl[T.Any], scope: Scope, content: Content) -> T.Any:  #217 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #217 (line in Coconut source)
            if _coconut.isinstance(content, ContentRaw) or _coconut.isinstance(content, ContentVar) or _coconut.isinstance(content, ContentUrl) or _coconut.isinstance(content, ContentUrlParam) or _coconut.isinstance(content, ContentMix):  #217 (line in Coconut source)
                pass  #217 (line in Coconut source)
            else:  #217 (line in Coconut source)
                _coconut.match_must_be_total(content)  #217 (line in Coconut source)
        if _coconut.isinstance(content, ContentRaw):  #224 (line in Coconut source)
            s = content.text  #224 (line in Coconut source)
            return settings.wrap(s)  #224 (line in Coconut source)
        if _coconut.isinstance(content, ContentVar):  #225 (line in Coconut source)
            _coconut_case_deref_0 = content.deref  #225 (line in Coconut source)
            return settings.toBuilder(derefValue(scope, _coconut_case_deref_0))  #226 (line in Coconut source)
        if _coconut.isinstance(content, ContentUrl):  #227 (line in Coconut source)
            _coconut_case_deref_1 = content.deref  #227 (line in Coconut source)
            return settings.wrap(render(derefValue(scope, _coconut_case_deref_1), []))  #228 (line in Coconut source)
        if _coconut.isinstance(content, ContentUrlParam):  #229 (line in Coconut source)
            _coconut_case_deref_2 = content.deref  #229 (line in Coconut source)
            return settings.wrap(render(*derefValue(scope, _coconut_case_deref_2)))  #230 (line in Coconut source)
        if _coconut.isinstance(content, ContentMix):  #231 (line in Coconut source)
            _coconut_case_deref_3 = content.deref  #232 (line in Coconut source)
            return (derefValue(scope, _coconut_case_deref_3)  #232 (line in Coconut source)
                if settings.justVarInterpolation  #233 (line in Coconut source)
                else derefValue(scope, _coconut_case_deref_3)(render))  #234 (line in Coconut source)


        # Converting a template with a command:


        raise _coconut.NotImplementedError  #217 (line in Coconut source)
else:  #217 (line in Coconut source)
    @_coconut_tco  #217 (line in Coconut source)
    @_coconut_match_params('4 settings, render, scope, content', {"settings": 'ShakespeareSettings', "render": 'RenderUrl[T.Any]', "scope": 'Scope', "content": 'Content', "return": 'T.Any'})  #217 (line in Coconut source)
    def _run_content(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #217 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #217 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #217 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #217 (line in Coconut source)
        if not _coconut_match_check_0:  #224 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("settings" not in _coconut_match_kwargs):  #224 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_match_args[0]  #224 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[3]  #224 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, ContentRaw):  #224 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is ContentRaw and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, ContentRaw, 'ContentRaw', 1)  #224 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #224 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_3[0]  #224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #224 (line in Coconut source)
                            _coconut_match_check_0 = True  #224 (line in Coconut source)
            if _coconut_match_check_0:  #224 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #224 (line in Coconut source)
                s = _coconut_match_set_name_s  #224 (line in Coconut source)

                return _coconut_tail_call_of(settings.wrap)(s)  #224 (line in Coconut source)

        if not _coconut_match_check_0:  #225 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("settings" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #225 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_match_args[0]  #225 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[2]  #225 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[3]  #225 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, ContentVar):  #225 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is ContentVar and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, ContentVar, 'ContentVar', 1)  #225 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #225 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_5[0]  #225 (line in Coconut source)
                        if not _coconut_match_kwargs:  #225 (line in Coconut source)
                            _coconut_match_check_0 = True  #225 (line in Coconut source)
            if _coconut_match_check_0:  #225 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #225 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #225 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #225 (line in Coconut source)

                return _coconut_tail_call_of(settings.toBuilder)(derefValue(scope, deref))  #226 (line in Coconut source)

        if not _coconut_match_check_0:  #227 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("settings" not in _coconut_match_kwargs) and ("render" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #227 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_match_args[0]  #227 (line in Coconut source)
                _coconut_match_set_name_render = _coconut_match_args[1]  #227 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[2]  #227 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[3]  #227 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, ContentUrl):  #227 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is ContentUrl and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, ContentUrl, 'ContentUrl', 1)  #227 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #227 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_7[0]  #227 (line in Coconut source)
                        if not _coconut_match_kwargs:  #227 (line in Coconut source)
                            _coconut_match_check_0 = True  #227 (line in Coconut source)
            if _coconut_match_check_0:  #227 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #227 (line in Coconut source)
                render = _coconut_match_set_name_render  #227 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #227 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #227 (line in Coconut source)

                return _coconut_tail_call_of(settings.wrap)(render(derefValue(scope, deref), []))  #228 (line in Coconut source)

        if not _coconut_match_check_0:  #229 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("settings" not in _coconut_match_kwargs) and ("render" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #229 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_match_args[0]  #229 (line in Coconut source)
                _coconut_match_set_name_render = _coconut_match_args[1]  #229 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[2]  #229 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[3]  #229 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, ContentUrlParam):  #229 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is ContentUrlParam and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, ContentUrlParam, 'ContentUrlParam', 1)  #229 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #229 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_9[0]  #229 (line in Coconut source)
                        if not _coconut_match_kwargs:  #229 (line in Coconut source)
                            _coconut_match_check_0 = True  #229 (line in Coconut source)
            if _coconut_match_check_0:  #229 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #229 (line in Coconut source)
                render = _coconut_match_set_name_render  #229 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #229 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #229 (line in Coconut source)

                return _coconut_tail_call_of(settings.wrap)(render(*derefValue(scope, deref)))  #230 (line in Coconut source)

        if not _coconut_match_check_0:  #231 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("settings" not in _coconut_match_kwargs) and ("render" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #231 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_match_args[0]  #231 (line in Coconut source)
                _coconut_match_set_name_render = _coconut_match_args[1]  #231 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[2]  #231 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[3]  #231 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, ContentMix):  #231 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is ContentMix and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, ContentMix, 'ContentMix', 1)  #231 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #231 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_11[0]  #231 (line in Coconut source)
                        if not _coconut_match_kwargs:  #231 (line in Coconut source)
                            _coconut_match_check_0 = True  #231 (line in Coconut source)
            if _coconut_match_check_0:  #231 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #231 (line in Coconut source)
                render = _coconut_match_set_name_render  #231 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #231 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #231 (line in Coconut source)

                if settings.justVarInterpolation:  #233 (line in Coconut source)
                    return _coconut_tail_call_of(derefValue)(scope, deref)  #233 (line in Coconut source)
                return _coconut_tail_call_of(derefValue(scope, deref))(render)  #233 (line in Coconut source)






        if _coconut_match_check_0 is False:  #217 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _run_content', _coconut_match_args, _coconut_match_kwargs)  #217 (line in Coconut source)




@memoize(maxsize=256)  #241 (line in Coconut source)
@_coconut_tco  #242 (line in Coconut source)
@_coconut_lazy_annotated  #242 (line in Coconut source)
def _process_output(command: str, args: T.Tuple[str, ...], s: str, path: _coconut.typing.Optional[str]) -> str:  #242 (line in Coconut source)
    """readProcessError :: FilePath -> [String] -> String -> Maybe FilePath -> IO String"""  #243 (line in Coconut source)
    shown = " ".join([command, *map(repr, args), *([path,] if path else [])])  #244 (line in Coconut source)
    _coconut_case_match_to_1 = unIO(readProcessWithExitCode(command, args, s))  #245 (line in Coconut source)
    if not TYPE_CHECKING:  #246 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_sentinel  #246 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #246 (line in Coconut source)
    if not TYPE_CHECKING:  #246 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_1) if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)) else -1  #246 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #246 (line in Coconut source)
        if TYPE_CHECKING:  #246 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #246 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #246 (line in Coconut source)
            _coconut_match_set_name_output = _coconut.unmatched  #246 (line in Coconut source)
            output = _coconut.unmatched  #246 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 3) and (_coconut_case_match_to_1[2] == ""):  #246 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_case_match_to_1[0]  #246 (line in Coconut source)
            _coconut_match_set_name_output = _coconut_case_match_to_1[1]  #246 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_13, ExitSuccess if TYPE_CHECKING or _coconut_type(ExitSuccess) is _coconut_type else _coconut_checkable(ExitSuccess)):  #246 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_13, ExitSuccess, 'ExitSuccess', 0)  # type: _coconut_matched_fields  #246 (line in Coconut source)
                if _coconut_match_temp_12 is not None:  #246 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #246 (line in Coconut source)
        if _coconut_case_match_check_1:  #246 (line in Coconut source)
            output = _coconut_match_set_name_output  #246 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #246 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (ExitSuccess(), output, "")\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #246 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #246 (line in Coconut source)
        return output  #247 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #248 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #248 (line in Coconut source)
            if TYPE_CHECKING:  #248 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #248 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #248 (line in Coconut source)
                _coconut_match_set_name_err = _coconut.unmatched  #248 (line in Coconut source)
                err = _coconut.unmatched  #248 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 3):  #248 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_case_match_to_1[0]  #248 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_case_match_to_1[2]  #248 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_12 is _coconut_match_temp_14 or _coconut.isinstance(_coconut_match_temp_14, ExitSuccess if TYPE_CHECKING or _coconut_type(ExitSuccess) is _coconut_type else _coconut_checkable(ExitSuccess))):  #248 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, ExitSuccess, 'ExitSuccess', 0) if TYPE_CHECKING or _coconut_match_temp_12 is not _coconut_match_temp_14 else _coconut_match_temp_14  # type: _coconut_matched_fields  #248 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #248 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #248 (line in Coconut source)
            if _coconut_case_match_check_1:  #248 (line in Coconut source)
                err = _coconut_match_set_name_err  #248 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #248 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (ExitSuccess(), _, err)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #248 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #248 (line in Coconut source)
            return _coconut_tail_call_of(error)(f"stderr received during readProcess:{shown}\n\n{err}")  #249 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #250 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #250 (line in Coconut source)
            if TYPE_CHECKING:  #250 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #250 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #250 (line in Coconut source)
                _coconut_match_set_name_code = _coconut.unmatched  #250 (line in Coconut source)
                _coconut_match_set_name_err = _coconut.unmatched  #250 (line in Coconut source)
                code = _coconut.unmatched  #250 (line in Coconut source)
                err = _coconut.unmatched  #250 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 3):  #250 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_case_match_to_1[0]  #250 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_case_match_to_1[2]  #250 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, ExitFailure if TYPE_CHECKING or _coconut_type(ExitFailure) is _coconut_type else _coconut_checkable(ExitFailure)):  #250 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, ExitFailure, 'ExitFailure', 1)  # type: _coconut_matched_fields  #250 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #250 (line in Coconut source)
                        _coconut_match_set_name_code = _coconut_match_temp_17[0]  #250 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #250 (line in Coconut source)
            if _coconut_case_match_check_1:  #250 (line in Coconut source)
                code = _coconut_match_set_name_code  #250 (line in Coconut source)
                err = _coconut_match_set_name_err  #250 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #250 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (ExitFailure(code), _, err)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #250 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #250 (line in Coconut source)
            return _coconut_tail_call_of(error)(f"exit code {code} from readProcess: {shown}\n\nstderr:\n{err}")  #251 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #245 (line in Coconut source)
        if TYPE_CHECKING:  #245 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #245 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) and _coconut.len(_coconut_case_match_to_1) == 3:  #245 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut_case_match_to_1[0]  #245 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut_case_match_to_1[2]  #245 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(ExitSuccess, 0)[0] or ExitSuccess) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(ExitFailure, 1)[0] or ExitFailure):  #245 (line in Coconut source)
                    _coconut.match_already_handled()  #245 (line in Coconut source)
                else:  #245 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #245 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #245 (line in Coconut source)
            else:  #245 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_1, _coconut_case_match_to_1 if not _coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #245 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #245 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def preFilter(  #254 (line in Coconut source)
    path: Maybe[str],  #255 (line in Coconut source)
    settings: ShakespeareSettings,  #256 (line in Coconut source)
    template: str  #257 (line in Coconut source)
    ) -> IO[str]:  #258 (line in Coconut source)
    """
    preFilter :: Maybe FilePath -> ShakespeareSettings -> String -> IO String
    -- converts a template; the path is only for errors
    """  #262 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _converted(maybe(None, ident, path), settings, template))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preFilter)  #254 (line in Coconut source)


if TYPE_CHECKING:  #266 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    def _converted(path: _coconut.typing.Optional[str], settings: ShakespeareSettings, template: str) -> str:  #266 (line in Coconut source)

        if template.strip():  #268 (line in Coconut source)
            _coconut_case_match_to_2 = settings.preConversion  #269 (line in Coconut source)
            _coconut_case_match_check_2 = False  # type: _coconut.bool  #270 (line in Coconut source)
            if TYPE_CHECKING:  #270 (line in Coconut source)
                _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #270 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #270 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #270 (line in Coconut source)
                if _coconut_match_temp_18 is not None:  #270 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #270 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #270 (line in Coconut source)
                return template  #271 (line in Coconut source)
            if _coconut_case_match_check_2 is False:  #272 (line in Coconut source)
                if TYPE_CHECKING:  #272 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #272 (line in Coconut source)
                    _coconut_match_set_name_pre = _coconut.unmatched  #272 (line in Coconut source)
                    pre = _coconut.unmatched  #272 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #272 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #272 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #272 (line in Coconut source)
                        _coconut_match_set_name_pre = _coconut_match_temp_19[0]  #272 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #272 (line in Coconut source)
                if _coconut_case_match_check_2:  #272 (line in Coconut source)
                    pre = _coconut_match_set_name_pre  #272 (line in Coconut source)
                if _coconut_case_match_check_2 is True:  #272 (line in Coconut source)
                    pieces = _pieces(settings, pre, template)  #273 (line in Coconut source)
                    code = "".join([piece for piece, _ in pieces])  #274 (line in Coconut source)
                    variables = [found for _, found in pieces if found is not None]  #275 (line in Coconut source)
                    wrapping = pre.wrapInsertion if variables else nothing  #276 (line in Coconut source)
                    before = maybe(code, lambda w: _with_parameters(w, variables, code), wrapping)  #277 (line in Coconut source)
                    after = _run_conversion(pre.preConvert, before, path)  #278 (line in Coconut source)
                    return maybe(after, lambda w: _with_arguments(w, variables, after), wrapping)  #279 (line in Coconut source)
            if _coconut_case_match_check_2 is False:  #269 (line in Coconut source)
                if TYPE_CHECKING:  #269 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #269 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #269 (line in Coconut source)
                        _coconut.match_already_handled()  #269 (line in Coconut source)
                    else:  #269 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_2)  #269 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_2)  #269 (line in Coconut source)
                    assert not _coconut.isinstance(settings.preConversion, (_coconut.unhandled_data_type(Nothing, 0)[0] or Nothing, _coconut.unhandled_data_type(Just, 1)[0] or Just))  #269 (line in Coconut source)

            return None  #268 (line in Coconut source)
        return template  #280 (line in Coconut source)


else:  #266 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    @_coconut_match_params('0 path, settings, template', {"path": '_coconut.typing.Optional[str]', "settings": 'ShakespeareSettings', "template": 'str', "return": 'str'})  #266 (line in Coconut source)
    def _converted(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #266 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #266 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #266 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #266 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #266 (line in Coconut source)
        if not _coconut_match_check_1:  #268 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #268 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("path" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("settings" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("template" in _coconut_match_kwargs)):  #268 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("path")  #268 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("settings")  #268 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("template")  #268 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_20  #268 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_match_temp_21  #268 (line in Coconut source)
                _coconut_match_set_name_template = _coconut_match_temp_22  #268 (line in Coconut source)
                if not _coconut_match_kwargs:  #268 (line in Coconut source)
                    _coconut_match_check_1 = True  #268 (line in Coconut source)
            if _coconut_match_check_1:  #268 (line in Coconut source)
                path = _coconut_match_set_name_path  #268 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #268 (line in Coconut source)
                template = _coconut_match_set_name_template  #268 (line in Coconut source)
                if template.strip():  #268 (line in Coconut source)

                    _coconut_case_match_to_2 = settings.preConversion  #269 (line in Coconut source)
                    _coconut_case_match_check_2 = False  # type: _coconut.bool  #270 (line in Coconut source)
                    if TYPE_CHECKING:  #270 (line in Coconut source)
                        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #270 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #270 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #270 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #270 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #270 (line in Coconut source)
                    if _coconut_case_match_check_2 is True:  #270 (line in Coconut source)
                        return template  #271 (line in Coconut source)
                    if _coconut_case_match_check_2 is False:  #272 (line in Coconut source)
                        if TYPE_CHECKING:  #272 (line in Coconut source)
                            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #272 (line in Coconut source)
                            _coconut_match_set_name_pre = _coconut.unmatched  #272 (line in Coconut source)
                            pre = _coconut.unmatched  #272 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #272 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #272 (line in Coconut source)
                            if _coconut_match_temp_19 is not None:  #272 (line in Coconut source)
                                _coconut_match_set_name_pre = _coconut_match_temp_19[0]  #272 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #272 (line in Coconut source)
                        if _coconut_case_match_check_2:  #272 (line in Coconut source)
                            pre = _coconut_match_set_name_pre  #272 (line in Coconut source)
                        if _coconut_case_match_check_2 is True:  #272 (line in Coconut source)
                            pieces = _pieces(settings, pre, template)  #273 (line in Coconut source)
                            code = "".join([piece for piece, _ in pieces])  #274 (line in Coconut source)
                            variables = [found for _, found in pieces if found is not None]  #275 (line in Coconut source)
                            wrapping = pre.wrapInsertion if variables else nothing  #276 (line in Coconut source)
                            before = maybe(code, lambda w: _with_parameters(w, variables, code), wrapping)  #277 (line in Coconut source)
                            after = _run_conversion(pre.preConvert, before, path)  #278 (line in Coconut source)
                            return _coconut_tail_call_of(maybe)(after, lambda w: _with_arguments(w, variables, after), wrapping)  #279 (line in Coconut source)
                    if _coconut_case_match_check_2 is False:  #269 (line in Coconut source)
                        if TYPE_CHECKING:  #269 (line in Coconut source)
                            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #269 (line in Coconut source)
                            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #269 (line in Coconut source)
                                _coconut.match_already_handled()  #269 (line in Coconut source)
                            else:  #269 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_case_match_to_2)  #269 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_case_match_to_2)  #269 (line in Coconut source)
                            assert not _coconut.isinstance(settings.preConversion, (_coconut.unhandled_data_type(Nothing, 0)[0] or Nothing, _coconut.unhandled_data_type(Just, 1)[0] or Just))  #269 (line in Coconut source)

                else:  #268 (line in Coconut source)
                    _coconut_match_check_1 = False  #268 (line in Coconut source)

        if not _coconut_match_check_1:  #280 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #280 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("template" in _coconut_match_kwargs)):  #280 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("template")  #280 (line in Coconut source)
                _coconut_match_set_name_template = _coconut_match_temp_23  #280 (line in Coconut source)
                if not _coconut_match_kwargs:  #280 (line in Coconut source)
                    _coconut_match_check_1 = True  #280 (line in Coconut source)
            if _coconut_match_check_1:  #280 (line in Coconut source)
                template = _coconut_match_set_name_template  #280 (line in Coconut source)

                return template  #280 (line in Coconut source)



        if _coconut_match_check_1 is False:  #266 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _converted', _coconut_match_args, _coconut_match_kwargs)  #266 (line in Coconut source)




if TYPE_CHECKING:  #283 (line in Coconut source)
    @_coconut_tco  #283 (line in Coconut source)
    def _run_conversion(conversion: PreConversion, code: str, path: _coconut.typing.Optional[str]) -> str:  #283 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #283 (line in Coconut source)
            if _coconut.isinstance(conversion, Id) or _coconut.isinstance(conversion, ReadProcess):  #283 (line in Coconut source)
                pass  #283 (line in Coconut source)
            else:  #283 (line in Coconut source)
                _coconut.match_must_be_total(conversion)  #283 (line in Coconut source)
        if _coconut.isinstance(conversion, Id):  #285 (line in Coconut source)
            return code  #285 (line in Coconut source)
        if _coconut.isinstance(conversion, ReadProcess):  #286 (line in Coconut source)
            command = conversion.command  #286 (line in Coconut source)
            args = conversion.args  #286 (line in Coconut source)
            return _process_output(command, tuple(args), code, path)  #287 (line in Coconut source)


        raise _coconut.NotImplementedError  #283 (line in Coconut source)
else:  #283 (line in Coconut source)
    @_coconut_tco  #283 (line in Coconut source)
    @_coconut_match_params('1 conversion, code, path', {"conversion": 'PreConversion', "code": 'str', "path": '_coconut.typing.Optional[str]', "return": 'str'})  #283 (line in Coconut source)
    def _run_conversion(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #283 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #283 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #283 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #283 (line in Coconut source)
        if not _coconut_match_check_2:  #285 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("code" not in _coconut_match_kwargs):  #285 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #285 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_args[1]  #285 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Id):  #285 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is Id and _coconut.len(_coconut_match_temp_24) == 0 else _coconut_match_data_fields(_coconut_match_temp_24, Id, 'Id', 0)  #285 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #285 (line in Coconut source)
                        if not _coconut_match_kwargs:  #285 (line in Coconut source)
                            _coconut_match_check_2 = True  #285 (line in Coconut source)
            if _coconut_match_check_2:  #285 (line in Coconut source)
                code = _coconut_match_set_name_code  #285 (line in Coconut source)

                return code  #285 (line in Coconut source)

        if not _coconut_match_check_2:  #286 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("code" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("path" in _coconut_match_kwargs)):  #286 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #286 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("code")  #286 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("path")  #286 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, ReadProcess):  #286 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is ReadProcess and _coconut.len(_coconut_match_temp_26) == 2 else _coconut_match_data_fields(_coconut_match_temp_26, ReadProcess, 'ReadProcess', 2)  #286 (line in Coconut source)
                    _coconut_match_set_name_code = _coconut_match_temp_27  #286 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_28  #286 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #286 (line in Coconut source)
                        _coconut_match_set_name_command = _coconut_match_temp_29[0]  #286 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_29[1]  #286 (line in Coconut source)
                        if not _coconut_match_kwargs:  #286 (line in Coconut source)
                            _coconut_match_check_2 = True  #286 (line in Coconut source)
            if _coconut_match_check_2:  #286 (line in Coconut source)
                command = _coconut_match_set_name_command  #286 (line in Coconut source)
                args = _coconut_match_set_name_args  #286 (line in Coconut source)
                code = _coconut_match_set_name_code  #286 (line in Coconut source)
                path = _coconut_match_set_name_path  #286 (line in Coconut source)

                return _coconut_tail_call_of(_process_output)(command, tuple(args), code, path)  #287 (line in Coconut source)



        if _coconut_match_check_2 is False:  #283 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _run_conversion', _coconut_match_args, _coconut_match_kwargs)  #283 (line in Coconut source)




@_coconut_tco  #290 (line in Coconut source)
def _pieces(  #290 (line in Coconut source)
    settings: ShakespeareSettings,  #291 (line in Coconut source)
    pre: PreConvert,  #292 (line in Coconut source)
    template: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Optional[str]])]:  #293 (line in Coconut source)
    """The code in a template, with each thing that it puts in, if any."""  #295 (line in Coconut source)
    rename = _variable_name if (isinstance)(pre.wrapInsertion, Just) else ident  #296 (line in Coconut source)
    recorded = _coconut_lambda_partial(either, lambda s: (s, None), lambda s: (rename(s), s))  #297 (line in Coconut source)
    special = (  #298 (line in Coconut source)
        settings.varChar  #299 (line in Coconut source)
        + settings.urlChar  #300 (line in Coconut source)
        + settings.intChar  #301 (line in Coconut source)
        + pre.preEscapeIgnoreLine  #302 (line in Coconut source)
        + pre.preEscapeIgnoreBalanced)  #303 (line in Coconut source)
    piece = choice([*(  #305 (line in Coconut source)
                try_(_quoted(c)).__fmap__(lambda s: (s, None))  #308 (line in Coconut source)
                for c in pre.preEscapeIgnoreBalanced),  #309 (line in Coconut source)
            parseVarString(settings.varChar).__fmap__(recorded),  #311 (line in Coconut source)
            parseUrlString(settings.urlChar, "?").__fmap__(recorded),  #312 (line in Coconut source)
            parseIntString(settings.intChar).__fmap__(recorded),  #313 (line in Coconut source)
            _comment(pre.preEscapeIgnoreLine).__fmap__(lambda s: (s, None)),  #314 (line in Coconut source)
            many1(noneOf(special)).__fmap__(lambda cs: ("".join(cs), None))])  #315 (line in Coconut source)
    _coconut_case_match_to_3 = parse(many1(piece), template, template)  #318 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #319 (line in Coconut source)
    if TYPE_CHECKING:  #319 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #319 (line in Coconut source)
        _coconut_match_set_name_pieces = _coconut.unmatched  #319 (line in Coconut source)
        pieces = _coconut.unmatched  #319 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #319 (line in Coconut source)
        _coconut_match_temp_30 = _coconut_match_fields(_coconut_case_match_to_3, Right, 'Right', 1)  # type: _coconut_matched_fields  #319 (line in Coconut source)
        if _coconut_match_temp_30 is not None:  #319 (line in Coconut source)
            _coconut_match_set_name_pieces = _coconut_match_temp_30[0]  #319 (line in Coconut source)
            _coconut_case_match_check_3 = True  #319 (line in Coconut source)
    if _coconut_case_match_check_3:  #319 (line in Coconut source)
        pieces = _coconut_match_set_name_pieces  #319 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #319 (line in Coconut source)
        return pieces  #320 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #321 (line in Coconut source)
        if TYPE_CHECKING:  #321 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #321 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #321 (line in Coconut source)
            err = _coconut.unmatched  #321 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #321 (line in Coconut source)
            _coconut_match_temp_31 = _coconut_match_fields(_coconut_case_match_to_3, Left, 'Left', 1)  # type: _coconut_matched_fields  #321 (line in Coconut source)
            if _coconut_match_temp_31 is not None:  #321 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_31[0]  #321 (line in Coconut source)
                _coconut_case_match_check_3 = True  #321 (line in Coconut source)
        if _coconut_case_match_check_3:  #321 (line in Coconut source)
            err = _coconut_match_set_name_err  #321 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #321 (line in Coconut source)
            return _coconut_tail_call_of(error)(str(err))  #322 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #318 (line in Coconut source)
        if TYPE_CHECKING:  #318 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #318 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #318 (line in Coconut source)
                _coconut.match_already_handled()  #318 (line in Coconut source)
            else:  #318 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #318 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #318 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pieces)  #290 (line in Coconut source)


@do  #325 (line in Coconut source)
@_coconut_lazy_annotated  #326 (line in Coconut source)
async def _quoted(quote: str) -> Parsec[str]:  #326 (line in Coconut source)
    await char(quote)  #327 (line in Coconut source)
    inside = await many(noneOf(quote))  #328 (line in Coconut source)
    await char(quote)  #329 (line in Coconut source)
    return pure(quote + "".join(inside) + quote)  #330 (line in Coconut source)



@do  #333 (line in Coconut source)
@_coconut_lazy_annotated  #334 (line in Coconut source)
async def _comment(starts: str) -> Parsec[str]:  #334 (line in Coconut source)
    start = await oneOf(starts)  #335 (line in Coconut source)
    rest = await many(noneOf("\r\n"))  #336 (line in Coconut source)
    return pure(start + "".join(rest))  #337 (line in Coconut source)



def _variable_name(found: str) -> str:  #340 (line in Coconut source)
    return "shakespeare_var_" + "".join([c for c in found if c.isalnum()])  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_variable_name)  #340 (line in Coconut source)


def _with_parameters(w: WrapInsertion, variables: _coconut.typing.Sequence[str], code: str) -> str:  #344 (line in Coconut source)
    _coconut_where_indented_0 = maybe(  #351 (line in Coconut source)
        code,  #352 (line in Coconut source)
        lambda indent: "".join([indent + line + "\n" for line in code.splitlines()]),  #353 (line in Coconut source)
        w.wrapInsertionIndent)  #354 (line in Coconut source)


    return (w.wrapInsertionStartBegin  #345 (line in Coconut source)
        + w.wrapInsertionSeparator.join(map(_variable_name, variables))  #346 (line in Coconut source)
        + w.wrapInsertionStartClose  #347 (line in Coconut source)
        +  #348 (line in Coconut source)
        _coconut_where_indented_0 + w.wrapInsertionEnd)  #349 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_parameters)  #344 (line in Coconut source)


def _with_arguments(w: WrapInsertion, variables: _coconut.typing.Sequence[str], code: str) -> str:  #358 (line in Coconut source)
    _coconut_where_bare_0 = code.rstrip("; \t\n\r\f\v")  #364 (line in Coconut source)


    # Templates:


    return ((f"({_coconut_where_bare_0})" if w.wrapInsertionAddParens else _coconut_where_bare_0)  #359 (line in Coconut source)
        + "("  #360 (line in Coconut source)
        + ", ".join(variables)  #361 (line in Coconut source)
        + ");\n")  #362 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_arguments)  #358 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def shakespeareFromString(  #370 (line in Coconut source)
    settings: ShakespeareSettings,  #371 (line in Coconut source)
    s: str, /,  #372 (line in Coconut source)
    *scopes: Scope,  #374 (line in Coconut source)
    **names: T.Any  #375 (line in Coconut source)
    ) -> T.Any:  #376 (line in Coconut source)
    """
    shakespeareFromString :: ShakespeareSettings -> String -> Q Exp
    -- a Shakespeare url, or just what it gives if there's justVarInterpolation
    """  #380 (line in Coconut source)
    return _coconut_tail_call_of(_run_contents)(  #381 (line in Coconut source)
        settings,  #382 (line in Coconut source)
        _contents_of(settings, _converted(None, settings, s)),  #383 (line in Coconut source)
        make_scope(scopes, names))  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shakespeareFromString)  #370 (line in Coconut source)


shakespeare = shakespeareFromString  #388 (line in Coconut source)


@_coconut_tco  #391 (line in Coconut source)
def shakespeareFile(  #391 (line in Coconut source)
    settings: ShakespeareSettings,  #392 (line in Coconut source)
    path: str, /,  #393 (line in Coconut source)
    *scopes: Scope,  #395 (line in Coconut source)
    **names: T.Any  #396 (line in Coconut source)
    ) -> T.Any:  #397 (line in Coconut source)
    """
    shakespeareFile :: ShakespeareSettings -> FilePath -> Q Exp
    """  #400 (line in Coconut source)
    return _coconut_tail_call_of(_run_contents)(  #401 (line in Coconut source)
        settings,  #402 (line in Coconut source)
        _contents_of(settings, _converted(path, settings, read_template(path))),  #403 (line in Coconut source)
        make_scope(scopes, names))  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shakespeareFile)  #391 (line in Coconut source)


@_coconut_tco  #408 (line in Coconut source)
def shakespeareFileReload(  #408 (line in Coconut source)
    settings: ShakespeareSettings,  #409 (line in Coconut source)
    path: str, /,  #410 (line in Coconut source)
    *scopes: Scope,  #412 (line in Coconut source)
    **names: T.Any  #413 (line in Coconut source)
    ) -> T.Any:  #414 (line in Coconut source)
    """
    shakespeareFileReload :: ShakespeareSettings -> FilePath -> Q Exp
    -- reads the file again each time that the template is rendered
    """  #418 (line in Coconut source)
    if settings.justVarInterpolation:  #419 (line in Coconut source)
        return _coconut_tail_call_of(shakespeareFile)(settings, path, *scopes, **names)  #420 (line in Coconut source)
    return lambda render: shakespeareFile(settings, path, *scopes, **names)(render)  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shakespeareFileReload)  #408 (line in Coconut source)


@deriving(Ord, Read, Enum, Bounded)  #424 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('VarType'))  #425 (line in Coconut source)
class _coconut_union_VarType(_coconut.union_base):  #425 (line in Coconut source)
    """
    data VarType = VTPlain | VTUrl | VTUrlParam | VTMixin
    -- how a template uses an expression
    """  #429 (line in Coconut source)
    __slots__ = ()  #425 (line in Coconut source)
    if TYPE_CHECKING:  #425 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[VTPlain], _coconut.typing.Type[VTUrl], _coconut.typing.Type[VTUrlParam], _coconut.typing.Type[VTMixin]], ...]]'  #425 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_VarType]]'  #425 (line in Coconut source)
    else:  #425 (line in Coconut source)
        _coconut_union_variants = ('VTPlain', 'VTUrl', 'VTUrlParam', 'VTMixin')  #425 (line in Coconut source)
class VTPlain(_coconut_union_VarType, _coconut.collections.namedtuple("VTPlain", ()), _coconut.union_variant):  #430 (line in Coconut source)
    __slots__ = ()  #430 (line in Coconut source)
    _coconut_is_data = True  #430 (line in Coconut source)
    __match_args__ = ()  #430 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #430 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #430 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #430 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #430 (line in Coconut source)
    def __eq__(self, other):  #430 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #430 (line in Coconut source)
    def __hash__(self):  #430 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #430 (line in Coconut source)
    if not TYPE_CHECKING:  #430 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #430 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #430 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #430 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #430 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #430 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #430 (line in Coconut source)

class VTUrl(_coconut_union_VarType, _coconut.collections.namedtuple("VTUrl", ()), _coconut.union_variant):  #431 (line in Coconut source)
    __slots__ = ()  #431 (line in Coconut source)
    _coconut_is_data = True  #431 (line in Coconut source)
    __match_args__ = ()  #431 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #431 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #431 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #431 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #431 (line in Coconut source)
    def __eq__(self, other):  #431 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #431 (line in Coconut source)
    def __hash__(self):  #431 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #431 (line in Coconut source)
    if not TYPE_CHECKING:  #431 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #431 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #431 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #431 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #431 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #431 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #431 (line in Coconut source)

class VTUrlParam(_coconut_union_VarType, _coconut.collections.namedtuple("VTUrlParam", ()), _coconut.union_variant):  #432 (line in Coconut source)
    __slots__ = ()  #432 (line in Coconut source)
    _coconut_is_data = True  #432 (line in Coconut source)
    __match_args__ = ()  #432 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #432 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #432 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #432 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #432 (line in Coconut source)
    def __eq__(self, other):  #432 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #432 (line in Coconut source)
    def __hash__(self):  #432 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #432 (line in Coconut source)
    if not TYPE_CHECKING:  #432 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #432 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #432 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #432 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #432 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #432 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #432 (line in Coconut source)

class VTMixin(_coconut_union_VarType, _coconut.collections.namedtuple("VTMixin", ()), _coconut.union_variant):  #433 (line in Coconut source)
    __slots__ = ()  #433 (line in Coconut source)
    _coconut_is_data = True  #433 (line in Coconut source)
    __match_args__ = ()  #433 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #433 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #433 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #433 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #433 (line in Coconut source)
    def __eq__(self, other):  #433 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #433 (line in Coconut source)
    def __hash__(self):  #433 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #433 (line in Coconut source)
    if not TYPE_CHECKING:  #433 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #433 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #433 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #433 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #433 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #433 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #433 (line in Coconut source)



if TYPE_CHECKING:  #425 (line in Coconut source)
    VarType: _coconut.typing.TypeAlias = VTPlain | VTUrl | VTUrlParam | VTMixin  #425 (line in Coconut source)
else:  #425 (line in Coconut source)
    _coconut_union_VarType.__union_variants__ = (VTPlain, VTUrl, VTUrlParam, VTMixin)  #425 (line in Coconut source)
    _coconut_union_VarType.__union__ = _coconut_union_VarType  #425 (line in Coconut source)
    VarType = _coconut_union_VarType  #425 (line in Coconut source)

def shakespeareUsedIdentifiers(  #436 (line in Coconut source)
    settings: ShakespeareSettings,  #437 (line in Coconut source)
    s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Deref, VarType])]:  #438 (line in Coconut source)
    """
    shakespeareUsedIdentifiers :: ShakespeareSettings -> String -> [(Deref, VarType)]
    """  #442 (line in Coconut source)
    return [used for content in _contents_of(settings, s) for used in _used(content)]  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shakespeareUsedIdentifiers)  #436 (line in Coconut source)


if TYPE_CHECKING:  #446 (line in Coconut source)
    def _used(content: Content) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Deref, VarType])]:  #446 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #446 (line in Coconut source)
            if _coconut.isinstance(content, ContentRaw) or _coconut.isinstance(content, ContentVar) or _coconut.isinstance(content, ContentUrl) or _coconut.isinstance(content, ContentUrlParam) or _coconut.isinstance(content, ContentMix):  #446 (line in Coconut source)
                pass  #446 (line in Coconut source)
            else:  #446 (line in Coconut source)
                _coconut.match_must_be_total(content)  #446 (line in Coconut source)
        if _coconut.isinstance(content, ContentRaw):  #448 (line in Coconut source)
            return []  #448 (line in Coconut source)
        if _coconut.isinstance(content, ContentVar):  #449 (line in Coconut source)
            _coconut_case_deref_4 = content.deref  #449 (line in Coconut source)
            return [(_coconut_case_deref_4, VTPlain()),]  #449 (line in Coconut source)
        if _coconut.isinstance(content, ContentUrl):  #450 (line in Coconut source)
            _coconut_case_deref_5 = content.deref  #450 (line in Coconut source)
            return [(_coconut_case_deref_5, VTUrl()),]  #450 (line in Coconut source)
        if _coconut.isinstance(content, ContentUrlParam):  #451 (line in Coconut source)
            _coconut_case_deref_6 = content.deref  #451 (line in Coconut source)
            return [(_coconut_case_deref_6, VTUrlParam()),]  #451 (line in Coconut source)
        if _coconut.isinstance(content, ContentMix):  #452 (line in Coconut source)
            _coconut_case_deref_7 = content.deref  #452 (line in Coconut source)
            return [(_coconut_case_deref_7, VTMixin()),]  #452 (line in Coconut source)


        raise _coconut.NotImplementedError  #446 (line in Coconut source)
else:  #446 (line in Coconut source)
    @_coconut_match_params('1 content', {"content": 'Content', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[Deref, VarType])]'})  #446 (line in Coconut source)
    def _used(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #446 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #446 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #446 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #446 (line in Coconut source)
        if not _coconut_match_check_3:  #448 (line in Coconut source)
            if _coconut_match_args_len == 1:  #448 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #448 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, ContentRaw):  #448 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is ContentRaw and _coconut.len(_coconut_match_temp_32) == 1 else _coconut_match_data_fields(_coconut_match_temp_32, ContentRaw, 'ContentRaw', 1)  #448 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #448 (line in Coconut source)
                        if not _coconut_match_kwargs:  #448 (line in Coconut source)
                            _coconut_match_check_3 = True  #448 (line in Coconut source)
            if _coconut_match_check_3:  #448 (line in Coconut source)

                return []  #448 (line in Coconut source)

        if not _coconut_match_check_3:  #449 (line in Coconut source)
            if _coconut_match_args_len == 1:  #449 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #449 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, ContentVar):  #449 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is ContentVar and _coconut.len(_coconut_match_temp_34) == 1 else _coconut_match_data_fields(_coconut_match_temp_34, ContentVar, 'ContentVar', 1)  #449 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #449 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_35[0]  #449 (line in Coconut source)
                        if not _coconut_match_kwargs:  #449 (line in Coconut source)
                            _coconut_match_check_3 = True  #449 (line in Coconut source)
            if _coconut_match_check_3:  #449 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #449 (line in Coconut source)

                return [(deref, VTPlain()),]  #449 (line in Coconut source)

        if not _coconut_match_check_3:  #450 (line in Coconut source)
            if _coconut_match_args_len == 1:  #450 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #450 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, ContentUrl):  #450 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is ContentUrl and _coconut.len(_coconut_match_temp_36) == 1 else _coconut_match_data_fields(_coconut_match_temp_36, ContentUrl, 'ContentUrl', 1)  #450 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #450 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_37[0]  #450 (line in Coconut source)
                        if not _coconut_match_kwargs:  #450 (line in Coconut source)
                            _coconut_match_check_3 = True  #450 (line in Coconut source)
            if _coconut_match_check_3:  #450 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #450 (line in Coconut source)

                return [(deref, VTUrl()),]  #450 (line in Coconut source)

        if not _coconut_match_check_3:  #451 (line in Coconut source)
            if _coconut_match_args_len == 1:  #451 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #451 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, ContentUrlParam):  #451 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is ContentUrlParam and _coconut.len(_coconut_match_temp_38) == 1 else _coconut_match_data_fields(_coconut_match_temp_38, ContentUrlParam, 'ContentUrlParam', 1)  #451 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #451 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_39[0]  #451 (line in Coconut source)
                        if not _coconut_match_kwargs:  #451 (line in Coconut source)
                            _coconut_match_check_3 = True  #451 (line in Coconut source)
            if _coconut_match_check_3:  #451 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #451 (line in Coconut source)

                return [(deref, VTUrlParam()),]  #451 (line in Coconut source)

        if not _coconut_match_check_3:  #452 (line in Coconut source)
            if _coconut_match_args_len == 1:  #452 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #452 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, ContentMix):  #452 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is ContentMix and _coconut.len(_coconut_match_temp_40) == 1 else _coconut_match_data_fields(_coconut_match_temp_40, ContentMix, 'ContentMix', 1)  #452 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #452 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_41[0]  #452 (line in Coconut source)
                        if not _coconut_match_kwargs:  #452 (line in Coconut source)
                            _coconut_match_check_3 = True  #452 (line in Coconut source)
            if _coconut_match_check_3:  #452 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #452 (line in Coconut source)

                return [(deref, VTMixin()),]  #452 (line in Coconut source)



        if _coconut_match_check_3 is False:  #446 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _used', _coconut_match_args, _coconut_match_kwargs)  #446 (line in Coconut source)




__all__ = [  #455 (line in Coconut source)
    "ShakespeareSettings",  #456 (line in Coconut source)
    "PreConvert",  #457 (line in Coconut source)
    "WrapInsertion",  #458 (line in Coconut source)
    "PreConversion",  #459 (line in Coconut source)
    "ReadProcess",  #460 (line in Coconut source)
    "Id",  #461 (line in Coconut source)
    "defaultShakespeareSettings",  #462 (line in Coconut source)
    "shakespeare",  #463 (line in Coconut source)
    "shakespeareFile",  #464 (line in Coconut source)
    "shakespeareFileReload",  #465 (line in Coconut source)
    "shakespeareFromString",  #466 (line in Coconut source)
    "shakespeareUsedIdentifiers",  #467 (line in Coconut source)
    "RenderUrl",  #468 (line in Coconut source)
    "VarType",  #469 (line in Coconut source)
    "VTPlain",  #470 (line in Coconut source)
    "VTUrl",  #471 (line in Coconut source)
    "VTUrlParam",  #472 (line in Coconut source)
    "VTMixin",  #473 (line in Coconut source)
    "Deref",  #474 (line in Coconut source)
    "preFilter"]  #475 (line in Coconut source)
