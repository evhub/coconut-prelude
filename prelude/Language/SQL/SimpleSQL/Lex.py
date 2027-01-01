#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x384de649

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Language/SQL/SimpleSQL/Lex.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.SQL.SimpleSQL.Lex: the tokens of SQL.

    lexSQL(ansi2011, False, "", nothing, "select 'a'")
    # Right([Identifier(Nothing(), 'select'), Whitespace(' '), SqlString("'", "'", 'a')])

Nothing is lost: prettyTokens gives back the text that was lexed.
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.classes import pure  #12 (line in Coconut source)
from prelude.base.deriving import deriving  #13 (line in Coconut source)
from prelude.base.deriving import Ord  #13 (line in Coconut source)
from prelude.base.deriving import Read  #13 (line in Coconut source)
from prelude.base.types import Either  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Nothing  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Dialect import ansi2011  #15 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Dialect import Dialect  #15 (line in Coconut source)
from prelude.Text.Megaparsec import anySingle  #16 (line in Coconut source)
from prelude.Text.Megaparsec import choice  #16 (line in Coconut source)
from prelude.Text.Megaparsec import chunk  #16 (line in Coconut source)
from prelude.Text.Megaparsec import eof  #16 (line in Coconut source)
from prelude.Text.Megaparsec import fancyFailure  #16 (line in Coconut source)
from prelude.Text.Megaparsec import getOffset  #16 (line in Coconut source)
from prelude.Text.Megaparsec import hidden  #16 (line in Coconut source)
from prelude.Text.Megaparsec import label  #16 (line in Coconut source)
from prelude.Text.Megaparsec import lazy  #16 (line in Coconut source)
from prelude.Text.Megaparsec import lookAhead  #16 (line in Coconut source)
from prelude.Text.Megaparsec import many  #16 (line in Coconut source)
from prelude.Text.Megaparsec import match_  #16 (line in Coconut source)
from prelude.Text.Megaparsec import notFollowedBy  #16 (line in Coconut source)
from prelude.Text.Megaparsec import oneOf  #16 (line in Coconut source)
from prelude.Text.Megaparsec import option  #16 (line in Coconut source)
from prelude.Text.Megaparsec import optional  #16 (line in Coconut source)
from prelude.Text.Megaparsec import Parsec  #16 (line in Coconut source)
from prelude.Text.Megaparsec import ParseErrorBundle  #16 (line in Coconut source)
from prelude.Text.Megaparsec import region  #16 (line in Coconut source)
from prelude.Text.Megaparsec import runParser_  #16 (line in Coconut source)
from prelude.Text.Megaparsec import satisfy  #16 (line in Coconut source)
from prelude.Text.Megaparsec import takeWhile1P  #16 (line in Coconut source)
from prelude.Text.Megaparsec import takeWhileP  #16 (line in Coconut source)
from prelude.Text.Megaparsec import try_  #16 (line in Coconut source)
from prelude.Text.Megaparsec.Error import attachSourcePos  #43 (line in Coconut source)
from prelude.Text.Megaparsec.Error import ErrorFail  #43 (line in Coconut source)
from prelude.Text.Megaparsec.Error import setErrorOffset  #43 (line in Coconut source)
from prelude.Text.Megaparsec.Pos import SourcePos  #44 (line in Coconut source)
from prelude.Text.Megaparsec.State import initialState  #45 (line in Coconut source)
from prelude.Text.Megaparsec.State import PosState  #45 (line in Coconut source)
from prelude import _coconut_op_U2a_U3e  #46 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a  #46 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #46 (line in Coconut source)


@deriving(Ord, Read)  #49 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Token'))  #50 (line in Coconut source)
class _coconut_union_Token(_coconut.union_base):  #50 (line in Coconut source)
    """
    data Token = Symbol Text
               | Identifier (Maybe (Text, Text)) Text  -- what it's quoted with, and it, with its quotes still doubled
               | PrefixedVariable Char Text            -- :a, @a, #a
               | PositionalArg Int                     -- $1
               | SqlString Text Text Text              -- how it starts, how it ends, and what's inside
               | SqlNumber Text
               | Whitespace Text
               | LineComment Text                      -- with its --, and its newline if it has one
               | BlockComment Text                     -- with its /* and */
               | InvalidToken Text                     -- only if it's asked for
    """  #62 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    if TYPE_CHECKING:  #50 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Symbol], _coconut.typing.Type[Identifier], _coconut.typing.Type[PrefixedVariable], _coconut.typing.Type[PositionalArg], _coconut.typing.Type[SqlString], _coconut.typing.Type[SqlNumber], _coconut.typing.Type[Whitespace], _coconut.typing.Type[LineComment], _coconut.typing.Type[BlockComment], _coconut.typing.Type[InvalidToken]], ...]]'  #50 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Token]]'  #50 (line in Coconut source)
    else:  #50 (line in Coconut source)
        _coconut_union_variants = ('Symbol', 'Identifier', 'PrefixedVariable', 'PositionalArg', 'SqlString', 'SqlNumber', 'Whitespace', 'LineComment', 'BlockComment', 'InvalidToken')  #50 (line in Coconut source)
class Symbol(_coconut_union_Token, _coconut.NamedTuple("Symbol", [("text", 'str')]), _coconut.union_variant):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('text',)  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        text: str  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #63 (line in Coconut source)
class Identifier(_coconut_union_Token, _coconut.NamedTuple("Identifier", [("quotes", 'Maybe[(_coconut.typing.Tuple[str, str])]'), ("text", 'str')]), _coconut.union_variant):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('quotes', 'text')  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        quotes: Maybe[(_coconut.typing.Tuple[str, str])]  #64 (line in Coconut source)
        text: str  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (quotes, text,) = _coconut.data_field_getters(2)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('quotes', 'text'))  #64 (line in Coconut source)
class PrefixedVariable(_coconut_union_Token, _coconut.NamedTuple("PrefixedVariable", [("prefix", 'str'), ("text", 'str')]), _coconut.union_variant):  #65 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('prefix', 'text')  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        prefix: str  #65 (line in Coconut source)
        text: str  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prefix, text,) = _coconut.data_field_getters(2)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prefix', 'text'))  #65 (line in Coconut source)
class PositionalArg(_coconut_union_Token, _coconut.NamedTuple("PositionalArg", [("n", 'int')]), _coconut.union_variant):  #66 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('n',)  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        n: int  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #66 (line in Coconut source)
class SqlString(_coconut_union_Token, _coconut.NamedTuple("SqlString", [("start", 'str'), ("end", 'str'), ("text", 'str')]), _coconut.union_variant):  #67 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('start', 'end', 'text')  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        start: str  #67 (line in Coconut source)
        end: str  #67 (line in Coconut source)
        text: str  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, end, text,) = _coconut.data_field_getters(3)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'end', 'text'))  #67 (line in Coconut source)
class SqlNumber(_coconut_union_Token, _coconut.NamedTuple("SqlNumber", [("text", 'str')]), _coconut.union_variant):  #68 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('text',)  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        text: str  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #68 (line in Coconut source)
class Whitespace(_coconut_union_Token, _coconut.NamedTuple("Whitespace", [("text", 'str')]), _coconut.union_variant):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('text',)  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        text: str  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #69 (line in Coconut source)
class LineComment(_coconut_union_Token, _coconut.NamedTuple("LineComment", [("text", 'str')]), _coconut.union_variant):  #70 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('text',)  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        text: str  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #70 (line in Coconut source)
class BlockComment(_coconut_union_Token, _coconut.NamedTuple("BlockComment", [("text", 'str')]), _coconut.union_variant):  #71 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('text',)  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        text: str  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #71 (line in Coconut source)
class InvalidToken(_coconut_union_Token, _coconut.NamedTuple("InvalidToken", [("text", 'str')]), _coconut.union_variant):  #72 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ('text',)  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        text: str  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #72 (line in Coconut source)


if TYPE_CHECKING:  #50 (line in Coconut source)
    Token: _coconut.typing.TypeAlias = Symbol | Identifier | PrefixedVariable | PositionalArg | SqlString | SqlNumber | Whitespace | LineComment | BlockComment | InvalidToken  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    _coconut_union_Token.__union_variants__ = (Symbol, Identifier, PrefixedVariable, PositionalArg, SqlString, SqlNumber, Whitespace, LineComment, BlockComment, InvalidToken)  #50 (line in Coconut source)
    _coconut_union_Token.__union__ = _coconut_union_Token  #50 (line in Coconut source)
    Token = _coconut_union_Token  #50 (line in Coconut source)

class WithPos(_coconut.NamedTuple("WithPos", [("startPos", 'SourcePos'), ("endPos", 'SourcePos'), ("tokenLength", 'int'), ("tokenVal", 'Token')])):  #75 (line in Coconut source)
    """
    data WithPos a = WithPos {startPos :: SourcePos, endPos :: SourcePos, tokenLength :: Int, tokenVal :: a}
    -- a token, and where it was
    """  #79 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ('startPos', 'endPos', 'tokenLength', 'tokenVal')  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        startPos: SourcePos  #75 (line in Coconut source)
        endPos: SourcePos  #75 (line in Coconut source)
        tokenLength: int  #75 (line in Coconut source)
        tokenVal: Token  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (startPos, endPos, tokenLength, tokenVal,) = _coconut.data_field_getters(4)  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)

    @_coconut_tco  #80 (line in Coconut source)
    def __str__(self) -> str:  #80 (line in Coconut source)
        return _coconut_tail_call_of(prettyToken)(ansi2011, self.tokenVal)  #80 (line in Coconut source)

    def __sourcePos__(self) -> SourcePos:  #81 (line in Coconut source)
        return self.startPos  #81 (line in Coconut source)

    def __endPos__(self) -> SourcePos:  #82 (line in Coconut source)
        return self.endPos  #82 (line in Coconut source)

    def __tokenLength__(self) -> int:  #83 (line in Coconut source)
        return self.tokenLength  #83 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('startPos', 'endPos', 'tokenLength', 'tokenVal'))  #83 (line in Coconut source)

if TYPE_CHECKING:  #87 (line in Coconut source)
    class _coconut_data_items_SQLStream(_coconut.typing.Tuple['_coconut.typing.Any', ...]):  #87 (line in Coconut source)
        pass  #87 (line in Coconut source)
    class _coconut_data_fields_SQLStream(_coconut.data_own.contains, _coconut.data_own.getitem, _coconut_data_items_SQLStream, _coconut.data_fields_of[_coconut.typing.Tuple['_coconut.typing.Sequence[WithPos]', 'str', 'int', 'Dialect']]):  #87 (line in Coconut source)
        __match_args__ = ('tokens', 'source', 'firstLine', 'dialect')  #87 (line in Coconut source)
        def __new__(cls, tokens: '_coconut.typing.Sequence[WithPos]', source: 'str', firstLine: 'int', dialect: 'Dialect'):  #87 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #87 (line in Coconut source)
        @_coconut.property  #87 (line in Coconut source)
        def tokens(self) -> '_coconut.typing.Sequence[WithPos]':  #87 (line in Coconut source)
            raise _coconut.NotImplementedError()  #87 (line in Coconut source)
        @_coconut.property  #87 (line in Coconut source)
        def source(self) -> 'str':  #87 (line in Coconut source)
            raise _coconut.NotImplementedError()  #87 (line in Coconut source)
        @_coconut.property  #87 (line in Coconut source)
        def firstLine(self) -> 'int':  #87 (line in Coconut source)
            raise _coconut.NotImplementedError()  #87 (line in Coconut source)
        @_coconut.property  #87 (line in Coconut source)
        def dialect(self) -> 'Dialect':  #87 (line in Coconut source)
            raise _coconut.NotImplementedError()  #87 (line in Coconut source)
else:  #87 (line in Coconut source)
    _coconut_data_fields_SQLStream = _coconut.NamedTuple("SQLStream", [("tokens", '_coconut.typing.Sequence[WithPos]'), ("source", 'str'), ("firstLine", 'int'), ("dialect", 'Dialect')])  #87 (line in Coconut source)
@derive_data_methods  #86 (line in Coconut source)
class SQLStream(_coconut_data_fields_SQLStream):  #87 (line in Coconut source)
    """
    data SQLStream = SQLStream {sqlStreamInput :: String, unSQLStream :: [WithPos Token]}
    -- tokens to parse with Text.Megaparsec, for parsers of your own: errors
    --  show the lines of source, the first of which has the number firstLine,
    --  and parsers can ask for the dialect with getInput.__fmap__(.dialect)
    """  #93 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('tokens', 'source', 'firstLine', 'dialect')  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        tokens: _coconut.typing.Sequence[WithPos]  #87 (line in Coconut source)
        source: str  #87 (line in Coconut source)
        firstLine: int  #87 (line in Coconut source)
        dialect: Dialect  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tokens, source, firstLine, dialect,) = _coconut.data_field_getters(4)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)

    def __len__(self) -> int:  #94 (line in Coconut source)
        return len(self.tokens)  #94 (line in Coconut source)

    def __iter__(self):  #95 (line in Coconut source)
        return iter(self.tokens)  #95 (line in Coconut source)

    def __contains__(self, tok) -> bool:  #96 (line in Coconut source)
        return tok in self.tokens  #96 (line in Coconut source)


    @_coconut_tco  #98 (line in Coconut source)
    def __getitem__(self, i):  #98 (line in Coconut source)
        if (_coconut.isinstance)(i, slice):  #99 (line in Coconut source)
            return _coconut_tail_call_of(self._replace)(tokens=self.tokens[i])  #99 (line in Coconut source)
        return self.tokens[i]  #99 (line in Coconut source)


    @_coconut_tco  #102 (line in Coconut source)
    def __sourceLine__(self, n: int) -> Maybe[str]:  #102 (line in Coconut source)
        _coconut_where_lines_0 = self.source.split("\n") + ["",]  #104 (line in Coconut source)


        #: type ParseError = ParseErrorBundle Text Void
        return _coconut_tail_call_of(Just)(_coconut_where_lines_0[n - self.firstLine] or "<empty line>")  #103 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tokens', 'source', 'firstLine', 'dialect'))  #104 (line in Coconut source)

if TYPE_CHECKING:  #108 (line in Coconut source)
    ParseError = _coconut.TypeAliasType("ParseError", 'ParseErrorBundle')  # type: _coconut.typing.TypeAlias  #108 (line in Coconut source)
else:  #108 (line in Coconut source)
    ParseError = _coconut_type_alias('ParseError', 'ParseErrorBundle', _coconut.globals())  #108 (line in Coconut source)



# Lexing:


@_coconut_tco  #114 (line in Coconut source)
def lexSQLWithPositions(  #114 (line in Coconut source)
    dialect: Dialect,  #115 (line in Coconut source)
    invalid: bool,  #116 (line in Coconut source)
    filename: str,  #117 (line in Coconut source)
    start: Maybe[(_coconut.typing.Tuple[int, int])],  #118 (line in Coconut source)
    text: str  #119 (line in Coconut source)
    ) -> Either[ParseError, T.List[WithPos]]:  #120 (line in Coconut source)
    """
    lexSQLWithPositions :: Dialect -> Bool -> Text -> Maybe (Int, Int) -> Text -> Either ParseError [WithPos Token]
    -- lexSQL, with where each token was
    """  #124 (line in Coconut source)
    _coconut_where_line_0, _coconut_where_column_0 = start.x if (isinstance)(start, Just) else (1, 1)  #126 (line in Coconut source)
    _coconut_where_initial_0 = initialState(filename, text)  #127 (line in Coconut source)
    _coconut_where_state_0 = _coconut_where_initial_0._replace(  #128 (line in Coconut source)
        statePosState=_coconut_where_initial_0.statePosState._replace(  #129 (line in Coconut source)
            pstateSourcePos=SourcePos(filename, _coconut_where_line_0, _coconut_where_column_0)))  #130 (line in Coconut source)
    _coconut_where___0, _coconut_where_result_0 = runParser_(_all_tokens(_hashable(dialect), invalid), _coconut_where_state_0)  #133 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_result_0.__fmap__)(_coconut_partial(_placed, _coconut_where_state_0.statePosState))  #125 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lexSQLWithPositions)  #114 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def lexSQL(  #136 (line in Coconut source)
    dialect: Dialect,  #137 (line in Coconut source)
    invalid: bool,  #138 (line in Coconut source)
    filename: str,  #139 (line in Coconut source)
    start: Maybe[(_coconut.typing.Tuple[int, int])],  #140 (line in Coconut source)
    text: str  #141 (line in Coconut source)
    ) -> Either[ParseError, T.List[Token]]:  #142 (line in Coconut source)
    """
    lexSQL :: Dialect -> Bool -> Text -> Maybe (Int, Int) -> Text -> Either ParseError [Token]
    -- the tokens of some SQL. If invalid is true, the first character that
    --  isn't part of one ends them, as an InvalidToken, instead of being an
    --  error. The filename is only for errors, as is the line and column
    --  that the text starts at, if that isn't 1 and 1
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(lexSQLWithPositions(dialect, invalid, filename, start, text).__fmap__)(  #150 (line in Coconut source)
        lambda toks: [tok.tokenVal for tok in toks])  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lexSQL)  #136 (line in Coconut source)


def prettyError(err: ParseError) -> str:  #155 (line in Coconut source)
    """
    prettyError :: ParseError -> Text
    """  #158 (line in Coconut source)
    return str(err)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyError)  #155 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def _hashable(dialect: Dialect) -> Dialect:  #162 (line in Coconut source)
    """The dialect, with tuples for its lists, so that its lexer can be remembered."""  #163 (line in Coconut source)
    return _coconut_tail_call_of(Dialect)(*map(lambda x: T.cast(T.Any, tuple(x) if (_coconut.isinstance)(x, list) else x), dialect))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hashable)  #162 (line in Coconut source)


def _placed(start: PosState, toks: _coconut.typing.Sequence[(_coconut.typing.Tuple[Token, int])]) -> T.List[WithPos]:  #167 (line in Coconut source)
    """Tokens and the offsets that they end at, with positions."""  #168 (line in Coconut source)
    placed, _ = attachSourcePos(ident, [0, *map(_coconut.operator.itemgetter((1)), toks)], start)  #169 (line in Coconut source)
    return [  #170 (line in Coconut source)
        WithPos(before, after, end - begin, tok) for (tok, _), (  #171 (line in Coconut source)
            (begin, before),  #172 (line in Coconut source)
            (end, after),  #173 (line in Coconut source)
        ) in zip(toks, windowsof(2, placed))]  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_placed)  #167 (line in Coconut source)


@memoize(64)  #178 (line in Coconut source)
@_coconut_tco  #179 (line in Coconut source)
@_coconut_lazy_annotated  #179 (line in Coconut source)
def _all_tokens(d: Dialect, invalid: bool) -> Parsec[_coconut.typing.Sequence[(_coconut.typing.Tuple[Token, int])]]:  #179 (line in Coconut source)
    _coconut_where_ended_0 = hidden(eof)  #186 (line in Coconut source)


    return _coconut_tail_call_of(many(_ended(_token(d))).__bind__)(  #180 (line in Coconut source)
        lambda toks: (  #181 (line in Coconut source)
            choice([_coconut_where_ended_0.__fmap__(const(toks)), hidden(_ended(_invalid)).__fmap__(lambda tok: [*toks, tok])]) if invalid  #182 (line in Coconut source)
            else _coconut_where_ended_0.__fmap__(const(toks))))  #183 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def _ended(p: Parsec[Token]) -> Parsec[(_coconut.typing.Tuple[Token, int])]:  #189 (line in Coconut source)
    return _coconut_tail_call_of(p.__bind__)(lambda tok: getOffset.__fmap__(lambda end: (tok, end)))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ended)  #189 (line in Coconut source)


_invalid: Parsec[Token] = anySingle.__fmap__(InvalidToken)  #193 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #193 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def _token(d: Dialect) -> Parsec[Token]:  #196 (line in Coconut source)
    return _coconut_tail_call_of(hidden)(  #197 (line in Coconut source)
        choice([  #198 (line in Coconut source)
            _string(d),  #199 (line in Coconut source)
            _identifier(d),  #200 (line in Coconut source)
            _line_comment,  #201 (line in Coconut source)
            _block_comment,  #202 (line in Coconut source)
            _number(d),  #203 (line in Coconut source)
            *([_positional,] if d.diPositionalArg else []),  #204 (line in Coconut source)
            _fail_on("*/", "comment end without comment start"),  #205 (line in Coconut source)
            _prefixed(d),  #206 (line in Coconut source)
            _symbol(d).__fmap__(Symbol),  #207 (line in Coconut source)
            _white_space]))  #208 (line in Coconut source)


# What lexers are made from:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token)  #196 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def _matched(p: Parsec[T.Any]) -> Parsec[str]:  #216 (line in Coconut source)
    """The text that p matches."""  #217 (line in Coconut source)
    return _coconut_tail_call_of(match_(p).__fmap__)(_coconut.operator.itemgetter((0)))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matched)  #216 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def _maybe(p: Parsec[T.Any]) -> Parsec[T.Any]:  #221 (line in Coconut source)
    return _coconut_tail_call_of(hidden)(optional(p))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe)  #221 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def _fail_on(text: str, message: str) -> Parsec[T.Any]:  #225 (line in Coconut source)
    """Fails, at the start of text, if that's what's next."""  #226 (line in Coconut source)
    return _coconut_tail_call_of(getOffset.__bind__)(  #227 (line in Coconut source)
        lambda start: (_coconut_op_U2a_U3e)(hidden(chunk(text)), region(  #228 (line in Coconut source)
            _coconut_partial(setErrorOffset, start), fancyFailure([ErrorFail(message),]))))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail_on)  #225 (line in Coconut source)


def _is_digit(c: str) -> bool:  #234 (line in Coconut source)
    return "0" <= c <= "9"  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_digit)  #234 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def _in_identifier(c: str) -> bool:  #237 (line in Coconut source)
    if TYPE_CHECKING:  #237 (line in Coconut source)
        return c == "_" or c.isalnum()  #237 (line in Coconut source)
    else:  #237 (line in Coconut source)
        _coconut_tail_operand_0 = c == "_"  #237 (line in Coconut source)
        if _coconut_tail_operand_0:  #237 (line in Coconut source)
            return _coconut_tail_operand_0  #237 (line in Coconut source)
        return _coconut_tail_call_of(c.isalnum)()  #237 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_identifier)  #237 (line in Coconut source)


def _made(con: _coconut.typing.Callable[..., Token], *args: T.Any) -> (_coconut.typing.Callable[[str], Token]):  #240 (line in Coconut source)
    return _coconut_partial(con, *args)  #240 (line in Coconut source)


# Strings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_made)  #240 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def _string(d: Dialect) -> Parsec[Token]:  #246 (line in Coconut source)
    return _coconut_tail_call_of(choice)([  #247 (line in Coconut source)
        *([_dollar_string,] if d.diDollarString else []),  #248 (line in Coconut source)
        *([_quoted_string(("e'", "E'"), _with_backslashes),] if d.diEString else []),  #249 (line in Coconut source)
        _quoted_string(_PREFIXES, _without_backslashes),  #250 (line in Coconut source)
        ((_coconut_op_U2a_U3e)(_quote, _without_backslashes)).__fmap__(_made(SqlString, "'", "'"))])  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_string)  #246 (line in Coconut source)


_PREFIXES: _coconut.typing.Sequence[str] = (*(c + "'" for c in "nNbBxX"), "u&'", "U&'")  #255 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #255 (line in Coconut source)

_quote: Parsec[str] = label("'", chunk("'"))  #257 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #257 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def _quoted_string(starts: _coconut.typing.Sequence[str], rest: Parsec[str]) -> Parsec[Token]:  #260 (line in Coconut source)
    return _coconut_tail_call_of(try_(choice(map(chunk, starts))).__bind__)(  #261 (line in Coconut source)
        lambda start: rest.__fmap__(_made(SqlString, start, "'")))  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quoted_string)  #260 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def _until_quote(special: str) -> Parsec[str]:  #266 (line in Coconut source)
    """A string after its first quote: special has the characters that aren't on their own part of it."""  #267 (line in Coconut source)
    escaped = (_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(hidden(chunk("''")), hidden(chunk("\\'"))), hidden(chunk("\\")))  #268 (line in Coconut source)
    more: Parsec[T.Any] = (_coconut_op_U2a_U3e)(takeWhileP(nothing, lambda c: c not in special), option(  #269 (line in Coconut source)
        None, (_coconut_op_U2a_U3e)(escaped, lazy(lambda: more))))  #270 (line in Coconut source)
    return _coconut_tail_call_of(label)("'", (_coconut_op_U3c_U2a)(_matched(more), _quote))  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_until_quote)  #266 (line in Coconut source)


_with_backslashes: Parsec[str] = _until_quote("'\\")  #275 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #275 (line in Coconut source)
_without_backslashes: Parsec[str] = _until_quote("'")  #276 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #276 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def _dollar_rest(delimiter: str) -> Parsec[Token]:  #279 (line in Coconut source)
    """A string in dollar signs, after its first delimiter."""  #280 (line in Coconut source)
    ended = chunk(delimiter)  #281 (line in Coconut source)
    more: Parsec[T.Any] = label(  #282 (line in Coconut source)
        delimiter, (_coconut_op_U2a_U3e)(  #283 (line in Coconut source)
        takeWhileP(nothing, lambda c: c != "$"), label(  #284 (line in Coconut source)
            delimiter, (_coconut_op_U3c_U7c_U3e)(  #285 (line in Coconut source)
            lookAhead(ended), ((_coconut_op_U2a_U3e)(chunk("$"), lazy(lambda: more)))))))  #286 (line in Coconut source)
    return _coconut_tail_call_of(((_coconut_op_U3c_U2a)(_matched(more), ended)).__fmap__)(_made(SqlString, delimiter, delimiter))  #289 (line in Coconut source)


# Names:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dollar_rest)  #279 (line in Coconut source)


_first_letter: Parsec[str] = satisfy(lambda c: c == "_" or c.isalpha())  #295 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #295 (line in Coconut source)

_name: Parsec[str] = label(  #297 (line in Coconut source)
    "identifier", _matched((_coconut_op_U2a_U3e)(_first_letter, takeWhileP(nothing, _in_identifier))))  #298 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #297 (line in Coconut source)

_dollar_string: Parsec[Token] = (  #301 (line in Coconut source)
    _matched(try_((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(chunk("$"), _maybe(_name)), chunk("$")))).__bind__(_dollar_rest))  #302 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #301 (line in Coconut source)

_EMPTY = "empty identifier"  #305 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def _until_double_quote() -> Parsec[str]:  #308 (line in Coconut source)
    """A name in double quotes, any of which are doubled inside it."""  #309 (line in Coconut source)
    more: Parsec[T.Any] = label(  #310 (line in Coconut source)
        '"', (_coconut_op_U2a_U3e)(  #311 (line in Coconut source)
        takeWhileP(nothing, lambda c: c != '"'), _maybe((_coconut_op_U2a_U3e)(chunk('""'), lazy(lambda: more)))))  #312 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2a_U3e))(chunk('"'), ((_coconut_op_U3c_U7c_U3e)(_fail_on('"', _EMPTY), ((_coconut_op_U3c_U2a)(_matched(more), chunk('"'))))))  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_until_double_quote)  #308 (line in Coconut source)


_double_quoted: Parsec[str] = _until_double_quote()  #317 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #317 (line in Coconut source)

_backquoted: Parsec[Token] = ((_coconut_op_U2a_U3e)(  #319 (line in Coconut source)
    chunk("`"), ((_coconut_op_U3c_U7c_U3e)(  #320 (line in Coconut source)
        _fail_on("`", _EMPTY), ((_coconut_op_U3c_U2a)(  #321 (line in Coconut source)
        takeWhile1P(nothing, lambda c: c != "`"), chunk("`"))))))  #322 (line in Coconut source)
    ).__fmap__(_made(Identifier, Just(("`", "`"))))  #324 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #319 (line in Coconut source)

_bracketed: Parsec[Token] = ((_coconut_op_U2a_U3e)(  #326 (line in Coconut source)
    chunk("["), ((_coconut_op_U3c_U7c_U3e)(  #327 (line in Coconut source)
        _fail_on("]", _EMPTY), ((_coconut_op_U3c_U2a)(  #328 (line in Coconut source)
            takeWhileP(nothing, lambda c: c not in "[]"), ((_coconut_op_U3c_U7c_U3e)(  #330 (line in Coconut source)
            chunk("]"), _fail_on("[", "unexpected ["))))))))  #331 (line in Coconut source)
    ).__fmap__(_made(Identifier, Just(("[", "]"))))  #334 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #326 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def _identifier(d: Dialect) -> Parsec[Token]:  #337 (line in Coconut source)
    return _coconut_tail_call_of(choice)([  #338 (line in Coconut source)
        _double_quoted.__fmap__(_made(Identifier, Just(('"', '"')))),  #339 (line in Coconut source)
        try_((_coconut_op_U3c_U7c_U3e)(chunk("u&"), chunk("U&"))).__bind__(  #340 (line in Coconut source)
            lambda start: _double_quoted.__fmap__(  #341 (line in Coconut source)
                _made(Identifier, Just((start + '"', '"'))))),  #342 (line in Coconut source)
        _name.__fmap__(_made(Identifier, nothing)),  #345 (line in Coconut source)
        *([_backquoted,] if d.diBackquotedIden else []),  #346 (line in Coconut source)
        *([_bracketed,] if d.diSquareBracketQuotedIden else [])])  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_identifier)  #337 (line in Coconut source)


@_coconut_tco  #351 (line in Coconut source)
def _prefixed(d: Dialect) -> Parsec[Token]:  #351 (line in Coconut source)
    return _coconut_tail_call_of(try_)(  #352 (line in Coconut source)
        choice([(_coconut_op_U2a_U3e)(  #353 (line in Coconut source)
            chunk(c), _name.__fmap__(_made(PrefixedVariable, c)))  #354 (line in Coconut source)
            for c, allowed in (  #355 (line in Coconut source)
                (":", True),  #356 (line in Coconut source)
                ("@", d.diAtIdentifier),  #357 (line in Coconut source)
                ("#", d.diHashIdentifier))  #358 (line in Coconut source)
            if allowed]))  #360 (line in Coconut source)


# Comments and spaces:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prefixed)  #351 (line in Coconut source)


_line_comment: Parsec[Token] = _matched((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(  #368 (line in Coconut source)
    hidden(chunk("--")),  #369 (line in Coconut source)
    takeWhileP(nothing, lambda c: c != "\n")),  #370 (line in Coconut source)
    _maybe(chunk("\n")))  #371 (line in Coconut source)
    ).__fmap__(LineComment)  #372 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #368 (line in Coconut source)


@_coconut_tco  #375 (line in Coconut source)
def _comment_part(p: Parsec[T.Any]) -> Parsec[T.Any]:  #375 (line in Coconut source)
    return _coconut_tail_call_of(label)("*/", p)  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comment_part)  #375 (line in Coconut source)


_nested: Parsec[T.Any] = (_coconut_op_U2a_U3e)(chunk("/*"), lazy(lambda: _more_comment))  #378 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #378 (line in Coconut source)

_more_comment: Parsec[T.Any] = _comment_part((_coconut_op_U2a_U3e)(  #380 (line in Coconut source)
    _comment_part(takeWhileP(nothing, lambda c: c not in "*/")), choice([  #381 (line in Coconut source)
        _comment_part(chunk("*/")), (_coconut_op_U2a_U3e)(  #382 (line in Coconut source)
        _comment_part(_nested), lazy(lambda: _more_comment)), (_coconut_op_U2a_U3e)(  #383 (line in Coconut source)
        _comment_part((_coconut_op_U3c_U7c_U3e)(chunk("*"), chunk("/"))), lazy(lambda: _more_comment))])))  #384 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #380 (line in Coconut source)

_block_comment: Parsec[Token] = _matched(_nested).__fmap__(BlockComment)  #388 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #388 (line in Coconut source)

_white_space: Parsec[Token] = takeWhile1P(nothing, str.isspace).__fmap__(Whitespace)  #390 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #390 (line in Coconut source)


# Numbers:


_digits: Parsec[str] = label("digits", takeWhile1P(nothing, _is_digit))  #396 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #396 (line in Coconut source)

_positional: Parsec[Token] = try_((_coconut_op_U2a_U3e)(chunk("$"), _digits.__fmap__(int))).__fmap__(  #398 (line in Coconut source)
    PositionalArg)  #399 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #398 (line in Coconut source)


@_coconut_tco  #403 (line in Coconut source)
def _number(d: Dialect) -> Parsec[Token]:  #403 (line in Coconut source)
    dot = (_coconut_op_U3c_U2a)(chunk("."), notFollowedBy(chunk(".")))  #404 (line in Coconut source)
    # (1..2 is a range in PostgreSQL)
    point = try_(dot) if d.diPostgresSymbols else dot  #406 (line in Coconut source)
    alone = notFollowedBy(oneOf("eE."))  #407 (line in Coconut source)
    exponent = (_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(oneOf("eE"), optional(oneOf("-+"))), _digits)  #408 (line in Coconut source)
    return _coconut_tail_call_of(_matched(  #409 (line in Coconut source)
        (_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(((_coconut_op_U3c_U7c_U3e)(((_coconut_op_U2a_U3e)(  #410 (line in Coconut source)
            _digits, _maybe((_coconut_op_U2a_U3e)(point, _maybe(_digits))))),  #411 (line in Coconut source)
            try_((_coconut_op_U2a_U3e)(point, _digits)))),  #412 (line in Coconut source)
        _maybe(exponent)), ((_coconut_op_U3c_U7c_U3e)(  #414 (line in Coconut source)
            lookAhead(hidden(chunk(".."))), alone) if d.diPostgresSymbols else alone))  #416 (line in Coconut source)
        ).__fmap__)(SqlNumber)  #418 (line in Coconut source)


# Symbols:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #403 (line in Coconut source)


@_coconut_tco  #424 (line in Coconut source)
def _symbol(d: Dialect) -> Parsec[str]:  #424 (line in Coconut source)
    return _coconut_tail_call_of(choice)([  #425 (line in Coconut source)
        takeWhile1P(nothing, (_coconut_complex_partial(_coconut.operator.eq, {1: "."}, 2, ()))),  #426 (line in Coconut source)
        *(_POSTGRES_COLONS if d.diPostgresSymbols else ()),  #427 (line in Coconut source)
        *map(  #428 (line in Coconut source)
            chunk,  #429 (line in Coconut source)
            ",;():?" if d.diSqlServerSymbols  #430 (line in Coconut source)
            else "[],;()" if d.diPostgresSymbols  #431 (line in Coconut source)
            else "[],;():?"),  #432 (line in Coconut source)
        *(map(chunk, "{}") if d.diOdbc else ()),  #434 (line in Coconut source)
        *(_POSTGRES_OPERATORS if d.diPostgresSymbols else _ANSI_OPERATORS)])  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_symbol)  #424 (line in Coconut source)


_not_colon: Parsec[T.Any] = notFollowedBy(chunk(":"))  #439 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #439 (line in Coconut source)

_POSTGRES_COLONS: _coconut.typing.Sequence[Parsec[str]] = (  #441 (line in Coconut source)
    chunk(":="),  #442 (line in Coconut source)
    try_((_coconut_op_U3c_U2a)(chunk("::"), _not_colon)),  #443 (line in Coconut source)
    try_((_coconut_op_U3c_U2a)(chunk(":"), _not_colon)))  #444 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #441 (line in Coconut source)

_ANSI_OPERATORS: _coconut.typing.Sequence[Parsec[str]] = (  #447 (line in Coconut source)
    *map(chunk, (">=", "<=", "!=", "<>")),  #448 (line in Coconut source)
    *map(chunk, "+-^*/%~&<>="), (_coconut_op_U2a_U3e)(  #449 (line in Coconut source)
    chunk("|"), ((_coconut_op_U3c_U7c_U3e)(((_coconut_op_U3c_U2a)(  #450 (line in Coconut source)
        chunk("|"), notFollowedBy(chunk("|")))).__fmap__(const("||")), pure("|")))))  #451 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #447 (line in Coconut source)

# PostgreSQL's operators can be any of these characters, as long as there's no
# comment in them, and they only end in + or - if they have some of the others:

_IN_OPERATORS = "+-*/<>=~!@#%^&|`?"  #458 (line in Coconut source)
_UNUSUAL = "~!@#%^&|`?"  #459 (line in Coconut source)


@_coconut_tco  #462 (line in Coconut source)
def _but_not_before(c: str, after: str) -> Parsec[str]:  #462 (line in Coconut source)
    return _coconut_tail_call_of(try_)((_coconut_op_U3c_U2a)(chunk(c), notFollowedBy(chunk(after))))  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_but_not_before)  #462 (line in Coconut source)


_not_a_comment: Parsec[str] = ((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(  #466 (line in Coconut source)
    _but_not_before("/", "*"),  #467 (line in Coconut source)
    _but_not_before("-", "-")),  #468 (line in Coconut source)
    _but_not_before("*", "/")))  #469 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #466 (line in Coconut source)

_operator_rest: Parsec[T.Any] = many((_coconut_op_U3c_U7c_U3e)(  #472 (line in Coconut source)
    oneOf([c for c in _IN_OPERATORS if c not in "-/*"]), _not_a_comment))  #473 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #472 (line in Coconut source)

_usual_operator: Parsec[T.Any] = choice([(_coconut_op_U2a_U3e)(  #476 (line in Coconut source)
    oneOf(_UNUSUAL), _operator_rest), (_coconut_op_U2a_U3e)(  #477 (line in Coconut source)
    choice([  #478 (line in Coconut source)
        try_((_coconut_op_U3c_U2a)(chunk("+"), lookAhead(oneOf(_IN_OPERATORS)))),  #479 (line in Coconut source)
        try_((_coconut_op_U3c_U2a)((_coconut_op_U3c_U2a)(chunk("-"), notFollowedBy(chunk("-"))), lookAhead(oneOf(_IN_OPERATORS)))),  #480 (line in Coconut source)
        _but_not_before("/", "*"),  #481 (line in Coconut source)
        _but_not_before("*", "/"),  #482 (line in Coconut source)
        oneOf("<>=")]),  #483 (line in Coconut source)
    option(None, lazy(lambda: _usual_operator)))])  #485 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #476 (line in Coconut source)

_POSTGRES_OPERATORS: _coconut.typing.Sequence[Parsec[str]] = (  #488 (line in Coconut source)
    try_((_coconut_op_U3c_U2a)(oneOf("+-"), notFollowedBy(oneOf(_IN_OPERATORS)))),  #489 (line in Coconut source)
    _matched(_usual_operator))  #490 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #488 (line in Coconut source)


# Showing tokens:


if TYPE_CHECKING:  #497 (line in Coconut source)
    def prettyToken(dialect: Dialect, tok: Token) -> str:  #497 (line in Coconut source)
        """
    prettyToken :: Dialect -> Token -> Text
    """  #497 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #502 (line in Coconut source)
        if _coconut.isinstance(tok, Identifier) and _coconut.isinstance(tok.quotes, Just) and _coconut.bool():  #502 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(tok.quotes))[0]  #502 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #502 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #502 (line in Coconut source)
            _coconut_case_start_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #502 (line in Coconut source)
            _coconut_case_end_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #502 (line in Coconut source)
            _coconut_case_text_0 = tok.text  #502 (line in Coconut source)
            return _coconut_case_start_0 + _coconut_case_text_0 + _coconut_case_end_0  #502 (line in Coconut source)
        if _coconut.isinstance(tok, PrefixedVariable):  #503 (line in Coconut source)
            prefix = tok.prefix  #503 (line in Coconut source)
            _coconut_case_text_1 = tok.text  #503 (line in Coconut source)
            return prefix + _coconut_case_text_1  #503 (line in Coconut source)
        if _coconut.isinstance(tok, PositionalArg):  #504 (line in Coconut source)
            n = tok.n  #504 (line in Coconut source)
            return f"${n}"  #504 (line in Coconut source)
        if _coconut.isinstance(tok, SqlString):  #505 (line in Coconut source)
            _coconut_case_start_1 = tok.start  #505 (line in Coconut source)
            _coconut_case_end_1 = tok.end  #505 (line in Coconut source)
            _coconut_case_text_2 = tok.text  #505 (line in Coconut source)
            return _coconut_case_start_1 + _coconut_case_text_2 + _coconut_case_end_1  #505 (line in Coconut source)
        return tok.text  # type: ignore  #506 (line in Coconut source)


else:  #497 (line in Coconut source)
    @_coconut_match_params('1 dialect, tok', {"dialect": 'Dialect', "tok": 'Token', "return": 'str'})  #497 (line in Coconut source)
    def prettyToken(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #497 (line in Coconut source)
        """
    prettyToken :: Dialect -> Token -> Text
    """  #497 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #497 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #497 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #497 (line in Coconut source)
        if not _coconut_match_check_0:  #502 (line in Coconut source)
            if _coconut_match_args_len == 2:  #502 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #502 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Identifier):  #502 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, Identifier, 'Identifier', 2)  #502 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #502 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[0]  #502 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_1[1]  #502 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #502 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #502 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #502 (line in Coconut source)
                                _coconut_match_temp_4 = _coconut_match_temp_3[0]  #502 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2):  #502 (line in Coconut source)
                                    _coconut_match_set_name_start = _coconut_match_temp_4[0]  #502 (line in Coconut source)
                                    _coconut_match_set_name_end = _coconut_match_temp_4[1]  #502 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #502 (line in Coconut source)
                                        _coconut_match_check_0 = True  #502 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #502 (line in Coconut source)
                                _coconut_match_check_0 = None  #502 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_2, Just, 'Just', 1, ())  #502 (line in Coconut source)
            if _coconut_match_check_0:  #502 (line in Coconut source)
                start = _coconut_match_set_name_start  #502 (line in Coconut source)
                end = _coconut_match_set_name_end  #502 (line in Coconut source)
                text = _coconut_match_set_name_text  #502 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #502 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, Identifier(Just((start, end)), text))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #502 (line in Coconut source)

                return start + text + end  #502 (line in Coconut source)

        if not _coconut_match_check_0:  #503 (line in Coconut source)
            if _coconut_match_args_len == 2:  #503 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #503 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, PrefixedVariable):  #503 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_5, PrefixedVariable, 'PrefixedVariable', 2)  #503 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #503 (line in Coconut source)
                        _coconut_match_set_name_prefix = _coconut_match_temp_6[0]  #503 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_6[1]  #503 (line in Coconut source)
                        if not _coconut_match_kwargs:  #503 (line in Coconut source)
                            _coconut_match_check_0 = True  #503 (line in Coconut source)
            if _coconut_match_check_0:  #503 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #503 (line in Coconut source)
                text = _coconut_match_set_name_text  #503 (line in Coconut source)

                return prefix + text  #503 (line in Coconut source)

        if not _coconut_match_check_0:  #504 (line in Coconut source)
            if _coconut_match_args_len == 2:  #504 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #504 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, PositionalArg):  #504 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_7, PositionalArg, 'PositionalArg', 1)  #504 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #504 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_8[0]  #504 (line in Coconut source)
                        if not _coconut_match_kwargs:  #504 (line in Coconut source)
                            _coconut_match_check_0 = True  #504 (line in Coconut source)
            if _coconut_match_check_0:  #504 (line in Coconut source)
                n = _coconut_match_set_name_n  #504 (line in Coconut source)

                return f"${n}"  #504 (line in Coconut source)

        if not _coconut_match_check_0:  #505 (line in Coconut source)
            if _coconut_match_args_len == 2:  #505 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #505 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, SqlString):  #505 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_9, SqlString, 'SqlString', 3)  #505 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #505 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_10[0]  #505 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_10[1]  #505 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_10[2]  #505 (line in Coconut source)
                        if not _coconut_match_kwargs:  #505 (line in Coconut source)
                            _coconut_match_check_0 = True  #505 (line in Coconut source)
            if _coconut_match_check_0:  #505 (line in Coconut source)
                start = _coconut_match_set_name_start  #505 (line in Coconut source)
                end = _coconut_match_set_name_end  #505 (line in Coconut source)
                text = _coconut_match_set_name_text  #505 (line in Coconut source)

                return start + text + end  #505 (line in Coconut source)

        if not _coconut_match_check_0:  # type: ignore  #506 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tok" in _coconut_match_kwargs)):  # type: ignore  #506 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tok")  # type: ignore  #506 (line in Coconut source)
                _coconut_match_set_name_tok = _coconut_match_temp_11  # type: ignore  #506 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #506 (line in Coconut source)
                    _coconut_match_check_0 = True  # type: ignore  #506 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #506 (line in Coconut source)
                tok = _coconut_match_set_name_tok  # type: ignore  #506 (line in Coconut source)

                return tok.text  # type: ignore  #506 (line in Coconut source)



        if not _coconut_match_check_0:  #497 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def prettyToken', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #497 (line in Coconut source)




def prettyTokens(dialect: Dialect, toks: _coconut.typing.Iterable[Token]) -> str:  #509 (line in Coconut source)
    """
    prettyTokens :: Dialect -> [Token] -> Text
    """  #512 (line in Coconut source)
    return "".join(_coconut.map(_coconut_partial(prettyToken, dialect), toks))  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyTokens)  #509 (line in Coconut source)


def tokenListWillPrintAndLex(dialect: Dialect, toks: _coconut.typing.Sequence[Token]) -> bool:  #516 (line in Coconut source)
    """
    tokenListWillPrintAndLex :: Dialect -> [Token] -> Bool
    -- whether lexing what prettyTokens gives makes the same tokens again: two
    --  names next to each other, for one, would become a single one
    """  #521 (line in Coconut source)
    return all((_stay_apart(dialect, x, y) for x, y in windowsof(2, toks)))  #522 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tokenListWillPrintAndLex)  #516 (line in Coconut source)


_JOINED = _coconut.frozenset([("<", ">"),  #525 (line in Coconut source)
    ("<", "="),  #527 (line in Coconut source)
    (">", "="),  #528 (line in Coconut source)
    ("!", "="),  #529 (line in Coconut source)
    ("|", "|"),  #530 (line in Coconut source)
    ("||", "|"),  #531 (line in Coconut source)
    ("|", "||"),  #532 (line in Coconut source)
    ("||", "||"),  #533 (line in Coconut source)
    ("<", ">="),])  #534 (line in Coconut source)


def _stay_apart(d: Dialect, x: Token, y: Token) -> bool:  #538 (line in Coconut source)
    last = prettyToken(d, x)[-1:]  #539 (line in Coconut source)
    first = prettyToken(d, y)[:1]  #540 (line in Coconut source)
    if last + first in ("--", "/*", "*/", "::"):  #541 (line in Coconut source)
        return False  #542 (line in Coconut source)
    _coconut_case_match_to_0 = (x, y)  #543 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #544 (line in Coconut source)
    if not TYPE_CHECKING:  #544 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #544 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #544 (line in Coconut source)
        if TYPE_CHECKING:  #544 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #544 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #544 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #544 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_case_match_to_0[0]  #544 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_12, Symbol):  #544 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, Symbol, 'Symbol', 1)  #544 (line in Coconut source)
                if (_coconut_match_temp_13 is not None) and (_coconut_match_temp_13[0] == ":"):  #544 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #544 (line in Coconut source)
        if _coconut_case_match_check_0 and not (first and (  #544 (line in Coconut source)
            _in_identifier(first) or first in ":=")):  #545 (line in Coconut source)
            _coconut_case_match_check_0 = False  #544 (line in Coconut source)
            if not TYPE_CHECKING:  #544 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #544 (line in Coconut source)

        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #544 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Symbol(":"), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #544 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #544 (line in Coconut source)
        if TYPE_CHECKING:  #544 (line in Coconut source)
            assert first and (  #544 (line in Coconut source)
                _in_identifier(first) or first in ":=")  #545 (line in Coconut source)
        return False  #544 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #547 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #547 (line in Coconut source)
            if TYPE_CHECKING:  #547 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #547 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #547 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #547 (line in Coconut source)
                _coconut_match_set_name_b = _coconut.unmatched  #547 (line in Coconut source)
                a = _coconut.unmatched  #547 (line in Coconut source)
                b = _coconut.unmatched  #547 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #547 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_case_match_to_0[0]  #547 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_case_match_to_0[1]  #547 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_14, Symbol)) and (_coconut.isinstance(_coconut_match_temp_15, Symbol)):  #547 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_data_fields(_coconut_match_temp_14, Symbol, 'Symbol', 1)  #547 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_15, Symbol, 'Symbol', 1)  #547 (line in Coconut source)
                    if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_17 is not None):  #547 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_16[0]  #547 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_17[0]  #547 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #547 (line in Coconut source)
            if _coconut_case_match_check_0:  #547 (line in Coconut source)
                a = _coconut_match_set_name_a  #547 (line in Coconut source)
                b = _coconut_match_set_name_b  #547 (line in Coconut source)
            if _coconut_case_match_check_0 and not (d.diPostgresSymbols and (  #547 (line in Coconut source)
                b not in ("+", "-") or any((c in _UNUSUAL for c in a)))):  #548 (line in Coconut source)
                _coconut_case_match_check_0 = False  #547 (line in Coconut source)
                if not TYPE_CHECKING:  #547 (line in Coconut source)
                    _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #547 (line in Coconut source)

            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #547 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Symbol(a), Symbol(b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #547 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #547 (line in Coconut source)
            if TYPE_CHECKING:  #547 (line in Coconut source)
                assert d.diPostgresSymbols and (  #547 (line in Coconut source)
                    b not in ("+", "-") or any((c in _UNUSUAL for c in a)))  #548 (line in Coconut source)
            return False  #547 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #550 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #550 (line in Coconut source)
            if TYPE_CHECKING:  #550 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #550 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #550 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #550 (line in Coconut source)
                _coconut_match_set_name_b = _coconut.unmatched  #550 (line in Coconut source)
                a = _coconut.unmatched  #550 (line in Coconut source)
                b = _coconut.unmatched  #550 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #550 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_case_match_to_0[0]  #550 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_case_match_to_0[1]  #550 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_18, Symbol)) and (_coconut.isinstance(_coconut_match_temp_19, Symbol)):  #550 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_data_fields(_coconut_match_temp_18, Symbol, 'Symbol', 1)  #550 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_match_temp_19, Symbol, 'Symbol', 1)  #550 (line in Coconut source)
                    if (_coconut_match_temp_20 is not None) and (_coconut_match_temp_21 is not None):  #550 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_20[0]  #550 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_21[0]  #550 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #550 (line in Coconut source)
            if _coconut_case_match_check_0:  #550 (line in Coconut source)
                a = _coconut_match_set_name_a  #550 (line in Coconut source)
                b = _coconut_match_set_name_b  #550 (line in Coconut source)
            if _coconut_case_match_check_0 and not ((a, b) in _JOINED):  #550 (line in Coconut source)
                _coconut_case_match_check_0 = False  #550 (line in Coconut source)
                if not TYPE_CHECKING:  #550 (line in Coconut source)
                    _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #550 (line in Coconut source)

            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #550 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Symbol(a), Symbol(b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #550 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #550 (line in Coconut source)
            if TYPE_CHECKING:  #550 (line in Coconut source)
                assert (a, b) in _JOINED  #550 (line in Coconut source)
            return False  #550 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #551 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #551 (line in Coconut source)
            if TYPE_CHECKING:  #551 (line in Coconut source)
                a = b = _coconut_sentinel  #551 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #551 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #551 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #551 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_case_match_to_0[0]  #551 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Symbol):  #551 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_22, Symbol, 'Symbol', 1)  #551 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #551 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #551 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #551 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Symbol(_), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #551 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #551 (line in Coconut source)
            return first != "."  #551 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #552 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #552 (line in Coconut source)
            if TYPE_CHECKING:  #552 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #552 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_0[0], Symbol)  #552 (line in Coconut source)
                _coconut_case_match_to_0 = (_coconut_case_match_to_0[0], _coconut_case_match_to_0[1])  #552 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #552 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #552 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_case_match_to_0[0]  #552 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_case_match_to_0[1]  #552 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_24, Whitespace)) and (_coconut.isinstance(_coconut_match_temp_25, Whitespace)):  #552 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_match_temp_24, Whitespace, 'Whitespace', 1)  #552 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_data_fields(_coconut_match_temp_25, Whitespace, 'Whitespace', 1)  #552 (line in Coconut source)
                    if (_coconut_match_temp_26 is not None) and (_coconut_match_temp_27 is not None):  #552 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #552 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #552 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Whitespace(_), Whitespace(_))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #552 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #552 (line in Coconut source)
            return False  #552 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #553 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #553 (line in Coconut source)
            if TYPE_CHECKING:  #553 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #553 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_0[0], Symbol)  #553 (line in Coconut source)
                _coconut_case_match_to_0 = (_coconut_case_match_to_0[0], _coconut_case_match_to_0[1])  #553 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #553 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #553 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_case_match_to_0[0]  #553 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, LineComment):  #553 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_data_fields(_coconut_match_temp_28, LineComment, 'LineComment', 1)  #553 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #553 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #553 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #553 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (LineComment(_), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #553 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #553 (line in Coconut source)
            return last == "\n"  #553 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #554 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #554 (line in Coconut source)
            if TYPE_CHECKING:  #554 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #554 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_0[0], (Symbol, LineComment))  #554 (line in Coconut source)
                _coconut_case_match_to_0 = (_coconut_case_match_to_0[0], _coconut_case_match_to_0[1])  #554 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #554 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #554 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_case_match_to_0[0]  #554 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Identifier):  #554 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_match_temp_30, Identifier, 'Identifier', 2)  #554 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #554 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_temp_31[0]  #554 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_32, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #554 (line in Coconut source)
                            _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #554 (line in Coconut source)
                            if _coconut_match_temp_33 is not None:  #554 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #554 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #554 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Identifier(Nothing(), _), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #554 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #554 (line in Coconut source)
            return not (first and _in_identifier(first))  #554 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #555 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #555 (line in Coconut source)
            if TYPE_CHECKING:  #555 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #555 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_0[0], (Symbol, LineComment))  #555 (line in Coconut source)
                _coconut_case_match_to_0 = (_coconut_case_match_to_0[0], _coconut_case_match_to_0[1])  #555 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #555 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #555 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_case_match_to_0[0]  #555 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Identifier):  #555 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_data_fields(_coconut_match_temp_34, Identifier, 'Identifier', 2)  #555 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #555 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_temp_35[0]  #555 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_36, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #555 (line in Coconut source)
                            _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, Just, 'Just', 1)  # type: _coconut_matched_fields  #555 (line in Coconut source)
                            if _coconut_match_temp_37 is not None:  #555 (line in Coconut source)
                                _coconut_match_temp_38 = _coconut_match_temp_37[0]  #555 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_38, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_38) == 2) and (_coconut_match_temp_38[1] == '"'):  #555 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #555 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #555 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Identifier(Just((_, \'"\')), _), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #555 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #555 (line in Coconut source)
            return first != '"'  #555 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #556 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #556 (line in Coconut source)
            if TYPE_CHECKING:  #556 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #556 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_0[0], (Symbol, LineComment))  #556 (line in Coconut source)
                _coconut_case_match_to_0 = (_coconut_case_match_to_0[0], _coconut_case_match_to_0[1])  #556 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #556 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #556 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_case_match_to_0[0]  #556 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, PrefixedVariable):  #556 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_data_fields(_coconut_match_temp_39, PrefixedVariable, 'PrefixedVariable', 2)  #556 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #556 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #556 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #556 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (PrefixedVariable(_, _), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #556 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #556 (line in Coconut source)
            return not (first and _in_identifier(first))  #556 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #557 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #557 (line in Coconut source)
            if TYPE_CHECKING:  #557 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #557 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_0[0], (Symbol, LineComment, PrefixedVariable))  #557 (line in Coconut source)
                _coconut_case_match_to_0 = (_coconut_case_match_to_0[0], _coconut_case_match_to_0[1])  #557 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #557 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #557 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_case_match_to_0[0]  #557 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, PositionalArg):  #557 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_data_fields(_coconut_match_temp_41, PositionalArg, 'PositionalArg', 1)  #557 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #557 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #557 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #557 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (PositionalArg(_), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #557 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #557 (line in Coconut source)
            return not (first and _is_digit(first))  #557 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #558 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #558 (line in Coconut source)
            if TYPE_CHECKING:  #558 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #558 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_0[0], (Symbol, LineComment, PrefixedVariable, PositionalArg))  #558 (line in Coconut source)
                _coconut_case_match_to_0 = (_coconut_case_match_to_0[0], _coconut_case_match_to_0[1])  #558 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #558 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #558 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_case_match_to_0[0]  #558 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, SqlString):  #558 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_data_fields(_coconut_match_temp_43, SqlString, 'SqlString', 3)  #558 (line in Coconut source)
                    if (_coconut_match_temp_44 is not None) and (_coconut_match_temp_44[1] == "'"):  #558 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #558 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #558 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (SqlString(_, "\'", _), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #558 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #558 (line in Coconut source)
            return first != "'"  #558 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #559 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #559 (line in Coconut source)
            if TYPE_CHECKING:  #559 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #559 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_0[0], (Symbol, LineComment, PrefixedVariable, PositionalArg))  #559 (line in Coconut source)
                _coconut_case_match_to_0 = (_coconut_case_match_to_0[0], _coconut_case_match_to_0[1])  #559 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #559 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #559 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_case_match_to_0[0]  #559 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_case_match_to_0[1]  #559 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_45, SqlNumber)) and (_coconut.isinstance(_coconut_match_temp_46, SqlNumber)):  #559 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_data_fields(_coconut_match_temp_45, SqlNumber, 'SqlNumber', 1)  #559 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_data_fields(_coconut_match_temp_46, SqlNumber, 'SqlNumber', 1)  #559 (line in Coconut source)
                    if (_coconut_match_temp_47 is not None) and (_coconut_match_temp_48 is not None):  #559 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #559 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #559 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (SqlNumber(_), SqlNumber(_))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #559 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #559 (line in Coconut source)
            return False  #559 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #560 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #560 (line in Coconut source)
            if TYPE_CHECKING:  #560 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #560 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_0[0], (Symbol, LineComment, PrefixedVariable, PositionalArg))  #560 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_0[1], SqlNumber)  #560 (line in Coconut source)
                _coconut_case_match_to_0 = (_coconut_case_match_to_0[0], _coconut_case_match_to_0[1])  #560 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #560 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #560 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_case_match_to_0[0]  #560 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, SqlNumber):  #560 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_data_fields(_coconut_match_temp_49, SqlNumber, 'SqlNumber', 1)  #560 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #560 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #560 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #560 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (SqlNumber(_), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #560 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #560 (line in Coconut source)
            return first not in (".", "e", "E")  #560 (line in Coconut source)
    return True  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stay_apart)  #538 (line in Coconut source)


__all__ = [  #564 (line in Coconut source)
    "Token",  #565 (line in Coconut source)
    "Symbol",  #566 (line in Coconut source)
    "Identifier",  #567 (line in Coconut source)
    "PrefixedVariable",  #568 (line in Coconut source)
    "PositionalArg",  #569 (line in Coconut source)
    "SqlString",  #570 (line in Coconut source)
    "SqlNumber",  #571 (line in Coconut source)
    "Whitespace",  #572 (line in Coconut source)
    "LineComment",  #573 (line in Coconut source)
    "BlockComment",  #574 (line in Coconut source)
    "InvalidToken",  #575 (line in Coconut source)
    "WithPos",  #576 (line in Coconut source)
    "SQLStream",  #577 (line in Coconut source)
    "ParseError",  #578 (line in Coconut source)
    "lexSQL",  #579 (line in Coconut source)
    "lexSQLWithPositions",  #580 (line in Coconut source)
    "prettyToken",  #581 (line in Coconut source)
    "prettyTokens",  #582 (line in Coconut source)
    "prettyError",  #583 (line in Coconut source)
    "tokenListWillPrintAndLex",  #584 (line in Coconut source)
    "Dialect",  #585 (line in Coconut source)
    "ansi2011"]  #586 (line in Coconut source)
