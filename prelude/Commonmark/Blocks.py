#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x73b27e72

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/Commonmark/Blocks.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Commonmark.Blocks: parsing the blocks of a document, line by line. The blocks
that are still open (the document, a list, an item, a paragraph) are a stack.
Each line first goes on with as many of them as it can, and then starts new
ones, and what's left of it is text for the last one. A block's text is only
parsed at the end, when all of the references are known.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #9 (line in Coconut source)

from prelude.base.classes import mappend  #11 (line in Coconut source)
from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.do_notation import do  #12 (line in Coconut source)
from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.base.types import either  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Commonmark.Entity import unEntity  #14 (line in Coconut source)
from prelude.Commonmark.Inlines import pEscapedSymbol  #15 (line in Coconut source)
from prelude.Commonmark.Inlines import pLinkDestination  #15 (line in Coconut source)
from prelude.Commonmark.Inlines import pLinkLabel  #15 (line in Coconut source)
from prelude.Commonmark.Inlines import pLinkTitle  #15 (line in Coconut source)
from prelude.Commonmark.ReferenceMap import LinkInfo  #16 (line in Coconut source)
from prelude.Commonmark.ReferenceMap import ReferenceMap  #16 (line in Coconut source)
from prelude.Commonmark.ReferenceMap import emptyReferenceMap  #16 (line in Coconut source)
from prelude.Commonmark.ReferenceMap import insertReference  #16 (line in Coconut source)
from prelude.Commonmark.Tag import htmlClosingTag  #17 (line in Coconut source)
from prelude.Commonmark.Tag import htmlOpenTag  #17 (line in Coconut source)
from prelude.Commonmark.Tokens import LineEnd  #18 (line in Coconut source)
from prelude.Commonmark.Tokens import Spaces  #18 (line in Coconut source)
from prelude.Commonmark.Tokens import Symbol  #18 (line in Coconut source)
from prelude.Commonmark.Tokens import Tok  #18 (line in Coconut source)
from prelude.Commonmark.Tokens import TokType  #18 (line in Coconut source)
from prelude.Commonmark.Tokens import posEq  #18 (line in Coconut source)
from prelude.Commonmark.Tokens import posLT  #18 (line in Coconut source)
from prelude.Commonmark.Tokens import tokenize  #18 (line in Coconut source)
from prelude.Commonmark.Tokens import untokenize  #18 (line in Coconut source)
from prelude.Commonmark.TokParsers import anyTok  #19 (line in Coconut source)
from prelude.Commonmark.TokParsers import atLineEnd  #19 (line in Coconut source)
from prelude.Commonmark.TokParsers import blankLine  #19 (line in Coconut source)
from prelude.Commonmark.TokParsers import gobbleSpaces  #19 (line in Coconut source)
from prelude.Commonmark.TokParsers import gobbleUpToSpaces  #19 (line in Coconut source)
from prelude.Commonmark.TokParsers import guard_  #19 (line in Coconut source)
from prelude.Commonmark.TokParsers import isOneOfCI  #19 (line in Coconut source)
from prelude.Commonmark.TokParsers import isSymbol  #19 (line in Coconut source)
from prelude.Commonmark.TokParsers import lineEnd  #19 (line in Coconut source)
from prelude.Commonmark.TokParsers import nonindentSpaces  #19 (line in Coconut source)
from prelude.Commonmark.TokParsers import restOfLine  #19 (line in Coconut source)
from prelude.Commonmark.TokParsers import satisfyTok  #19 (line in Coconut source)
from prelude.Commonmark.TokParsers import satisfyWord  #19 (line in Coconut source)
from prelude.Commonmark.TokParsers import skipManyTill  #19 (line in Coconut source)
from prelude.Commonmark.TokParsers import skipSpaces  #19 (line in Coconut source)
from prelude.Commonmark.TokParsers import spaceTok  #19 (line in Coconut source)
from prelude.Commonmark.TokParsers import symbol  #19 (line in Coconut source)
from prelude.Commonmark.TokParsers import symbols  #19 (line in Coconut source)
from prelude.Commonmark.TokParsers import takeWhileTok  #19 (line in Coconut source)
from prelude.Commonmark.TokParsers import whitespace  #19 (line in Coconut source)
from prelude.Commonmark.TokParsers import withRaw  #19 (line in Coconut source)
from prelude.Commonmark.Types import Attributes  #42 (line in Coconut source)
from prelude.Commonmark.Types import BulletList  #42 (line in Coconut source)
from prelude.Commonmark.Types import Decimal  #42 (line in Coconut source)
from prelude.Commonmark.Types import Format  #42 (line in Coconut source)
from prelude.Commonmark.Types import ListSpacing  #42 (line in Coconut source)
from prelude.Commonmark.Types import ListType  #42 (line in Coconut source)
from prelude.Commonmark.Types import LooseList  #42 (line in Coconut source)
from prelude.Commonmark.Types import LowerAlpha  #42 (line in Coconut source)
from prelude.Commonmark.Types import LowerRoman  #42 (line in Coconut source)
from prelude.Commonmark.Types import OneParen  #42 (line in Coconut source)
from prelude.Commonmark.Types import OrderedList  #42 (line in Coconut source)
from prelude.Commonmark.Types import Period  #42 (line in Coconut source)
from prelude.Commonmark.Types import SourcePos  #42 (line in Coconut source)
from prelude.Commonmark.Types import SourceRange  #42 (line in Coconut source)
from prelude.Commonmark.Types import TightList  #42 (line in Coconut source)
from prelude.Commonmark.Types import UpperAlpha  #42 (line in Coconut source)
from prelude.Commonmark.Types import UpperRoman  #42 (line in Coconut source)
from prelude.Commonmark.Types import addAttributes  #42 (line in Coconut source)
from prelude.Commonmark.Types import blockQuote  #42 (line in Coconut source)
from prelude.Commonmark.Types import codeBlock  #42 (line in Coconut source)
from prelude.Commonmark.Types import heading  #42 (line in Coconut source)
from prelude.Commonmark.Types import list_  #42 (line in Coconut source)
from prelude.Commonmark.Types import noContent  #42 (line in Coconut source)
from prelude.Commonmark.Types import paragraph  #42 (line in Coconut source)
from prelude.Commonmark.Types import plain  #42 (line in Coconut source)
from prelude.Commonmark.Types import ranged  #42 (line in Coconut source)
from prelude.Commonmark.Types import rawBlock  #42 (line in Coconut source)
from prelude.Commonmark.Types import referenceLinkDefinition  #42 (line in Coconut source)
from prelude.Commonmark.Types import thematicBreak  #42 (line in Coconut source)
from prelude.Data.Tree import Node  #73 (line in Coconut source)
from prelude.Data.Tree import Tree  #73 (line in Coconut source)
from prelude.Text.Parsec import Parsec  #74 (line in Coconut source)
from prelude.Text.Parsec import ParseError  #74 (line in Coconut source)
from prelude.Text.Parsec import choice  #74 (line in Coconut source)
from prelude.Text.Parsec import eof  #74 (line in Coconut source)
from prelude.Text.Parsec import getInput  #74 (line in Coconut source)
from prelude.Text.Parsec import getParserState  #74 (line in Coconut source)
from prelude.Text.Parsec import getPosition  #74 (line in Coconut source)
from prelude.Text.Parsec import getState  #74 (line in Coconut source)
from prelude.Text.Parsec import lazy  #74 (line in Coconut source)
from prelude.Text.Parsec import lookAhead  #74 (line in Coconut source)
from prelude.Text.Parsec import many  #74 (line in Coconut source)
from prelude.Text.Parsec import many1  #74 (line in Coconut source)
from prelude.Text.Parsec import notFollowedBy  #74 (line in Coconut source)
from prelude.Text.Parsec import option  #74 (line in Coconut source)
from prelude.Text.Parsec import optional  #74 (line in Coconut source)
from prelude.Text.Parsec import parserFail  #74 (line in Coconut source)
from prelude.Text.Parsec import parserReturn  #74 (line in Coconut source)
from prelude.Text.Parsec import parserZero  #74 (line in Coconut source)
from prelude.Text.Parsec import putState  #74 (line in Coconut source)
from prelude.Text.Parsec import runParser  #74 (line in Coconut source)
from prelude.Text.Parsec import setParserState  #74 (line in Coconut source)
from prelude.Text.Parsec import setPosition  #74 (line in Coconut source)
from prelude.Text.Parsec import try_  #74 (line in Coconut source)
from prelude.Text.Parsec import updateState  #74 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #102 (line in Coconut source)
if TYPE_CHECKING:  #102 (line in Coconut source)
    BlockParser = _coconut.TypeAliasType("BlockParser", 'Parsec[_coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #102 (line in Coconut source)
else:  #102 (line in Coconut source)
    BlockParser = _coconut_type_alias('BlockParser', 'Parsec[_coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #102 (line in Coconut source)

if TYPE_CHECKING:  #103 (line in Coconut source)
    BlockNode = _coconut.TypeAliasType("BlockNode", 'Tree[BlockData]')  # type: _coconut.typing.TypeAlias  #103 (line in Coconut source)
else:  #103 (line in Coconut source)
    BlockNode = _coconut_type_alias('BlockNode', 'Tree[BlockData]', _coconut.globals())  #103 (line in Coconut source)



class _coconut_union_BlockStartResult(_coconut.union_base):  #106 (line in Coconut source)
    """
    data BlockStartResult = BlockStartMatch | BlockStartNoMatchBefore SourcePos
    -- the second is to say that no block of this type starts before then, so
    --  that it isn't looked for again and again
    """  #111 (line in Coconut source)
    __slots__ = ()  #106 (line in Coconut source)
    if TYPE_CHECKING:  #106 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[BlockStartMatch], _coconut.typing.Type[BlockStartNoMatchBefore]], ...]]'  #106 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_BlockStartResult]]'  #106 (line in Coconut source)
    else:  #106 (line in Coconut source)
        _coconut_union_variants = ('BlockStartMatch', 'BlockStartNoMatchBefore')  #106 (line in Coconut source)
_coconut.class_named(_coconut_py_str('BlockStartResult'))(_coconut_union_BlockStartResult)  #106 (line in Coconut source)
class BlockStartMatch(_coconut_union_BlockStartResult, _coconut.collections.namedtuple("BlockStartMatch", ()), _coconut.union_variant):  #112 (line in Coconut source)
    __slots__ = ()  #112 (line in Coconut source)
    _coconut_is_data = True  #112 (line in Coconut source)
    __match_args__ = ()  #112 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #112 (line in Coconut source)
    def __eq__(self, other):  #112 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #112 (line in Coconut source)
    def __hash__(self):  #112 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #112 (line in Coconut source)
    if not TYPE_CHECKING:  #112 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #112 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #112 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #112 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #112 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #112 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #112 (line in Coconut source)

class BlockStartNoMatchBefore(_coconut_union_BlockStartResult, _coconut.typing.NamedTuple("BlockStartNoMatchBefore", [("before", 'SourcePos')]), _coconut.union_variant):  #113 (line in Coconut source)
    __slots__ = ()  #113 (line in Coconut source)
    _coconut_is_data = True  #113 (line in Coconut source)
    __match_args__ = ('before',)  #113 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #113 (line in Coconut source)
    def __eq__(self, other):  #113 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        before: SourcePos  #113 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #113 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #113 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #113 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #113 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #113 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (before,) = _coconut.data_field_getters(1)  #113 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #113 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('before',))  #113 (line in Coconut source)


# The starts of blocks, by the indentation and the type of the first token:


if TYPE_CHECKING:  #106 (line in Coconut source)
    BlockStartResult = BlockStartMatch | BlockStartNoMatchBefore  #106 (line in Coconut source)
else:  #106 (line in Coconut source)
    _coconut_union_BlockStartResult.__union_variants__ = (BlockStartMatch, BlockStartNoMatchBefore)  #106 (line in Coconut source)
    _coconut_union_BlockStartResult.__union__ = _coconut_union_BlockStartResult  #106 (line in Coconut source)
    BlockStartResult = _coconut_union_BlockStartResult  #106 (line in Coconut source)

def anyBlockStart(_indent: int, _kind: TokType) -> bool:  #119 (line in Coconut source)
    """
    anyBlockStart :: Int -> TokType -> Bool
    """  #122 (line in Coconut source)
    return True  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anyBlockStart)  #119 (line in Coconut source)


def noBlockStart(_indent: int, _kind: TokType) -> bool:  #126 (line in Coconut source)
    """
    noBlockStart :: Int -> TokType -> Bool
    """  #129 (line in Coconut source)
    return False  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noBlockStart)  #126 (line in Coconut source)


def nonindentedStart(kinds: _coconut.typing.Sequence[TokType], indent: int, kind: TokType) -> bool:  #133 (line in Coconut source)
    """
    nonindentedStart :: [TokType] -> Int -> TokType -> Bool
    """  #136 (line in Coconut source)
    return indent <= 3 and kind in kinds  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonindentedStart)  #133 (line in Coconut source)


def _no_continue(_node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #140 (line in Coconut source)
    return parserZero  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_continue)  #140 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def _always_continue(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #143 (line in Coconut source)
    return _coconut_tail_call_of(getPosition.__fmap__)(lambda pos: (pos, node))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_always_continue)  #143 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def defaultFinalizer(child: BlockNode, parent: BlockNode) -> BlockParser[BlockNode]:  #146 (line in Coconut source)
    """
    defaultFinalizer :: Monad m => BlockNode m il bl -> BlockNode m il bl -> BlockParser m il bl (BlockNode m il bl)
    -- adds a block that's finished to the one that it's in
    """  #150 (line in Coconut source)
    ident_ = dict(child.rootLabel.blockAttributes).get("id")  #151 (line in Coconut source)
    added = _with_children(parent, [_closed(child), *parent.subForest])  #152 (line in Coconut source)
# (not `pure`, so that a deeply nested block is finished one step at a time)
    if ident_ is None:  #154 (line in Coconut source)
        return _coconut_tail_call_of(parserReturn)(added)  #154 (line in Coconut source)
    return _coconut_tail_call_of(updateState(  #154 (line in Coconut source)
        lambda st: st._replace(counters=st.counters | {"identifier:" + ident_: 0})  #155 (line in Coconut source)
        ).__fmap__)(const(added))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultFinalizer)  #146 (line in Coconut source)


class BlockSpec(_coconut.typing.NamedTuple("BlockSpec", [("blockType", 'str'), ("blockStart", 'BlockParser[BlockStartResult]'), ("blockConstructor", '_coconut.typing.Callable[[BlockNode], BlockParser[T.Any]]'), ("blockCanStart", '_coconut.typing.Callable[[int, TokType], bool]'), ("blockCanContain", '_coconut.typing.Callable[[BlockSpec], bool]'), ("blockContainsLines", 'bool'), ("blockParagraph", 'bool'), ("blockContinue", '_coconut.typing.Callable[[BlockNode], BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]]'), ("blockFinalize", '_coconut.typing.Callable[[BlockNode, BlockNode], BlockParser[BlockNode]]')])):  #159 (line in Coconut source)
    """
    data BlockSpec m il bl = BlockSpec
      { blockType :: Text                      -- its name
      , blockStart :: BlockParser m il bl BlockStartResult  -- adds a node with addNodeToStack
      , blockCanStart :: Int -> TokType -> Bool  -- whether to try, for an indentation and a type of token
      , blockCanContain :: BlockSpec m il bl -> Bool
      , blockContainsLines :: Bool             -- whether it has text rather than blocks
      , blockParagraph :: Bool                 -- whether it's a paragraph, which can go on lazily
      , blockContinue :: BlockNode m il bl -> BlockParser m il bl (SourcePos, BlockNode m il bl)
                                               -- whether a line is still part of it
      , blockConstructor :: BlockNode m il bl -> BlockParser m il bl bl  -- at the end, what it is
      , blockFinalize :: BlockNode m il bl -> BlockNode m il bl -> BlockParser m il bl (BlockNode m il bl)
                                               -- when it ends, adds it to its parent
      }
    -- a kind of block. All but the first three have defaults here: a block
    --  of one line, without blocks in it
    """  #186 (line in Coconut source)
    __slots__ = ()  #159 (line in Coconut source)
    _coconut_is_data = True  #159 (line in Coconut source)
    __match_args__ = ('blockType', 'blockStart', 'blockConstructor', 'blockCanStart', 'blockCanContain', 'blockContainsLines', 'blockParagraph', 'blockContinue', 'blockFinalize')  #159 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #159 (line in Coconut source)
    def __eq__(self, other):  #159 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #159 (line in Coconut source)
    def __hash__(self):  #159 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #159 (line in Coconut source)
    if not TYPE_CHECKING:  #159 (line in Coconut source)
        blockType: str  #159 (line in Coconut source)
        blockStart: BlockParser[BlockStartResult]  #159 (line in Coconut source)
        blockConstructor: _coconut.typing.Callable[[BlockNode], BlockParser[T.Any]]  #159 (line in Coconut source)
        blockCanStart: _coconut.typing.Callable[[int, TokType], bool]  #159 (line in Coconut source)
        blockCanContain: _coconut.typing.Callable[[BlockSpec], bool]  #159 (line in Coconut source)
        blockContainsLines: bool  #159 (line in Coconut source)
        blockParagraph: bool  #159 (line in Coconut source)
        blockContinue: _coconut.typing.Callable[[BlockNode], BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]]  #159 (line in Coconut source)
        blockFinalize: _coconut.typing.Callable[[BlockNode, BlockNode], BlockParser[BlockNode]]  #159 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #159 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #159 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #159 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #159 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (blockType, blockStart, blockConstructor, blockCanStart, blockCanContain, blockContainsLines, blockParagraph, blockContinue, blockFinalize,) = _coconut.data_field_getters(9)  #159 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #159 (line in Coconut source)
    def __new__(cls,  #159 (line in Coconut source)
        blockType: str,  #160 (line in Coconut source)
        blockStart: BlockParser[BlockStartResult],  #161 (line in Coconut source)
        blockConstructor: _coconut.typing.Callable[[BlockNode], BlockParser[T.Any]],  #162 (line in Coconut source)
        blockCanStart: _coconut.typing.Callable[[int, TokType], bool]=noBlockStart,  #163 (line in Coconut source)
        blockCanContain: _coconut.typing.Callable[[BlockSpec], bool]=const(False),  #164 (line in Coconut source)
        blockContainsLines: bool=False,  #165 (line in Coconut source)
        blockParagraph: bool=False,  #166 (line in Coconut source)
        blockContinue: _coconut.typing.Callable[[BlockNode], BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]]=_no_continue,  #167 (line in Coconut source)
        blockFinalize: _coconut.typing.Callable[[BlockNode, BlockNode], BlockParser[BlockNode]]=defaultFinalizer):  #168 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (blockType, blockStart, blockConstructor, blockCanStart, blockCanContain, blockContainsLines, blockParagraph, blockContinue, blockFinalize))  #159 (line in Coconut source)
    if not TYPE_CHECKING:  #159 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0], 4: __new__.__defaults__[1], 5: __new__.__defaults__[2], 6: __new__.__defaults__[3], 7: __new__.__defaults__[4], 8: __new__.__defaults__[5]}  #159 (line in Coconut source)
        _field_defaults = {"blockCanStart": __new__.__defaults__[0], "blockCanContain": __new__.__defaults__[1], "blockContainsLines": __new__.__defaults__[2], "blockParagraph": __new__.__defaults__[3], "blockContinue": __new__.__defaults__[4], "blockFinalize": __new__.__defaults__[5]}  #159 (line in Coconut source)

    def __repr__(self) -> str:  #187 (line in Coconut source)
        return f"<BlockSpec {self.blockType}>"  #187 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('blockType', 'blockStart', 'blockConstructor', 'blockCanStart', 'blockCanContain', 'blockContainsLines', 'blockParagraph', 'blockContinue', 'blockFinalize'))  #187 (line in Coconut source)

class BlockData(_coconut.typing.NamedTuple("BlockData", [("blockSpec", 'BlockSpec'), ("blockLines", 'T.List[T.List[Tok]]'), ("blockStartPos", 'T.List[SourcePos]'), ("blockData", 'T.Any'), ("blockBlanks", 'T.List[int]'), ("blockAttributes", 'Attributes')])):  #190 (line in Coconut source)
    """
    data BlockData m il bl = BlockData
      { blockSpec :: BlockSpec m il bl
      , blockLines :: [[Tok]]          -- with the last first
      , blockStartPos :: [SourcePos]   -- where it starts on each line, with the last first
      , blockData :: Dynamic           -- whatever this kind of block needs
      , blockBlanks :: [Int]           -- which lines are blank, and not part of a block in it
      , blockAttributes :: Attributes
      }
    -- while a block is open, its children, in a Tree of these, also have the
    --  last one first; once it's finished, they're in order
    """  #209 (line in Coconut source)


    __slots__ = ()  #190 (line in Coconut source)
    _coconut_is_data = True  #190 (line in Coconut source)
    __match_args__ = ('blockSpec', 'blockLines', 'blockStartPos', 'blockData', 'blockBlanks', 'blockAttributes')  #190 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #190 (line in Coconut source)
    def __eq__(self, other):  #190 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #190 (line in Coconut source)
    def __hash__(self):  #190 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #190 (line in Coconut source)
    if not TYPE_CHECKING:  #190 (line in Coconut source)
        blockSpec: BlockSpec  #190 (line in Coconut source)
        blockLines: T.List[T.List[Tok]]  #190 (line in Coconut source)
        blockStartPos: T.List[SourcePos]  #190 (line in Coconut source)
        blockData: T.Any  #190 (line in Coconut source)
        blockBlanks: T.List[int]  #190 (line in Coconut source)
        blockAttributes: Attributes  #190 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #190 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #190 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #190 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #190 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #190 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (blockSpec, blockLines, blockStartPos, blockData, blockBlanks, blockAttributes,) = _coconut.data_field_getters(6)  #190 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #190 (line in Coconut source)
    def __new__(cls,  #190 (line in Coconut source)
        blockSpec: BlockSpec,  #191 (line in Coconut source)
        blockLines: T.List[T.List[Tok]]=[],  #192 (line in Coconut source)
        blockStartPos: T.List[SourcePos]=[],  #193 (line in Coconut source)
        blockData: T.Any=(),  #194 (line in Coconut source)
        blockBlanks: T.List[int]=[],  #195 (line in Coconut source)
        blockAttributes: Attributes=()):  #196 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (blockSpec, blockLines, blockStartPos, blockData, blockBlanks, blockAttributes))  #190 (line in Coconut source)
    if not TYPE_CHECKING:  #190 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4]}  #190 (line in Coconut source)
        _field_defaults = {"blockLines": __new__.__defaults__[0], "blockStartPos": __new__.__defaults__[1], "blockData": __new__.__defaults__[2], "blockBlanks": __new__.__defaults__[3], "blockAttributes": __new__.__defaults__[4]}  #190 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('blockSpec', 'blockLines', 'blockStartPos', 'blockData', 'blockBlanks', 'blockAttributes'))  #190 (line in Coconut source)

def defBlockData(spec: BlockSpec) -> BlockData:  #212 (line in Coconut source)
    """
    defBlockData :: BlockSpec m il bl -> BlockData m il bl
    """  #215 (line in Coconut source)
    return BlockData(spec)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defBlockData)  #212 (line in Coconut source)


class BPState(_coconut.typing.NamedTuple("BPState", [("bpOutput", 'T.Any'), ("referenceMap", 'ReferenceMap'), ("inlineParser", '_coconut.typing.Callable[[ReferenceMap, T.List[Tok]], Either[ParseError, T.Any]]'), ("nodeStack", 'T.List[BlockNode]'), ("blockMatched", 'bool'), ("maybeLazy", 'bool'), ("maybeBlank", 'bool'), ("counters", 'frozendict[str, T.Any]'), ("failurePositions", 'frozendict[str, SourcePos]'), ("attributeParsers", 'T.List[BlockParser[Attributes]]'), ("nextAttributes", 'Attributes')])):  #219 (line in Coconut source)
    """
    data BPState m il bl
    -- the state of a BlockParser. bpOutput is the type to parse to, and the
    --  first of the nodeStack is the innermost block
    """  #236 (line in Coconut source)


#: getBlockOutput :: BlockParser m il bl (Proxy bl)
#: -- the type to parse to
    __slots__ = ()  #219 (line in Coconut source)
    _coconut_is_data = True  #219 (line in Coconut source)
    __match_args__ = ('bpOutput', 'referenceMap', 'inlineParser', 'nodeStack', 'blockMatched', 'maybeLazy', 'maybeBlank', 'counters', 'failurePositions', 'attributeParsers', 'nextAttributes')  #219 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #219 (line in Coconut source)
    def __eq__(self, other):  #219 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #219 (line in Coconut source)
    def __hash__(self):  #219 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #219 (line in Coconut source)
    if not TYPE_CHECKING:  #219 (line in Coconut source)
        bpOutput: T.Any  #219 (line in Coconut source)
        referenceMap: ReferenceMap  #219 (line in Coconut source)
        inlineParser: _coconut.typing.Callable[[ReferenceMap, T.List[Tok]], Either[ParseError, T.Any]]  #219 (line in Coconut source)
        nodeStack: T.List[BlockNode]  #219 (line in Coconut source)
        blockMatched: bool  #219 (line in Coconut source)
        maybeLazy: bool  #219 (line in Coconut source)
        maybeBlank: bool  #219 (line in Coconut source)
        counters: frozendict[str, T.Any]  #219 (line in Coconut source)
        failurePositions: frozendict[str, SourcePos]  #219 (line in Coconut source)
        attributeParsers: T.List[BlockParser[Attributes]]  #219 (line in Coconut source)
        nextAttributes: Attributes  #219 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #219 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #219 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #219 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #219 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #219 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bpOutput, referenceMap, inlineParser, nodeStack, blockMatched, maybeLazy, maybeBlank, counters, failurePositions, attributeParsers, nextAttributes,) = _coconut.data_field_getters(11)  #219 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #219 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bpOutput', 'referenceMap', 'inlineParser', 'nodeStack', 'blockMatched', 'maybeLazy', 'maybeBlank', 'counters', 'failurePositions', 'attributeParsers', 'nextAttributes'))  #219 (line in Coconut source)

getBlockOutput: BlockParser[T.Any] = getState.__fmap__(((lambda _coconut_obj: _coconut_obj.bpOutput) if TYPE_CHECKING else _coconut.operator.attrgetter("bpOutput")))  #241 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #241 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def _modify(**changes: T.Any) -> BlockParser[Unit]:  #244 (line in Coconut source)
    return _coconut_tail_call_of(updateState)(_coconut.operator.methodcaller("_replace", **changes))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_modify)  #244 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def _with_data(node: BlockNode, **changes: T.Any) -> BlockNode:  #247 (line in Coconut source)
    return _coconut_tail_call_of(node._replace)(rootLabel=node.rootLabel._replace(**changes))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_data)  #247 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def _with_children(node: BlockNode, children: T.List[BlockNode]) -> BlockNode:  #251 (line in Coconut source)
    return _coconut_tail_call_of(node._replace)(subForest=children)  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_children)  #251 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def _new_node(spec: BlockSpec, pos: SourcePos, **changes: T.Any) -> BlockNode:  #254 (line in Coconut source)
    return _coconut_tail_call_of(Node)(BlockData(spec, blockStartPos=[pos,], **changes), [])  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_node)  #254 (line in Coconut source)


def bspec(node: BlockNode) -> BlockSpec:  #258 (line in Coconut source)
    """
    bspec :: BlockNode m il bl -> BlockSpec m il bl
    """  #261 (line in Coconut source)
    return node.rootLabel.blockSpec  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bspec)  #258 (line in Coconut source)


def _is_type(name: str, node: BlockNode) -> bool:  #265 (line in Coconut source)
    return bspec(node).blockType == name  #265 (line in Coconut source)


#: _tip: the innermost block
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_type)  #265 (line in Coconut source)


_tip: BlockParser[BlockNode] = getState.__fmap__(lambda st: st.nodeStack[0])  #269 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #269 (line in Coconut source)


# Reading lines:


@_coconut_tco  #275 (line in Coconut source)
def mkBlockParser(  #275 (line in Coconut source)
    output: T.Any,  #276 (line in Coconut source)
    specs: _coconut.typing.Sequence[BlockSpec],  #277 (line in Coconut source)
    finalParsers: _coconut.typing.Sequence[BlockParser[T.Any]],  #278 (line in Coconut source)
    inlines: _coconut.typing.Callable[[ReferenceMap, T.List[Tok]], Either[ParseError, T.Any]],  #279 (line in Coconut source)
    attributes: T.List[BlockParser[Attributes]],  #280 (line in Coconut source)
    toks: T.List[Tok],  #281 (line in Coconut source)
    ) -> Either[ParseError, T.Any]:  #282 (line in Coconut source)
    """
    mkBlockParser :: (Monad m, IsBlock il bl) => [BlockSpec m il bl] -> [BlockParser m il bl bl]
      -> (ReferenceMap -> [Tok] -> m (Either ParseError il)) -> [BlockParser m il bl Attributes]
      -> [Tok] -> m (Either ParseError bl)
    -- first, it's given the type to parse to
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(runParser)(  #289 (line in Coconut source)
        (setPosition(toks[0].tokPos) if toks else pure(())).__bind__(lambda _: _document(specs, finalParsers)),  #290 (line in Coconut source)
        BPState(  #291 (line in Coconut source)
            output,  #292 (line in Coconut source)
            emptyReferenceMap,  #293 (line in Coconut source)
            inlines,  #294 (line in Coconut source)
            [Node(BlockData(docSpec), []),],  #295 (line in Coconut source)
            False,  #296 (line in Coconut source)
            True,  #297 (line in Coconut source)
            True,  #298 (line in Coconut source)
            frozendict(),  #299 (line in Coconut source)
            frozendict(),  #300 (line in Coconut source)
            attributes, ()),  #301 (line in Coconut source)
        "source",  #304 (line in Coconut source)
        toks)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkBlockParser)  #275 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def _closed(node: BlockNode) -> BlockNode:  #309 (line in Coconut source)
    """A block that nothing more is added to, whose children have the first one first."""  #310 (line in Coconut source)
    return _coconut_tail_call_of(_with_children)(node, list(reversed(node.subForest)))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_closed)  #309 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def _blocks_of(nodes: T.List[BlockNode]) -> _coconut.typing.Iterable[BlockNode]:  #314 (line in Coconut source)
    """All of the blocks in these, each of them before those inside of it."""  #315 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(lambda todo: (todo[0], [*todo[0].subForest, *todo[1:]]) if todo else None, nodes)  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_blocks_of)  #314 (line in Coconut source)


@do  #319 (line in Coconut source)
async def _document(specs: _coconut.typing.Sequence[BlockSpec], final: _coconut.typing.Sequence[BlockParser[T.Any]]) -> BlockParser[T.Any]:  #320 (line in Coconut source)
    line = _line(specs)  #321 (line in Coconut source)
    await many(lookAhead(anyTok).__bind__(lambda _: line))  #322 (line in Coconut source)
    st = await getState  #323 (line in Coconut source)
    tree = await collapseNodeStack(st.nodeStack)  #324 (line in Coconut source)
    await _modify(nodeStack=[_closed(tree),])  #325 (line in Coconut source)
    endings = [await p for p in final]  #326 (line in Coconut source)
    document = await _tip  #327 (line in Coconut source)
    body = await bspec(document).blockConstructor(document)  #328 (line in Coconut source)
    return pure(reduce(mappend, endings, body))  #329 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_document)  #319 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def _line(specs: _coconut.typing.Sequence[BlockSpec]) -> BlockParser[Unit]:  #332 (line in Coconut source)
    starts = _block_starts(specs)  #333 (line in Coconut source)

    @do  #335 (line in Coconut source)
    async def line() -> BlockParser[Unit]:  #336 (line in Coconut source)
        await _modify(blockMatched=True, maybeLazy=True, maybeBlank=True, failurePositions=frozendict())  #337 (line in Coconut source)
        before = await getState  #338 (line in Coconut source)
        matched, unmatched = await _check_continue(list(reversed(before.nodeStack)), [])  #339 (line in Coconut source)
        await updateState(lambda st: st._replace(  #340 (line in Coconut source)
            maybeLazy=st.maybeLazy and bool(unmatched) and bspec(unmatched[0]).blockParagraph))  #341 (line in Coconut source)
        lazily = await getState  #343 (line in Coconut source)
        if unmatched:  #344 (line in Coconut source)
            closed = await collapseNodeStack([*unmatched, matched[0]])  #345 (line in Coconut source)
            await _modify(nodeStack=[closed, *matched[1:]])  #346 (line in Coconut source)
        else:  #347 (line in Coconut source)
            await _modify(nodeStack=matched)  #348 (line in Coconut source)
        blank = await option(False, lookAhead(blankLine).__fmap__(const(True)))  #349 (line in Coconut source)
        if not blank:  #350 (line in Coconut source)
            await _start_or_go_on(starts, lazily)  #351 (line in Coconut source)
        tip = await _tip  #352 (line in Coconut source)
        if bspec(tip).blockParagraph:  #353 (line in Coconut source)
            await skipSpaces  #354 (line in Coconut source)
        pos = await getPosition  #355 (line in Coconut source)
        toks = await restOfLine  #356 (line in Coconut source)
        return updateState(lambda st: st._replace(nodeStack=[_with_line(st, blank, pos, toks), *st.nodeStack[1:]]))  #357 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(line, None, lambda: {"BlockParser": lambda: BlockParser, "Unit": lambda: Unit})  #335 (line in Coconut source)


    return _coconut_tail_call_of(line)()  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line)  #332 (line in Coconut source)


@_coconut_tco  #362 (line in Coconut source)
def _with_line(st: BPState, blank: bool, pos: SourcePos, toks: T.List[Tok]) -> BlockNode:  #362 (line in Coconut source)
    _coconut_where_tip_0 = st.nodeStack[0]  #368 (line in Coconut source)


    if bspec(_coconut_where_tip_0).blockContainsLines:  #364 (line in Coconut source)
        return _coconut_tail_call_of(_with_data)(_coconut_where_tip_0, blockLines=[toks, *_coconut_where_tip_0.rootLabel.blockLines])  #364 (line in Coconut source)
    if st.maybeBlank and blank:  #365 (line in Coconut source)
        return _coconut_tail_call_of(_with_data)(_coconut_where_tip_0, blockBlanks=[pos.sourceLine, *_coconut_where_tip_0.rootLabel.blockBlanks])  #365 (line in Coconut source)
    return _coconut_where_tip_0  #365 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_line)  #362 (line in Coconut source)


@do  #371 (line in Coconut source)
async def _start_or_go_on(starts: BlockParser[Unit], lazily: BPState) -> BlockParser[Unit]:  #372 (line in Coconut source)
    """Starts the blocks that a line does, or else goes on with a paragraph."""  #373 (line in Coconut source)
    started = await option(False, starts.__bind__(lambda _: many(starts)).__fmap__(const(True)))  #374 (line in Coconut source)
    st = await getState  #375 (line in Coconut source)
    if not started and st.maybeLazy:  #376 (line in Coconut source)
# (a line that's still part of a paragraph, although it doesn't start as that would)
        pos = await getPosition  #378 (line in Coconut source)
        return putState(lazily._replace(nodeStack=[  #379 (line in Coconut source)
            _with_data(node, blockStartPos=[pos, *node.rootLabel.blockStartPos]) for node in lazily.nodeStack]))  #380 (line in Coconut source)
    return optional(try_(paraSpec.blockStart))  #382 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start_or_go_on)  #371 (line in Coconut source)


@_coconut_tco  #385 (line in Coconut source)
def _block_starts(specs: _coconut.typing.Sequence[BlockSpec]) -> BlockParser[Unit]:  #385 (line in Coconut source)
    """The start of any one block."""  #386 (line in Coconut source)

    @do  #388 (line in Coconut source)
    async def attempt(spec: BlockSpec) -> BlockParser[bool]:  #389 (line in Coconut source)
        """Whether this kind of block starts here."""  #390 (line in Coconut source)
        before = await getParserState  #391 (line in Coconut source)
        result = await spec.blockStart  #392 (line in Coconut source)
        _coconut_case_match_to_0 = result  #393 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #394 (line in Coconut source)
        if TYPE_CHECKING:  #394 (line in Coconut source)
            _coconut_match_set_name_pos = _coconut_sentinel  #394 (line in Coconut source)
            pos = _coconut_sentinel  #394 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, BlockStartNoMatchBefore):  #394 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is BlockStartNoMatchBefore and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, BlockStartNoMatchBefore, 'BlockStartNoMatchBefore', 1)  #394 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #394 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_match_temp_0[0]  #394 (line in Coconut source)
                _coconut_case_match_check_0 = True  #394 (line in Coconut source)
        if _coconut_case_match_check_0:  #394 (line in Coconut source)
            pos = _coconut_match_set_name_pos  #394 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #394 (line in Coconut source)
            await setParserState(before)  #395 (line in Coconut source)
            if not posEq(pos, before.statePos):  #396 (line in Coconut source)
                await updateState(lambda st: st._replace(failurePositions=st.failurePositions | {spec.blockType: pos}))  #397 (line in Coconut source)
            return pure(False)  #398 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #399 (line in Coconut source)
            return pure(True)  #400 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(attempt, None, lambda: {"BlockSpec": lambda: BlockSpec, "BlockParser": lambda: BlockParser, "bool": lambda: bool})  #388 (line in Coconut source)


    @_coconut_tco  #402 (line in Coconut source)
    def go(start: SourcePos, indent: int, kind: TokType, st: BPState, i: int) -> BlockParser[Unit]:  #402 (line in Coconut source)
        spec = next((  #403 (line in Coconut source)
            (n, spec) for n, spec in enumerate(specs[i:], i)  #404 (line in Coconut source)
            if spec.blockCanStart(indent, kind) and _can_be_here(spec, st, start))  #405 (line in Coconut source)
            , None)  #406 (line in Coconut source)
        if spec is None:  #407 (line in Coconut source)
            return parserZero  #408 (line in Coconut source)
        n, found = spec  #409 (line in Coconut source)
        return _coconut_tail_call_of(option(False, try_(attempt(found))).__bind__)(  #410 (line in Coconut source)
            lambda started: pure(()) if started else go(start, indent, kind, st, n + 1))  #411 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"SourcePos": lambda: SourcePos, "int": lambda: int, "TokType": lambda: TokType, "BPState": lambda: BPState, "BlockParser": lambda: BlockParser, "Unit": lambda: Unit})  #402 (line in Coconut source)


    @do  #414 (line in Coconut source)
    async def start() -> BlockParser[Unit]:  #415 (line in Coconut source)
        pos = await getPosition  #416 (line in Coconut source)
        first = await _after_spaces  #417 (line in Coconut source)
        st = await getState  #418 (line in Coconut source)
        return go(pos, first.tokPos.sourceColumn - pos.sourceColumn, first.tokType, st, 0)  #419 (line in Coconut source)

# (a kind that's given up on after it went on is still nothing to go on from)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(start, None, lambda: {"BlockParser": lambda: BlockParser, "Unit": lambda: Unit})  #414 (line in Coconut source)


    return _coconut_tail_call_of(try_)(start())  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_starts)  #385 (line in Coconut source)


def _can_be_here(spec: BlockSpec, st: BPState, pos: SourcePos) -> bool:  #425 (line in Coconut source)
    _coconut_where_known_0 = st.failurePositions.get(spec.blockType)  #427 (line in Coconut source)


#: _after_spaces: the first token that isn't one
    return _coconut_where_known_0 is None or not posLT(pos, _coconut_where_known_0)  #426 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_can_be_here)  #425 (line in Coconut source)


_after_spaces: BlockParser[Tok] = lookAhead(skipSpaces.__bind__(lambda _: anyTok))  #431 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #431 (line in Coconut source)


@do  #434 (line in Coconut source)
async def _check_continue(  #435 (line in Coconut source)
    nodes: T.List[BlockNode], matched: T.List[BlockNode]  #436 (line in Coconut source)
    ) -> BlockParser[(_coconut.typing.Tuple[T.List[BlockNode], T.List[BlockNode]])]:  #437 (line in Coconut source)
    """
    Which of the open blocks a line goes on with, and which it doesn't. (nodes
    has the outermost block first, and both of the results the innermost.)
    """  #441 (line in Coconut source)
    if not nodes:  #442 (line in Coconut source)
        return pure((matched, []))  #443 (line in Coconut source)
    node = nodes[0]  #444 (line in Coconut source)
    found = await option(None, bspec(node).blockContinue(node))  #445 (line in Coconut source)
    if found is None:  #446 (line in Coconut source)
        await _modify(blockMatched=False)  #447 (line in Coconut source)
        return pure((matched, nodes[::-1]))  #448 (line in Coconut source)
    pos, new = found  #449 (line in Coconut source)
    added = _with_data(new, blockStartPos=[pos, *new.rootLabel.blockStartPos])  #450 (line in Coconut source)
    st = await getState  #451 (line in Coconut source)
    if st.blockMatched:  #452 (line in Coconut source)
        return _check_continue(nodes[1:], [added, *matched])  #453 (line in Coconut source)
# (the line ends this block)
    await _modify(maybeBlank=False, maybeLazy=False)  #455 (line in Coconut source)
    return pure((matched, [*nodes[:0:-1], added]))  #456 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_continue)  #434 (line in Coconut source)


@do  #459 (line in Coconut source)
async def collapseNodeStack(stack: T.List[BlockNode]) -> BlockParser[BlockNode]:  #460 (line in Coconut source)
    """
    collapseNodeStack :: [BlockNode m il bl] -> BlockParser m il bl (BlockNode m il bl)
    -- ends all of these blocks but the last, each of which goes in the next
    """  #464 (line in Coconut source)
    if len(stack) == 1:  #465 (line in Coconut source)
        return pure(stack[0])  #466 (line in Coconut source)
    child, parent, *rest = stack  #467 (line in Coconut source)
    if not bspec(parent).blockCanContain(bspec(child)):  #468 (line in Coconut source)
        raise ValueError(f"collapseNodeStack: {bspec(parent).blockType} cannot contain {bspec(child).blockType}")  #469 (line in Coconut source)
    joined = await bspec(child).blockFinalize(child, parent)  #470 (line in Coconut source)
    return collapseNodeStack([joined, *rest])  #471 (line in Coconut source)


#: endOfBlock :: Monad m => BlockParser m il bl ()
#: -- for a blockContinue: that the block ends with this line

if not TYPE_CHECKING: _coconut_lazy_annotate_def(collapseNodeStack)  #459 (line in Coconut source)


endOfBlock: BlockParser[Unit] = _modify(blockMatched=False)  #476 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #476 (line in Coconut source)


@do  #479 (line in Coconut source)
async def addNodeToStack(node: BlockNode) -> BlockParser[Unit]:  #480 (line in Coconut source)
    """
    addNodeToStack :: Monad m => BlockNode m bl il -> BlockParser m bl il ()
    -- opens a block in the innermost one that can have it, and ends the ones inside of that
    """  #484 (line in Coconut source)
    st = await getState  #485 (line in Coconut source)
    tip, *rest = st.nodeStack  #486 (line in Coconut source)
    await guard_(bspec(tip).blockParagraph or not bspec(tip).blockContainsLines)  #487 (line in Coconut source)
    if bspec(tip).blockCanContain(bspec(node)):  #488 (line in Coconut source)
        added = _with_data(node, blockAttributes=st.nextAttributes) if st.nextAttributes else node  #489 (line in Coconut source)
        return _modify(nextAttributes=(), nodeStack=[added, tip, *rest], maybeLazy=False)  #490 (line in Coconut source)
    await guard_(rest)  #491 (line in Coconut source)
    joined = await collapseNodeStack([tip, rest[0]])  #492 (line in Coconut source)
    await _modify(nodeStack=[joined, *rest[1:]])  #493 (line in Coconut source)
    return addNodeToStack(node)  #494 (line in Coconut source)


#: interruptsParagraph :: Monad m => BlockParser m bl il Bool
#: -- whether a block that starts here does

if not TYPE_CHECKING: _coconut_lazy_annotate_def(addNodeToStack)  #479 (line in Coconut source)


interruptsParagraph: BlockParser[bool] = _tip.__fmap__(lambda node: bspec(node).blockParagraph)  #499 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #499 (line in Coconut source)

_not_in_paragraph: BlockParser[Unit] = interruptsParagraph.__bind__(lambda inside: guard_(not inside))  #501 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #501 (line in Coconut source)


# What blocks turn into:


def getBlockText(node: BlockNode) -> T.List[Tok]:  #507 (line in Coconut source)
    """
    getBlockText :: BlockNode m il bl -> [Tok]
    """  #510 (line in Coconut source)
    return list(flatten(reversed(node.rootLabel.blockLines)))  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getBlockText)  #507 (line in Coconut source)


def removeIndent(toks: T.List[Tok]) -> T.List[Tok]:  #514 (line in Coconut source)
    """
    removeIndent :: [Tok] -> [Tok]
    """  #517 (line in Coconut source)
    return list(dropwhile(lambda tok: (isinstance)(tok.tokType, Spaces), toks))  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeIndent)  #514 (line in Coconut source)


@do  #521 (line in Coconut source)
async def runInlineParser(toks: T.List[Tok]) -> BlockParser[T.Any]:  #522 (line in Coconut source)
    """
    runInlineParser :: Monad m => [Tok] -> BlockParser m il bl il
    """  #525 (line in Coconut source)
    st = await getState  #526 (line in Coconut source)
    found: Either[ParseError, T.Any] = st.inlineParser(st.referenceMap, toks)  #527 (line in Coconut source)
    _coconut_case_match_to_1 = found  #528 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #529 (line in Coconut source)
    if TYPE_CHECKING:  #529 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #529 (line in Coconut source)
        _coconut_match_set_name_inlines = _coconut_sentinel  #529 (line in Coconut source)
        inlines = _coconut_sentinel  #529 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right):  #529 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #529 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #529 (line in Coconut source)
            _coconut_match_set_name_inlines = _coconut_match_temp_1[0]  #529 (line in Coconut source)
            _coconut_case_match_check_1 = True  #529 (line in Coconut source)
    if _coconut_case_match_check_1:  #529 (line in Coconut source)
        inlines = _coconut_match_set_name_inlines  #529 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #529 (line in Coconut source)
        return pure(inlines)  #530 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #531 (line in Coconut source)
        if TYPE_CHECKING:  #531 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #531 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #531 (line in Coconut source)
            err = _coconut_sentinel  #531 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left):  #531 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #531 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #531 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_2[0]  #531 (line in Coconut source)
                _coconut_case_match_check_1 = True  #531 (line in Coconut source)
        if _coconut_case_match_check_1:  #531 (line in Coconut source)
            err = _coconut_match_set_name_err  #531 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #531 (line in Coconut source)
            return parserFail(str(err))  #532 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #528 (line in Coconut source)
        if TYPE_CHECKING:  #528 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #528 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #528 (line in Coconut source)
                _coconut.match_already_handled()  #528 (line in Coconut source)
            else:  #528 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #528 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #528 (line in Coconut source)
            try: assert not _coconut.isinstance(found, (_coconut.unhandled_data_type(Right, 1)[0] or Right, _coconut.unhandled_data_type(Left, 1)[0] or Left))  #528 (line in Coconut source)
            finally: pass  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runInlineParser)  #521 (line in Coconut source)


@_coconut_tco  #535 (line in Coconut source)
def _add_range(output: T.Any, node: BlockNode, x: T.Any) -> T.Any:  #535 (line in Coconut source)
    return _coconut_tail_call_of(ranged)(output, SourceRange(tuple(_block_ranges(list(reversed(node.rootLabel.blockStartPos))))), x)  #536 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_range)  #535 (line in Coconut source)


def _block_ranges(starts: T.List[SourcePos]) -> T.List[(_coconut.typing.Tuple[SourcePos, SourcePos])]:  #539 (line in Coconut source)
    """The lines of a block, from where it starts on each, with those that go on from each other joined."""  #540 (line in Coconut source)

    def add(done: T.List[T.Any], pos: SourcePos) -> T.List[T.Any]:  #542 (line in Coconut source)
        end = SourcePos(pos.sourceName, pos.sourceLine + 1, 1)  #543 (line in Coconut source)
        return (  #544 (line in Coconut source)
            [*done[:-1], (done[-1][0], end)] if done and (pos == done[-1][1] or (pos, end) == done[-1])  #545 (line in Coconut source)
            else [*done, (pos, end)])  #546 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(add, None, lambda: {"T": lambda: T, "SourcePos": lambda: SourcePos})  #542 (line in Coconut source)


    return reduce(add, starts, [])  #549 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_ranges)  #539 (line in Coconut source)


@do  #552 (line in Coconut source)
async def renderChildren(node: BlockNode) -> BlockParser[T.List[T.Any]]:  #553 (line in Coconut source)
    """
    renderChildren :: (Monad m, IsBlock il bl) => BlockNode m il bl -> BlockParser m il bl [bl]
    """  #556 (line in Coconut source)
    output = await getBlockOutput  #557 (line in Coconut source)
    made = [(child, await bspec(child).blockConstructor(child)) for child in node.subForest]  #558 (line in Coconut source)
    return pure([addAttributes(child.rootLabel.blockAttributes, _add_range(output, child, x)) for child, x in made])  #559 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderChildren)  #552 (line in Coconut source)


@do  #562 (line in Coconut source)
async def _render_all(node: BlockNode) -> BlockParser[T.Any]:  #563 (line in Coconut source)
    """Its children, together."""  #564 (line in Coconut source)
    output = await getBlockOutput  #565 (line in Coconut source)
    children = await renderChildren(node)  #566 (line in Coconut source)
    return pure(reduce(mappend, children, noContent(output)))  #567 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_all)  #562 (line in Coconut source)


@do  #570 (line in Coconut source)
async def _render_text(make: _coconut.typing.Callable[[T.Any, T.Any], T.Any], node: BlockNode) -> BlockParser[T.Any]:  #571 (line in Coconut source)
    """What make does with the type to parse to, and the inlines in node."""  #572 (line in Coconut source)
    output = await getBlockOutput  #573 (line in Coconut source)
    inlines = await runInlineParser(getBlockText(node))  #574 (line in Coconut source)
    return pure(make(output, inlines))  #575 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_text)  #570 (line in Coconut source)


@_coconut_tco  #578 (line in Coconut source)
def _made(make: _coconut.typing.Callable[[T.Any], T.Any]) -> BlockParser[T.Any]:  #578 (line in Coconut source)
    return _coconut_tail_call_of(getBlockOutput.__fmap__)(make)  #578 (line in Coconut source)


#: docSpec :: (Monad m, IsBlock il bl, Monoid bl) => BlockSpec m il bl
#: -- the whole document
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_made)  #578 (line in Coconut source)


docSpec = BlockSpec("Doc", parserZero, _render_all, blockCanContain=const(True), blockContinue=_always_continue)  #583 (line in Coconut source)


# Definitions of what links refer to, which are at the start of paragraphs:


@_coconut_tco  #589 (line in Coconut source)
def _render_definitions(node: BlockNode) -> BlockParser[T.Any]:  #589 (line in Coconut source)
    return _coconut_tail_call_of(_made)(lambda output: reduce(mappend, (  #590 (line in Coconut source)
        ranged(output, place, addAttributes(info.linkAttributes, referenceLinkDefinition(  #591 (line in Coconut source)
            output, name, (info.linkDestination, info.linkTitle))))  #592 (line in Coconut source)
        for (place, name), info in node.rootLabel.blockData)  #594 (line in Coconut source)
        , noContent(output)))  #595 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_definitions)  #589 (line in Coconut source)


refLinkDefSpec = BlockSpec("ReferenceLinkDefinition", parserZero, _render_definitions)  #598 (line in Coconut source)


@do  #601 (line in Coconut source)
async def linkReferenceDef(attributes: Parsec[Attributes]) -> Parsec[(_coconut.typing.Tuple[(_coconut.typing.Tuple[SourceRange, str]), LinkInfo])]:  #602 (line in Coconut source)
    """
    linkReferenceDef :: Monad m => ParsecT [Tok] s m Attributes -> ParsecT [Tok] s m ((SourceRange, Text), LinkInfo)
    -- where a definition such as `[label]: /url "title"` is, its label, and what that refers to
    """  #606 (line in Coconut source)
    start = await getPosition  #607 (line in Coconut source)
    name = await pLinkLabel  #608 (line in Coconut source)
    await guard_(name.strip())  #609 (line in Coconut source)
    await symbol(":")  #610 (line in Coconut source)
    await optional(whitespace)  #611 (line in Coconut source)
    pos = await getPosition  #612 (line in Coconut source)
    target = await pLinkDestination  #613 (line in Coconut source)
    title, added = await option(([], ()), try_(_title_and_attributes(attributes)))  #614 (line in Coconut source)
    end = await getPosition  #615 (line in Coconut source)
    await lineEnd.__fmap__(const(())).__alt__(eof)  #616 (line in Coconut source)
    return pure(((SourceRange(((start, end),)), name), LinkInfo(unEntity(target), unEntity(title), added, Just(pos))))  #617 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(linkReferenceDef)  #601 (line in Coconut source)


@do  #620 (line in Coconut source)
async def _title_and_attributes(attributes: Parsec[Attributes]) -> Parsec[(_coconut.typing.Tuple[T.List[Tok], Attributes])]:  #621 (line in Coconut source)
    title = await option([], try_(whitespace.__bind__(lambda _: pLinkTitle)))  #622 (line in Coconut source)
    await skipSpaces  #623 (line in Coconut source)
    added = await option((), attributes)  #624 (line in Coconut source)
    await skipSpaces  #625 (line in Coconut source)
    await atLineEnd  #626 (line in Coconut source)
    return pure((title, added))  #627 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_title_and_attributes)  #620 (line in Coconut source)


@do  #630 (line in Coconut source)
async def _definitions(attributes: Parsec[Attributes]) -> Parsec[(_coconut.typing.Tuple[T.List[T.Any], T.List[Tok]])]:  #631 (line in Coconut source)
    first = await lookAhead(anyTok)  #632 (line in Coconut source)
    await setPosition(first.tokPos)  #633 (line in Coconut source)
    found = await many1(try_(linkReferenceDef(attributes)))  #634 (line in Coconut source)
    rest = T.cast(T.List[Tok], await getInput)  #635 (line in Coconut source)
    return pure((found, rest))  #636 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_definitions)  #630 (line in Coconut source)


@do  #639 (line in Coconut source)
async def extractReferenceLinks(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[_coconut.typing.Optional[BlockNode], _coconut.typing.Optional[BlockNode]])]:  #640 (line in Coconut source)
    """
    extractReferenceLinks :: (Monad m, IsBlock il bl) =>
      BlockNode m il bl -> BlockParser m il bl (Maybe (BlockNode m il bl), Maybe (BlockNode m il bl))
    -- a paragraph without the definitions at its start, and those, if there are any
    """  #645 (line in Coconut source)
    toks = getBlockText(node)  #646 (line in Coconut source)
    if not toks or toks[0].tokContents != "[":  #647 (line in Coconut source)
        return pure((node, None))  #648 (line in Coconut source)
    st = await getState  #649 (line in Coconut source)
    _coconut_case_match_to_2 = runParser(_definitions(choice(st.attributeParsers)), st, "", toks)  #650 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #651 (line in Coconut source)
    if TYPE_CHECKING:  #651 (line in Coconut source)
        _coconut_match_set_name_found = _coconut_sentinel  #651 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #651 (line in Coconut source)
        found = _coconut_sentinel  #651 (line in Coconut source)
        rest = _coconut_sentinel  #651 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Right):  #651 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #651 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #651 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_temp_3[0]  #651 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #651 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_4[0]  #651 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_4[1]  #651 (line in Coconut source)
                _coconut_case_match_check_2 = True  #651 (line in Coconut source)
    if _coconut_case_match_check_2:  #651 (line in Coconut source)
        found = _coconut_match_set_name_found  #651 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #651 (line in Coconut source)
    if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #651 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((found, rest)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #651 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #651 (line in Coconut source)
        await updateState(lambda st: st._replace(referenceMap=reduce(  #652 (line in Coconut source)
            lambda refs, item: insertReference(item[0][1], item[1], refs), found, st.referenceMap)))  #653 (line in Coconut source)
        starts = node.rootLabel.blockStartPos  #655 (line in Coconut source)
        defined = [pos for pos in starts if not rest or posLT(pos, rest[0].tokPos)]  #656 (line in Coconut source)
        return pure((  #657 (line in Coconut source)
            _with_data(  #658 (line in Coconut source)
                node, blockLines=[rest,], blockStartPos=starts[:len(starts) - len(defined)]  #659 (line in Coconut source)
            ) if rest else None,  #660 (line in Coconut source)
            Node(node.rootLabel._replace(  #661 (line in Coconut source)
                blockLines=[], blockStartPos=defined, blockData=found, blockSpec=refLinkDefSpec), [])))  #662 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #665 (line in Coconut source)
        return pure((node, None))  #666 (line in Coconut source)


# Paragraphs:



if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractReferenceLinks)  #639 (line in Coconut source)


@lazy  #672 (line in Coconut source)
@do  #673 (line in Coconut source)
async def _paragraph_start() -> BlockParser[BlockStartResult]:  #674 (line in Coconut source)
    await _not_in_paragraph  #675 (line in Coconut source)
    await skipSpaces  #676 (line in Coconut source)
    pos = await getPosition  #677 (line in Coconut source)
    await notFollowedBy(lineEnd)  #678 (line in Coconut source)
    await addNodeToStack(_new_node(paraSpec, pos))  #679 (line in Coconut source)
    return pure(BlockStartMatch())  #680 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paragraph_start)  #672 (line in Coconut source)


@do  #683 (line in Coconut source)
async def _paragraph_continue(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #684 (line in Coconut source)
    await skipSpaces  #685 (line in Coconut source)
    pos = await getPosition  #686 (line in Coconut source)
    await notFollowedBy(lineEnd)  #687 (line in Coconut source)
    return pure((pos, node))  #688 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paragraph_continue)  #683 (line in Coconut source)


@do  #691 (line in Coconut source)
async def _paragraph_end(child: BlockNode, parent: BlockNode) -> BlockParser[BlockNode]:  #692 (line in Coconut source)
    text, definitions = await extractReferenceLinks(child)  #693 (line in Coconut source)
    if definitions is None:  #694 (line in Coconut source)
        return defaultFinalizer(child, parent)  #695 (line in Coconut source)
    return pure(_with_children(parent, [*([] if text is None else [text,]), definitions, *parent.subForest]))  #696 (line in Coconut source)


#: paraSpec :: (Monad m, IsBlock il bl) => BlockSpec m il bl

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paragraph_end)  #691 (line in Coconut source)


paraSpec = BlockSpec(  #700 (line in Coconut source)
    "Paragraph",  #701 (line in Coconut source)
    _paragraph_start,  #702 (line in Coconut source)
    _coconut_partial(_render_text, paragraph),  #703 (line in Coconut source)
    anyBlockStart,  #704 (line in Coconut source)
    blockContainsLines=True,  #705 (line in Coconut source)
    blockParagraph=True,  #706 (line in Coconut source)
    blockContinue=lambda node: lookAhead(try_(_paragraph_continue(node))),  #707 (line in Coconut source)
    blockFinalize=_paragraph_end)  #708 (line in Coconut source)

#: plainSpec :: (Monad m, IsBlock il bl) => BlockSpec m il bl
#: -- a paragraph in a tight list
plainSpec = paraSpec._replace(blockConstructor=_coconut_partial(_render_text, plain))  #713 (line in Coconut source)


# Attributes, for the next block:


@lazy  #719 (line in Coconut source)
@do  #720 (line in Coconut source)
async def _some_attributes() -> BlockParser[(_coconut.typing.Tuple[SourcePos, Attributes])]:  #721 (line in Coconut source)
    st = await getState  #722 (line in Coconut source)
    await guard_(st.attributeParsers)  #723 (line in Coconut source)
    await nonindentSpaces  #724 (line in Coconut source)
    pos = await getPosition  #725 (line in Coconut source)
    attributes = await choice(st.attributeParsers)  #726 (line in Coconut source)
    await skipSpaces  #727 (line in Coconut source)
    await atLineEnd  #728 (line in Coconut source)
    return pure((pos, attributes))  #729 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_some_attributes)  #719 (line in Coconut source)


@lazy  #732 (line in Coconut source)
@do  #733 (line in Coconut source)
async def _attributes_start() -> BlockParser[BlockStartResult]:  #734 (line in Coconut source)
    await _not_in_paragraph  #735 (line in Coconut source)
    pos, attributes = await _some_attributes  #736 (line in Coconut source)
    await addNodeToStack(_new_node(attributeSpec, pos, blockData=attributes))  #737 (line in Coconut source)
    return pure(BlockStartMatch())  #738 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attributes_start)  #732 (line in Coconut source)


@_coconut_tco  #741 (line in Coconut source)
def _attributes_continue(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #741 (line in Coconut source)
    if TYPE_CHECKING:  #742 (line in Coconut source)
        _coconut_lambda_0 = (  #743 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #742 (line in Coconut source)
            (pos, _with_data(node, blockData=node.rootLabel.blockData + more)))) for  #743 (line in Coconut source)
            [pos, more] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #742 (line in Coconut source)
    else:  #742 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #742 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #742 (line in Coconut source)
            _coconut_match_check_0 = False  #742 (line in Coconut source)
            if TYPE_CHECKING:  #742 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_sentinel  #742 (line in Coconut source)
                _coconut_match_set_name_more = _coconut_sentinel  #742 (line in Coconut source)
                pos = _coconut_sentinel  #742 (line in Coconut source)
                more = _coconut_sentinel  #742 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #743 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #742 (line in Coconut source)
            if _coconut_match_args_len == 1:  #742 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #742 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #742 (line in Coconut source)
                    _coconut_match_set_name_pos = _coconut_match_temp_5[0]  #742 (line in Coconut source)
                    _coconut_match_set_name_more = _coconut_match_temp_5[1]  #742 (line in Coconut source)
                    if not _coconut_match_kwargs:  #742 (line in Coconut source)
                        _coconut_match_check_0 = True  #742 (line in Coconut source)
            if _coconut_match_check_0:  #742 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #742 (line in Coconut source)
                more = _coconut_match_set_name_more  #742 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #742 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'try_(_some_attributes).__fmap__(def ((pos, more)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #742 (line in Coconut source)
            if _coconut_match_check_0 is False:  #742 (line in Coconut source)
                raise _coconut_FunctionMatchError('try_(_some_attributes).__fmap__(def ((pos, more)) => (', _coconut_match_args, _coconut_match_kwargs)  #742 (line in Coconut source)
            return ((pos, _with_data(node, blockData=node.rootLabel.blockData + more)))  #743 (line in Coconut source)

    return _coconut_tail_call_of(try_(_some_attributes).__fmap__)(((lambda _coconut_lambda_arg_0: ([((  #742 (line in Coconut source)
        (pos, _with_data(node, blockData=node.rootLabel.blockData + more)))) for  #743 (line in Coconut source)
        [pos, more] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #742 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attributes_continue)  #741 (line in Coconut source)


@_coconut_tco  #747 (line in Coconut source)
def _attributes_end(node: BlockNode, parent: BlockNode) -> BlockParser[BlockNode]:  #747 (line in Coconut source)
    return _coconut_tail_call_of(_modify(nextAttributes=node.rootLabel.blockData).__bind__)(lambda _: defaultFinalizer(node, parent))  #748 (line in Coconut source)


#: attributeSpec :: (Monad m, IsBlock il bl) => BlockSpec m il bl
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attributes_end)  #747 (line in Coconut source)


attributeSpec = BlockSpec(  #752 (line in Coconut source)
    "Attribute",  #753 (line in Coconut source)
    _attributes_start,  #754 (line in Coconut source)
    lambda _: _made(noContent),  #755 (line in Coconut source)
    lambda indent, _: indent <= 3,  #756 (line in Coconut source)
    blockContinue=_attributes_continue,  #757 (line in Coconut source)
    blockFinalize=_attributes_end)  #758 (line in Coconut source)


@do  #762 (line in Coconut source)
async def parseFinalAttributes(needs_space: bool, toks: T.List[Tok]) -> BlockParser[(_coconut.typing.Tuple[T.List[Tok], Attributes])]:  #763 (line in Coconut source)
    """
    parseFinalAttributes :: Monad m => Bool -> [Tok] -> BlockParser m il bl ([Tok], Attributes)
    -- toks without the attributes at its end, and those
    """  #767 (line in Coconut source)
    st = await getState  #768 (line in Coconut source)
    if not st.attributeParsers:  #769 (line in Coconut source)
        return pure((toks, ()))  #770 (line in Coconut source)

    @do  #772 (line in Coconut source)
    async def attributes() -> Parsec[Attributes]:  #773 (line in Coconut source)
        await (whitespace if needs_space else optional(whitespace))  #774 (line in Coconut source)
        found = await choice(st.attributeParsers)  #775 (line in Coconut source)
        await optional(whitespace)  #776 (line in Coconut source)
        await eof  #777 (line in Coconut source)
        return pure(found)  #778 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(attributes, None, lambda: {"Parsec": lambda: Parsec, "Attributes": lambda: Attributes})  #772 (line in Coconut source)


    ending = try_(attributes())  #780 (line in Coconut source)
    parser = many(notFollowedBy(ending).__bind__(lambda _: anyTok)).__bind__(  #781 (line in Coconut source)
        lambda rest: option((), ending).__fmap__(lambda found: (rest, found)))  #782 (line in Coconut source)
    return pure((either)(const((toks, ())), ident, runParser(parser, st, "heading contents", toks)))  #784 (line in Coconut source)


# Headings:



if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFinalAttributes)  #762 (line in Coconut source)


@_coconut_tco  #790 (line in Coconut source)
def _heading_end(node: BlockNode, parent: BlockNode) -> BlockParser[BlockNode]:  #790 (line in Coconut source)
    if TYPE_CHECKING:  #791 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(defaultFinalizer(_with_data(  #791 (line in Coconut source)
            node, blockAttributes=node.rootLabel.blockAttributes + attributes, blockLines=[toks,])  #792 (line in Coconut source)
            , parent)) for  #793 (line in Coconut source)
            [toks, attributes] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #791 (line in Coconut source)
    else:  #791 (line in Coconut source)
        @_coconut_tco  #791 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #791 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #791 (line in Coconut source)
            _coconut_match_check_1 = False  #791 (line in Coconut source)
            if TYPE_CHECKING:  #791 (line in Coconut source)
                _coconut_match_set_name_toks = _coconut_sentinel  #791 (line in Coconut source)
                _coconut_match_set_name_attributes = _coconut_sentinel  #791 (line in Coconut source)
                toks = _coconut_sentinel  #791 (line in Coconut source)
                attributes = _coconut_sentinel  #791 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #791 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #791 (line in Coconut source)
            if _coconut_match_args_len == 1:  #791 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #791 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2):  #791 (line in Coconut source)
                    _coconut_match_set_name_toks = _coconut_match_temp_6[0]  #791 (line in Coconut source)
                    _coconut_match_set_name_attributes = _coconut_match_temp_6[1]  #791 (line in Coconut source)
                    if not _coconut_match_kwargs:  #791 (line in Coconut source)
                        _coconut_match_check_1 = True  #791 (line in Coconut source)
            if _coconut_match_check_1:  #791 (line in Coconut source)
                toks = _coconut_match_set_name_toks  #791 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #791 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #791 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'parseFinalAttributes(True, getBlockText(node)).__bind__(def ((toks, attributes)) => defaultFinalizer(_with_data(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #791 (line in Coconut source)
            if _coconut_match_check_1 is False:  #791 (line in Coconut source)
                raise _coconut_FunctionMatchError('parseFinalAttributes(True, getBlockText(node)).__bind__(def ((toks, attributes)) => defaultFinalizer(_with_data(', _coconut_match_args, _coconut_match_kwargs)  #791 (line in Coconut source)
            return _coconut_tail_call_of(defaultFinalizer)(_with_data(  #791 (line in Coconut source)
                node, blockAttributes=node.rootLabel.blockAttributes + attributes, blockLines=[toks,])  #792 (line in Coconut source)
                , parent)  #793 (line in Coconut source)

    return _coconut_tail_call_of(parseFinalAttributes(True, getBlockText(node)).__bind__)(((lambda _coconut_lambda_arg_0: ([(defaultFinalizer(_with_data(  #791 (line in Coconut source)
        node, blockAttributes=node.rootLabel.blockAttributes + attributes, blockLines=[toks,])  #792 (line in Coconut source)
        , parent)) for  #793 (line in Coconut source)
        [toks, attributes] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))  #791 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_heading_end)  #790 (line in Coconut source)


@_coconut_tco  #796 (line in Coconut source)
def _render_heading(node: BlockNode) -> BlockParser[T.Any]:  #796 (line in Coconut source)
    return _coconut_tail_call_of(_render_text)(lambda output, inlines: heading(output, node.rootLabel.blockData, inlines), node)  #797 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_heading)  #796 (line in Coconut source)


def _without_closing_hashes(toks: T.List[Tok]) -> T.List[Tok]:  #800 (line in Coconut source)
    """What a heading says, without the "#"s that can be at its end."""  #801 (line in Coconut source)
    stripped = _strip_spaces(toks)  #802 (line in Coconut source)
    before = list(reversed(list(dropwhile(_coconut_partial(isSymbol, "#"), reversed(stripped)))))  #803 (line in Coconut source)
    return (  #804 (line in Coconut source)
        [] if not before  #805 (line in Coconut source)
        else before if len(before) == len(stripped)  #806 (line in Coconut source)
        else before[:-1] if (isinstance)(before[-1].tokType, Spaces)  #807 (line in Coconut source)
        else toks)  #809 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_closing_hashes)  #800 (line in Coconut source)


@_coconut_tco  #813 (line in Coconut source)
def _strip_spaces(toks: T.List[Tok]) -> T.List[Tok]:  #813 (line in Coconut source)
    while True:  #813 (line in Coconut source)
        if not (toks and (isinstance)(toks[-1].tokType, Spaces)):  #814 (line in Coconut source)
            return toks  #814 (line in Coconut source)
        try:  #814 (line in Coconut source)
            _coconut_tre_check_0 = _strip_spaces is _coconut_recursive_func_0  #814 (line in Coconut source)
        except _coconut.NameError:  #814 (line in Coconut source)
            _coconut_tre_check_0 = False  #814 (line in Coconut source)
        if _coconut_tre_check_0:  #814 (line in Coconut source)
            (toks,) = (toks[:-1],)  #814 (line in Coconut source)
            continue  #814 (line in Coconut source)
        else:  #814 (line in Coconut source)
            return _coconut_tail_call_of(_strip_spaces)(toks[:-1])  #814 (line in Coconut source)
        return None  #813 (line in Coconut source)


_coconut_recursive_func_0 = _strip_spaces  #813 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_strip_spaces)  #813 (line in Coconut source)


@lazy  #818 (line in Coconut source)
@do  #819 (line in Coconut source)
async def _atx_start() -> BlockParser[BlockStartResult]:  #820 (line in Coconut source)
    await nonindentSpaces  #821 (line in Coconut source)
    pos = await getPosition  #822 (line in Coconut source)
    level = len(await symbols("#"))  #823 (line in Coconut source)
    await guard_(1 <= level <= 6)  #824 (line in Coconut source)
    await spaceTok.__fmap__(const(())).__alt__(atLineEnd)  #825 (line in Coconut source)
    await skipSpaces  #826 (line in Coconut source)
    raw = await takeWhileTok(lambda tok: not (isinstance)(tok.tokType, LineEnd))  #827 (line in Coconut source)
    await addNodeToStack(_new_node(atxHeadingSpec, pos, blockData=level, blockLines=[_without_closing_hashes(raw),]))  #828 (line in Coconut source)
    return pure(BlockStartMatch())  #829 (line in Coconut source)


#: atxHeadingSpec :: (Monad m, IsBlock il bl) => BlockSpec m il bl
#: -- a line that starts with "#"

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_atx_start)  #818 (line in Coconut source)


atxHeadingSpec = BlockSpec(  #834 (line in Coconut source)
    "ATXHeading", _atx_start, _render_heading, _coconut_partial(nonindentedStart, [Symbol("#"),]), blockFinalize=_heading_end)  #835 (line in Coconut source)


@lazy  #839 (line in Coconut source)
@do  #840 (line in Coconut source)
async def _setext_start() -> BlockParser[BlockStartResult]:  #841 (line in Coconut source)
    before = await _tip  #842 (line in Coconut source)
    await guard_(bspec(before).blockParagraph)  #843 (line in Coconut source)
    await nonindentSpaces  #844 (line in Coconut source)
    pos = await getPosition  #845 (line in Coconut source)
    level = await many1(symbol("-")).__fmap__(const(2)).__alt__(many1(symbol("=")).__fmap__(const(1)))  #846 (line in Coconut source)
    await skipSpaces  #847 (line in Coconut source)
    await atLineEnd  #848 (line in Coconut source)
    text, definitions = await extractReferenceLinks(before)  #849 (line in Coconut source)
    st = await getState  #850 (line in Coconut source)
    outer, *rest = st.nodeStack[1:]  #851 (line in Coconut source)
    await _modify(nodeStack=[  #852 (line in Coconut source)
        outer if definitions is None else _with_children(outer, [definitions, *outer.subForest]), *rest])  #853 (line in Coconut source)
    await guard_(text is not None)  #855 (line in Coconut source)
    node = T.cast(BlockNode, text)  #856 (line in Coconut source)
    await addNodeToStack(Node(node.rootLabel._replace(  #857 (line in Coconut source)
        blockSpec=setextHeadingSpec, blockData=level, blockStartPos=[*node.rootLabel.blockStartPos, pos]), []))  #858 (line in Coconut source)
    return pure(BlockStartMatch())  #860 (line in Coconut source)


#: setextHeadingSpec :: (Monad m, IsBlock il bl) => BlockSpec m il bl
#: -- a paragraph with a line of "=" or "-" below it

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_setext_start)  #839 (line in Coconut source)


setextHeadingSpec = BlockSpec(  #865 (line in Coconut source)
    "SetextHeading",  #866 (line in Coconut source)
    _setext_start,  #867 (line in Coconut source)
    _render_heading,  #868 (line in Coconut source)
    _coconut_partial(nonindentedStart, [Symbol("-"), Symbol("=")]),  #869 (line in Coconut source)
    blockContainsLines=True,  #870 (line in Coconut source)
    blockFinalize=_heading_end)  #871 (line in Coconut source)


# Quotes:


@do  #878 (line in Coconut source)
async def _quote_marker(space: BlockParser[T.Any]) -> BlockParser[SourcePos]:  #879 (line in Coconut source)
    await nonindentSpaces  #880 (line in Coconut source)
    pos = await getPosition  #881 (line in Coconut source)
    await symbol(">")  #882 (line in Coconut source)
    await space  #883 (line in Coconut source)
    return pure(pos)  #884 (line in Coconut source)


#: blockQuoteSpec :: (Monad m, IsBlock il bl) => BlockSpec m il bl

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quote_marker)  #878 (line in Coconut source)


blockQuoteSpec = BlockSpec(  #888 (line in Coconut source)
    "BlockQuote",  #889 (line in Coconut source)
    _quote_marker(gobbleUpToSpaces(1)).__bind__(  #890 (line in Coconut source)
        lambda pos: addNodeToStack(_new_node(blockQuoteSpec, pos)).__fmap__(const(BlockStartMatch()))),  #891 (line in Coconut source)
    lambda node: _render_all(node).__fmap__(blockQuote),  #893 (line in Coconut source)
    _coconut_partial(nonindentedStart, [Symbol(">"),]),  #894 (line in Coconut source)
    const(True),  #895 (line in Coconut source)
    blockContinue=lambda node: try_(_quote_marker(gobbleUpToSpaces(1))).__fmap__(lambda pos: (pos, node)))  #896 (line in Coconut source)


# Lists:


class ListData(_coconut.typing.NamedTuple("ListData", [("listType", 'ListType'), ("listSpacing", 'ListSpacing')])):  #903 (line in Coconut source)
    __slots__ = ()  #903 (line in Coconut source)
    _coconut_is_data = True  #903 (line in Coconut source)
    __match_args__ = ('listType', 'listSpacing')  #903 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #903 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #903 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #903 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #903 (line in Coconut source)
    def __eq__(self, other):  #903 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #903 (line in Coconut source)
    def __hash__(self):  #903 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #903 (line in Coconut source)
    if not TYPE_CHECKING:  #903 (line in Coconut source)
        listType: ListType  #903 (line in Coconut source)
        listSpacing: ListSpacing  #903 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #903 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #903 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #903 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #903 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #903 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (listType, listSpacing,) = _coconut.data_field_getters(2)  #903 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #903 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('listType', 'listSpacing'))  #903 (line in Coconut source)

class ListItemData(_coconut.typing.NamedTuple("ListItemData", [("listItemType", 'ListType'), ("listItemIndent", 'int'), ("listItemBlanksInside", 'bool'), ("listItemBlanksAtEnd", 'bool')])):  #905 (line in Coconut source)
    __slots__ = ()  #905 (line in Coconut source)
    _coconut_is_data = True  #905 (line in Coconut source)
    __match_args__ = ('listItemType', 'listItemIndent', 'listItemBlanksInside', 'listItemBlanksAtEnd')  #905 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #905 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #905 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #905 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #905 (line in Coconut source)
    def __eq__(self, other):  #905 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #905 (line in Coconut source)
    def __hash__(self):  #905 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #905 (line in Coconut source)
    if not TYPE_CHECKING:  #905 (line in Coconut source)
        listItemType: ListType  #905 (line in Coconut source)
        listItemIndent: int  #905 (line in Coconut source)
        listItemBlanksInside: bool  #905 (line in Coconut source)
        listItemBlanksAtEnd: bool  #905 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #905 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #905 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #905 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #905 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #905 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (listItemType, listItemIndent, listItemBlanksInside, listItemBlanksAtEnd,) = _coconut.data_field_getters(4)  #905 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #905 (line in Coconut source)
    def __new__(cls,  #905 (line in Coconut source)
        listItemType: ListType, listItemIndent: int, listItemBlanksInside: bool=False, listItemBlanksAtEnd: bool=False):  #906 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (listItemType, listItemIndent, listItemBlanksInside, listItemBlanksAtEnd))  #905 (line in Coconut source)
    if not TYPE_CHECKING:  #905 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1]}  #905 (line in Coconut source)
        _field_defaults = {"listItemBlanksInside": __new__.__defaults__[0], "listItemBlanksAtEnd": __new__.__defaults__[1]}  #905 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('listItemType', 'listItemIndent', 'listItemBlanksInside', 'listItemBlanksAtEnd'))  #905 (line in Coconut source)


#: getParentListType :: Monad m => BlockParser m il bl (Maybe ListType)
#: -- the type of the list that an item would go in
getParentListType: BlockParser[Maybe[ListType]] = _tip.__fmap__(  #912 (line in Coconut source)
    lambda node: Just(node.rootLabel.blockData.listType) if _is_type("List", node) else nothing)  #913 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #912 (line in Coconut source)


#: bulletListMarker :: Monad m => BlockParser m il bl ListType
bulletListMarker: BlockParser[ListType] = satisfyTok(lambda tok: tok.tokContents in ("-", "*", "+")).__fmap__(  #918 (line in Coconut source)
    lambda tok: BulletList(tok.tokContents))  #919 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #918 (line in Coconut source)


#: orderedListMarker :: Monad m => BlockParser m il bl ListType
orderedListMarker: BlockParser[ListType] = satisfyWord(  #924 (line in Coconut source)
    lambda word: word.isascii() and word.isdigit() and len(word) < 10  #925 (line in Coconut source)
    ).__bind__(lambda tok: (  #926 (line in Coconut source)
    symbol(".").__fmap__(const(Period())).__alt__(symbol(")").__fmap__(const(OneParen())))  #927 (line in Coconut source)
    .__fmap__(lambda delimiter: OrderedList(int(tok.tokContents), Decimal(), delimiter))))  #928 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #924 (line in Coconut source)


if TYPE_CHECKING:  #932 (line in Coconut source)
    def _same_list(ours: ListType, theirs: ListType) -> bool:  #932 (line in Coconut source)
        """Whether an item of the second type can go in a list of the first."""  #932 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, BulletList, 'BulletList', 1)  # type: _coconut_matched_fields  #935 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, OrderedList, 'OrderedList', 3)  # type: _coconut_matched_fields  #936 (line in Coconut source)
        if _coconut.isinstance(ours, BulletList) and _coconut.isinstance(theirs, BulletList):  #935 (line in Coconut source)
            _coconut_case_a_0 = _coconut.fields_of(BulletList)(ours)[0]  #935 (line in Coconut source)
            _coconut_case_b_0 = _coconut.fields_of(BulletList)(theirs)[0]  #935 (line in Coconut source)
            return _coconut_case_a_0 == _coconut_case_b_0  #935 (line in Coconut source)
        if _coconut.isinstance(ours, OrderedList) and _coconut.isinstance(theirs, OrderedList):  #936 (line in Coconut source)
            _coconut_case_a_1 = _coconut.fields_of(OrderedList)(ours)[1]  #936 (line in Coconut source)
            d1 = _coconut.fields_of(OrderedList)(ours)[2]  #936 (line in Coconut source)
            start = _coconut.fields_of(OrderedList)(theirs)[0]  #936 (line in Coconut source)
            _coconut_case_b_1 = _coconut.fields_of(OrderedList)(theirs)[1]  #936 (line in Coconut source)
            d2 = _coconut.fields_of(OrderedList)(theirs)[2]  #936 (line in Coconut source)
            return d1 == d2 and (_coconut_case_a_1 == _coconut_case_b_1 or start in (1, 5, 10, 50, 100, 500, 1000) and {_coconut_case_a_1, _coconut_case_b_1} in (  #937 (line in Coconut source)
                {LowerAlpha(), LowerRoman()}, {UpperAlpha(), UpperRoman()}))  #939 (line in Coconut source)
        return False  #941 (line in Coconut source)


else:  #932 (line in Coconut source)
    @_coconut_match_params('2 ours, theirs', {"ours": 'ListType', "theirs": 'ListType', "return": 'bool'})  #932 (line in Coconut source)
    def _same_list(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #932 (line in Coconut source)
        """Whether an item of the second type can go in a list of the first."""  #932 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #932 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #932 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #932 (line in Coconut source)
        if not _coconut_match_check_2:  #935 (line in Coconut source)
            if _coconut_match_args_len == 2:  #935 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #935 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #935 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_7, BulletList)) and (_coconut.isinstance(_coconut_match_temp_8, BulletList)):  #935 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, BulletList, 'BulletList', 1)  # type: _coconut_matched_fields  #935 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, BulletList, 'BulletList', 1)  # type: _coconut_matched_fields  #935 (line in Coconut source)
                    if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_10 is not None):  #935 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_9[0]  #935 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_10[0]  #935 (line in Coconut source)
                        if not _coconut_match_kwargs:  #935 (line in Coconut source)
                            _coconut_match_check_2 = True  #935 (line in Coconut source)
            if _coconut_match_check_2:  #935 (line in Coconut source)
                a = _coconut_match_set_name_a  #935 (line in Coconut source)
                b = _coconut_match_set_name_b  #935 (line in Coconut source)

                return a == b  #935 (line in Coconut source)

        if not _coconut_match_check_2:  #936 (line in Coconut source)
            if _coconut_match_args_len == 2:  #936 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #936 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #936 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_11, OrderedList)) and (_coconut.isinstance(_coconut_match_temp_12, OrderedList)):  #936 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_11, OrderedList, 'OrderedList', 3)  # type: _coconut_matched_fields  #936 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, OrderedList, 'OrderedList', 3)  # type: _coconut_matched_fields  #936 (line in Coconut source)
                    if (_coconut_match_temp_13 is not None) and (_coconut_match_temp_14 is not None):  #936 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_13[1]  #936 (line in Coconut source)
                        _coconut_match_set_name_d1 = _coconut_match_temp_13[2]  #936 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_14[0]  #936 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_14[1]  #936 (line in Coconut source)
                        _coconut_match_set_name_d2 = _coconut_match_temp_14[2]  #936 (line in Coconut source)
                        if not _coconut_match_kwargs:  #936 (line in Coconut source)
                            _coconut_match_check_2 = True  #936 (line in Coconut source)
            if _coconut_match_check_2:  #936 (line in Coconut source)
                a = _coconut_match_set_name_a  #936 (line in Coconut source)
                d1 = _coconut_match_set_name_d1  #936 (line in Coconut source)
                start = _coconut_match_set_name_start  #936 (line in Coconut source)
                b = _coconut_match_set_name_b  #936 (line in Coconut source)
                d2 = _coconut_match_set_name_d2  #936 (line in Coconut source)

                return d1 == d2 and (a == b or start in (1, 5, 10, 50, 100, 500, 1000) and {a, b} in (  #937 (line in Coconut source)
                    {LowerAlpha(), LowerRoman()}, {UpperAlpha(), UpperRoman()}))  #939 (line in Coconut source)

        if not _coconut_match_check_2:  #941 (line in Coconut source)
            if _coconut_match_args_len == 2:  #941 (line in Coconut source)
                if not _coconut_match_kwargs:  #941 (line in Coconut source)
                    _coconut_match_check_2 = True  #941 (line in Coconut source)
            if _coconut_match_check_2:  #941 (line in Coconut source)

                return False  #941 (line in Coconut source)



        if _coconut_match_check_2 is False:  #932 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _same_list:', _coconut_match_args, _coconut_match_kwargs)  #932 (line in Coconut source)




if TYPE_CHECKING:  #944 (line in Coconut source)
    def _can_interrupt(kind: ListType) -> bool:  #944 (line in Coconut source)
        """Whether a list of this type can come right after a paragraph's line."""  #944 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #944 (line in Coconut source)
            if _coconut.isinstance(kind, _coconut.unhandled_data_type(BulletList, 1)[0] or BulletList) or _coconut.isinstance(kind, _coconut.unhandled_data_type(OrderedList, 3)[0] or OrderedList):  #944 (line in Coconut source)
                pass  #944 (line in Coconut source)
            else:  #944 (line in Coconut source)
                _coconut.match_must_be_total(kind)  #944 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, BulletList, 'BulletList', 1)  # type: _coconut_matched_fields  #947 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, OrderedList, 'OrderedList', 3)  # type: _coconut_matched_fields  #948 (line in Coconut source)
        if _coconut.isinstance(kind, BulletList):  #947 (line in Coconut source)
            return True  #947 (line in Coconut source)
        if _coconut.isinstance(kind, OrderedList):  #948 (line in Coconut source)
            start = _coconut.fields_of(OrderedList)(kind)[0]  #948 (line in Coconut source)
            _coconut_case_kind_0 = _coconut.fields_of(OrderedList)(kind)[1]  #948 (line in Coconut source)
            return start == 1 and _coconut_case_kind_0 == Decimal()  #948 (line in Coconut source)


        raise _coconut.NotImplementedError  #944 (line in Coconut source)
else:  #944 (line in Coconut source)
    @_coconut_match_params('1 kind', {"kind": 'ListType', "return": 'bool'})  #944 (line in Coconut source)
    def _can_interrupt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #944 (line in Coconut source)
        """Whether a list of this type can come right after a paragraph's line."""  #944 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #944 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #944 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #944 (line in Coconut source)
        if not _coconut_match_check_3:  #947 (line in Coconut source)
            if _coconut_match_args_len == 1:  #947 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #947 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, BulletList):  #947 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, BulletList, 'BulletList', 1)  # type: _coconut_matched_fields  #947 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #947 (line in Coconut source)
                        if not _coconut_match_kwargs:  #947 (line in Coconut source)
                            _coconut_match_check_3 = True  #947 (line in Coconut source)
            if _coconut_match_check_3:  #947 (line in Coconut source)

                return True  #947 (line in Coconut source)

        if not _coconut_match_check_3:  #948 (line in Coconut source)
            if _coconut_match_args_len == 1:  #948 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #948 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, OrderedList):  #948 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, OrderedList, 'OrderedList', 3)  # type: _coconut_matched_fields  #948 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #948 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_18[0]  #948 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_18[1]  #948 (line in Coconut source)
                        if not _coconut_match_kwargs:  #948 (line in Coconut source)
                            _coconut_match_check_3 = True  #948 (line in Coconut source)
            if _coconut_match_check_3:  #948 (line in Coconut source)
                start = _coconut_match_set_name_start  #948 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #948 (line in Coconut source)

                return start == 1 and kind == Decimal()  #948 (line in Coconut source)



        if _coconut_match_check_3 is False:  #944 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _can_interrupt:', _coconut_match_args, _coconut_match_kwargs)  #944 (line in Coconut source)




@do  #951 (line in Coconut source)
async def _item_marker(marker: BlockParser[ListType]) -> BlockParser[(_coconut.typing.Tuple[SourcePos, ListItemData])]:  #952 (line in Coconut source)
    """Where a list's item starts, its type, and how far the rest of it is indented."""  #953 (line in Coconut source)
    start = await getPosition  #954 (line in Coconut source)
    await gobbleUpToSpaces(3)  #955 (line in Coconut source)
    pos = await getPosition  #956 (line in Coconut source)
    kind = await marker  #957 (line in Coconut source)
    end = await getPosition  #958 (line in Coconut source)
    await lookAhead(whitespace)  #959 (line in Coconut source)
    spaces = await choice([  #960 (line in Coconut source)
        try_(gobbleUpToSpaces(4).__bind__(lambda n: notFollowedBy(whitespace).__fmap__(const(n)))),  #961 (line in Coconut source)
        gobbleSpaces(1),  #962 (line in Coconut source)
        lookAhead(lineEnd).__fmap__(const(1))])  #963 (line in Coconut source)
    return pure((pos, ListItemData(kind, end.sourceColumn - start.sourceColumn + spaces)))  #965 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_item_marker)  #951 (line in Coconut source)


@do  #968 (line in Coconut source)
async def _add_item(lists: BlockSpec, items: BlockSpec, pos: SourcePos, item: T.Any) -> BlockParser[Unit]:  #969 (line in Coconut source)
    """Opens an item, in a new list if this isn't one that it can go in."""  #970 (line in Coconut source)
    tip = await _tip  #971 (line in Coconut source)
    if bspec(tip).blockParagraph:  #972 (line in Coconut source)
        await guard_(_can_interrupt(item.listItemType))  #973 (line in Coconut source)
        await notFollowedBy(blankLine)  #974 (line in Coconut source)
    if not (_is_type(lists.blockType, tip) and _same_list(tip.rootLabel.blockData.listType, item.listItemType)):  #975 (line in Coconut source)
        await addNodeToStack(_new_node(lists, pos, blockData=ListData(item.listItemType, TightList())))  #976 (line in Coconut source)
    return addNodeToStack(_new_node(items, pos, blockData=item))  #977 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_item)  #968 (line in Coconut source)


def listItemSpec(marker: BlockParser[ListType]) -> BlockSpec:  #980 (line in Coconut source)
    """
    listItemSpec :: (Monad m, IsBlock il bl) => BlockParser m il bl ListType -> BlockSpec m il bl
    -- the items of lists, given a parser of what they start with
    """  #984 (line in Coconut source)

    @do  #986 (line in Coconut source)
    async def start() -> BlockParser[BlockStartResult]:  #987 (line in Coconut source)
        pos, item = await _item_marker(marker)  #988 (line in Coconut source)
        await _add_item(listSpec, spec, pos, item)  #989 (line in Coconut source)
        return pure(BlockStartMatch())  #990 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(start, None, lambda: {"BlockParser": lambda: BlockParser, "BlockStartResult": lambda: BlockStartResult})  #986 (line in Coconut source)


    spec = BlockSpec(  #992 (line in Coconut source)
        "ListItem",  #993 (line in Coconut source)
        start(),  #994 (line in Coconut source)
        _render_all,  #995 (line in Coconut source)
        lambda indent, _: indent <= 3,  #996 (line in Coconut source)
        const(True),  #997 (line in Coconut source)
        blockContinue=_item_continue,  #998 (line in Coconut source)
        blockFinalize=_item_end)  #999 (line in Coconut source)
    return spec  #1001 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listItemSpec)  #980 (line in Coconut source)


@do  #1004 (line in Coconut source)
async def _item_continue(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #1005 (line in Coconut source)
    pos = await getPosition  #1006 (line in Coconut source)
# (an item that starts with a blank line can't have a second one)
    if not (node.rootLabel.blockBlanks and not node.subForest) and (  #1008 (line in Coconut source)
        await option(False, gobbleSpaces(node.rootLabel.blockData.listItemIndent).__fmap__(const(True)))):  #1009 (line in Coconut source)
        return pure((pos, node))  #1011 (line in Coconut source)
    await lookAhead(blankLine)  #1012 (line in Coconut source)
    return pure((pos, node))  #1013 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_item_continue)  #1004 (line in Coconut source)


def _runs(lines: T.List[int]) -> int:  #1016 (line in Coconut source)
    """How many groups of consecutive lines there are."""  #1017 (line in Coconut source)
    return len({n + i for i, n in enumerate(lines)})  #1018 (line in Coconut source)


# (which is the one that this is on, at the end of a document that doesn't end
#  with a newline: commonmark-0.4 would say that a blank line before that is the
#  item's last one, so the list would be tight)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_runs)  #1016 (line in Coconut source)


_last_line: BlockParser[int] = getPosition.__bind__(lambda pos: (  #1024 (line in Coconut source)
    option(1, eof.__fmap__(const(0 if pos.sourceColumn > 1 else 1))).__fmap__(_coconut_left_section(_coconut_minus, pos.sourceLine))))  #1025 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1024 (line in Coconut source)


@do  #1029 (line in Coconut source)
async def _item_end(node: BlockNode, parent: BlockNode) -> BlockParser[BlockNode]:  #1030 (line in Coconut source)
    lists = [child.rootLabel.blockBlanks for child in node.subForest if bspec(child).blockType in ("List", "TaskList")]  #1031 (line in Coconut source)
    blanks = sorted(set(flatten([node.rootLabel.blockBlanks, *lists])), reverse=True)  #1032 (line in Coconut source)
    last = await _last_line  #1033 (line in Coconut source)
    at_end = bool(blanks) and blanks[0] >= last  #1034 (line in Coconut source)
    groups = _runs(blanks)  #1035 (line in Coconut source)
    item = node.rootLabel.blockData._replace(  #1036 (line in Coconut source)
        listItemBlanksInside=groups > 1 or groups == 1 and not at_end, listItemBlanksAtEnd=at_end)  #1037 (line in Coconut source)
    return defaultFinalizer(_with_data(node, blockData=item), parent)  #1039 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_item_end)  #1029 (line in Coconut source)


@_coconut_tco  #1042 (line in Coconut source)
def tightened(node: BlockNode) -> BlockNode:  #1042 (line in Coconut source)
    """A block whose paragraphs are plain text."""  #1043 (line in Coconut source)
    return _coconut_tail_call_of(_with_children)(node, [  #1044 (line in Coconut source)
        _with_data(child, blockSpec=plainSpec) if _is_type("Paragraph", child) else child for child in node.subForest])  #1045 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tightened)  #1042 (line in Coconut source)


@do  #1049 (line in Coconut source)
async def _list_end(node: BlockNode, parent: BlockNode) -> BlockParser[BlockNode]:  #1050 (line in Coconut source)
    items = [child.rootLabel.blockData for child in node.subForest]  #1051 (line in Coconut source)
    loose = any(map(((lambda _coconut_obj: _coconut_obj.listItemBlanksInside) if TYPE_CHECKING else _coconut.operator.attrgetter("listItemBlanksInside")), items)) or any(map(((lambda _coconut_obj: _coconut_obj.listItemBlanksAtEnd) if TYPE_CHECKING else _coconut.operator.attrgetter("listItemBlanksAtEnd")), items[1:]))  #1052 (line in Coconut source)
    last = await _last_line  #1053 (line in Coconut source)
    blanks = node.rootLabel.blockBlanks  #1054 (line in Coconut source)
    ended = bool(items) and items[0].listItemBlanksAtEnd and blanks[:1] != [last,]  #1055 (line in Coconut source)
    return defaultFinalizer(_with_children(  #1056 (line in Coconut source)
        _with_data(  #1057 (line in Coconut source)
            node,  #1058 (line in Coconut source)
            blockData=node.rootLabel.blockData._replace(listSpacing=LooseList() if loose else TightList()),  #1059 (line in Coconut source)
            blockBlanks=[last, *blanks] if ended else blanks),  #1060 (line in Coconut source)
        list(node.subForest) if loose else list(map(tightened, node.subForest)))  #1062 (line in Coconut source)
        , parent)  #1063 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list_end)  #1049 (line in Coconut source)


@do  #1066 (line in Coconut source)
async def _render_list(node: BlockNode) -> BlockParser[T.Any]:  #1067 (line in Coconut source)
    output = await getBlockOutput  #1068 (line in Coconut source)
    items = await renderChildren(node)  #1069 (line in Coconut source)
    found = node.rootLabel.blockData  #1070 (line in Coconut source)
    return pure(list_(output, found.listType, found.listSpacing, items))  #1071 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_list)  #1066 (line in Coconut source)


listSpec = BlockSpec(  #1074 (line in Coconut source)
    "List",  #1075 (line in Coconut source)
    parserZero,  #1076 (line in Coconut source)
    _render_list,  #1077 (line in Coconut source)
    blockCanContain=lambda spec: spec.blockType == "ListItem",  #1078 (line in Coconut source)
    blockContinue=_always_continue,  #1079 (line in Coconut source)
    blockFinalize=_list_end)  #1080 (line in Coconut source)


# Lines:


@lazy  #1087 (line in Coconut source)
@do  #1088 (line in Coconut source)
async def _break_start() -> BlockParser[BlockStartResult]:  #1089 (line in Coconut source)
    await nonindentSpaces  #1090 (line in Coconut source)
    pos = await getPosition  #1091 (line in Coconut source)
    first = await satisfyTok(lambda tok: tok.tokContents in ("-", "_", "*"))  #1092 (line in Coconut source)
    rest = await takeWhileTok(lambda tok: (isinstance)(tok.tokType, Spaces) or tok.tokContents == first.tokContents)  #1093 (line in Coconut source)
    await guard_(sum((not (isinstance)(tok.tokType, Spaces) for tok in rest)) >= 2)  #1094 (line in Coconut source)
    return option(None, atLineEnd.__fmap__(const(True))).__bind__(lambda ended: (  #1095 (line in Coconut source)
        getPosition.__fmap__(BlockStartNoMatchBefore) if ended is None  #1096 (line in Coconut source)
        else addNodeToStack(_new_node(thematicBreakSpec, pos)).__fmap__(const(BlockStartMatch()))))  #1097 (line in Coconut source)


#: thematicBreakSpec :: (Monad m, IsBlock il bl) => BlockSpec m il bl

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_break_start)  #1087 (line in Coconut source)


thematicBreakSpec = BlockSpec(  #1102 (line in Coconut source)
    "ThematicBreak",  #1103 (line in Coconut source)
    _break_start,  #1104 (line in Coconut source)
    lambda _: _made(thematicBreak),  #1105 (line in Coconut source)
    _coconut_partial(nonindentedStart, [Symbol("-"), Symbol("_"), Symbol("*")]))  #1106 (line in Coconut source)


# Code:


@lazy  #1113 (line in Coconut source)
@do  #1114 (line in Coconut source)
async def _indented_start() -> BlockParser[BlockStartResult]:  #1115 (line in Coconut source)
    await _not_in_paragraph  #1116 (line in Coconut source)
    st = await getState  #1117 (line in Coconut source)
    await guard_(not st.maybeLazy)  #1118 (line in Coconut source)
    await gobbleSpaces(4)  #1119 (line in Coconut source)
    pos = await getPosition  #1120 (line in Coconut source)
    await notFollowedBy(blankLine)  #1121 (line in Coconut source)
    await addNodeToStack(_new_node(indentedCodeSpec, pos))  #1122 (line in Coconut source)
    return pure(BlockStartMatch())  #1123 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indented_start)  #1113 (line in Coconut source)


@_coconut_tco  #1126 (line in Coconut source)
def _indented_continue(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #1126 (line in Coconut source)
    return _coconut_tail_call_of(gobbleSpaces(4).__fmap__(const(())).__alt__(  #1127 (line in Coconut source)
        try_(skipSpaces.__bind__(lambda _: lookAhead(lineEnd)).__fmap__(const(())))  #1128 (line in Coconut source)
        ).__bind__)(lambda _: getPosition.__fmap__(lambda pos: (pos, node)))  #1129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indented_continue)  #1126 (line in Coconut source)


def _is_blank(toks: T.List[Tok]) -> bool:  #1132 (line in Coconut source)
    return all(((isinstance)(tok.tokType, (Spaces, LineEnd)) for tok in toks))  #1132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_blank)  #1132 (line in Coconut source)


@_coconut_tco  #1135 (line in Coconut source)
def _indented_end(node: BlockNode, parent: BlockNode) -> BlockParser[BlockNode]:  #1135 (line in Coconut source)
    _coconut_where_blanks_0 = len(list(takewhile(_is_blank, node.rootLabel.blockLines)))  #1139 (line in Coconut source)


#: indentedCodeSpec :: (Monad m, IsBlock il bl) => BlockSpec m il bl
    return _coconut_tail_call_of(defaultFinalizer)(_with_data(  #1136 (line in Coconut source)
        node, blockLines=node.rootLabel.blockLines[_coconut_where_blanks_0:], blockStartPos=node.rootLabel.blockStartPos[_coconut_where_blanks_0:])  #1137 (line in Coconut source)
        , parent)  #1138 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indented_end)  #1135 (line in Coconut source)


indentedCodeSpec = BlockSpec(  #1143 (line in Coconut source)
    "IndentedCode",  #1144 (line in Coconut source)
    _indented_start,  #1145 (line in Coconut source)
    lambda node: _made(lambda output: codeBlock(output, "", untokenize(getBlockText(node)))),  #1146 (line in Coconut source)
    lambda indent, _: indent >= 4,  #1147 (line in Coconut source)
    blockContainsLines=True,  #1148 (line in Coconut source)
    blockContinue=_indented_continue,  #1149 (line in Coconut source)
    blockFinalize=_indented_end)  #1150 (line in Coconut source)

class FencedData(_coconut.typing.NamedTuple("FencedData", [("fence", 'str'), ("fenceLength", 'int'), ("fenceIndent", 'int'), ("fenceInfo", 'str'), ("fenceAttributes", 'Attributes')])):  #1153 (line in Coconut source)
    __slots__ = ()  #1153 (line in Coconut source)
    _coconut_is_data = True  #1153 (line in Coconut source)
    __match_args__ = ('fence', 'fenceLength', 'fenceIndent', 'fenceInfo', 'fenceAttributes')  #1153 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1153 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1153 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1153 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1153 (line in Coconut source)
    def __eq__(self, other):  #1153 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1153 (line in Coconut source)
    def __hash__(self):  #1153 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1153 (line in Coconut source)
    if not TYPE_CHECKING:  #1153 (line in Coconut source)
        fence: str  #1153 (line in Coconut source)
        fenceLength: int  #1153 (line in Coconut source)
        fenceIndent: int  #1153 (line in Coconut source)
        fenceInfo: str  #1153 (line in Coconut source)
        fenceAttributes: Attributes  #1153 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1153 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1153 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1153 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1153 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1153 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fence, fenceLength, fenceIndent, fenceInfo, fenceAttributes,) = _coconut.data_field_getters(5)  #1153 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1153 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fence', 'fenceLength', 'fenceIndent', 'fenceInfo', 'fenceAttributes'))  #1153 (line in Coconut source)


@lazy  #1156 (line in Coconut source)
@do  #1157 (line in Coconut source)
async def _fenced_start() -> BlockParser[BlockStartResult]:  #1158 (line in Coconut source)
    before = await getPosition  #1159 (line in Coconut source)
    await nonindentSpaces  #1160 (line in Coconut source)
    pos = await getPosition  #1161 (line in Coconut source)
    ticks = await many1(symbol("`")).__alt__(many1(symbol("~")))  #1162 (line in Coconut source)
    await guard_(len(ticks) >= 3)  #1163 (line in Coconut source)
    fence = ticks[0].tokContents  #1164 (line in Coconut source)
    await skipSpaces  #1165 (line in Coconut source)
    info = await many(pEscapedSymbol.__alt__(satisfyTok(  #1166 (line in Coconut source)
        lambda tok: not (isinstance)(tok.tokType, LineEnd) and (fence != "`" or tok.tokContents != "`"))))  #1167 (line in Coconut source)
    await atLineEnd  #1169 (line in Coconut source)
    toks, attributes = await parseFinalAttributes(False, tokenize("info string", unEntity(info).strip()))  #1170 (line in Coconut source)
    found = FencedData(fence, len(ticks), pos.sourceColumn - before.sourceColumn, untokenize(toks), attributes)  #1171 (line in Coconut source)
    await addNodeToStack(_new_node(fencedCodeSpec, pos, blockData=found))  #1172 (line in Coconut source)
    return pure(BlockStartMatch())  #1173 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fenced_start)  #1156 (line in Coconut source)


@do  #1176 (line in Coconut source)
async def _fence_end(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #1177 (line in Coconut source)
    await nonindentSpaces  #1178 (line in Coconut source)
    pos = await getPosition  #1179 (line in Coconut source)
    ticks = await symbols(node.rootLabel.blockData.fence)  #1180 (line in Coconut source)
    await guard_(len(ticks) >= node.rootLabel.blockData.fenceLength)  #1181 (line in Coconut source)
    await skipSpaces  #1182 (line in Coconut source)
    await atLineEnd  #1183 (line in Coconut source)
    await endOfBlock  #1184 (line in Coconut source)
    return pure((pos, node))  #1185 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fence_end)  #1176 (line in Coconut source)


@do  #1188 (line in Coconut source)
async def _fenced_line(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #1189 (line in Coconut source)
    pos = await getPosition  #1190 (line in Coconut source)
    await gobbleUpToSpaces(node.rootLabel.blockData.fenceIndent)  #1191 (line in Coconut source)
    return pure((pos, node))  #1192 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fenced_line)  #1188 (line in Coconut source)


@_coconut_tco  #1195 (line in Coconut source)
def _render_fenced(node: BlockNode) -> BlockParser[T.Any]:  #1195 (line in Coconut source)
    _coconut_where_found_0: FencedData = node.rootLabel.blockData  #1199 (line in Coconut source)


#: fencedCodeSpec :: (Monad m, IsBlock il bl) => BlockSpec m il bl
    return _coconut_tail_call_of(_made)(lambda output: addAttributes(_coconut_where_found_0.fenceAttributes, codeBlock(  #1196 (line in Coconut source)
        output, _coconut_where_found_0.fenceInfo, untokenize(getBlockText(node)[1:]))))  #1197 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_fenced)  #1195 (line in Coconut source)


fencedCodeSpec = BlockSpec(  #1203 (line in Coconut source)
    "FencedCode",  #1204 (line in Coconut source)
    _fenced_start,  #1205 (line in Coconut source)
    _render_fenced,  #1206 (line in Coconut source)
    _coconut_partial(nonindentedStart, [Symbol("`"), Symbol("~")]),  #1207 (line in Coconut source)
    blockContainsLines=True,  #1208 (line in Coconut source)
    blockContinue=lambda node: try_(_fence_end(node)).__alt__(_fenced_line(node)))  #1209 (line in Coconut source)


# HTML, whose blocks CommonMark has seven kinds of, that start and end differently:


_verbatim = ("script", "pre", "style", "textarea")  #1216 (line in Coconut source)

_block_tags = frozenset("""
    address article aside base basefont blockquote body caption center col colgroup dd details dialog dir div dl dt
    fieldset figcaption figure footer form frame frameset h1 h2 h3 h4 h5 h6 head header hr html iframe legend li link
    main menu menuitem nav noframes ol optgroup option p param search section summary table tbody td tfoot th thead
    title tr track ul
""".split())  #1223 (line in Coconut source)


def _symbols_of(text: str) -> BlockParser[T.Any]:  #1226 (line in Coconut source)
    return reduce(lambda p, q: p.__bind__(lambda _: q), map(symbol, text))  #1226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_symbols_of)  #1226 (line in Coconut source)


_after_name: BlockParser[T.Any] = choice([spaceTok, symbol(">"), lookAhead(lineEnd)])  #1229 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1229 (line in Coconut source)


@lazy  #1232 (line in Coconut source)
@do  #1233 (line in Coconut source)
async def _whole_tag() -> BlockParser[T.Any]:  #1234 (line in Coconut source)
    toks = await htmlOpenTag.__alt__(htmlClosingTag)  #1235 (line in Coconut source)
    await guard_(not any(((isinstance)(tok.tokType, LineEnd) for tok in toks)))  #1236 (line in Coconut source)
    await skipSpaces  #1237 (line in Coconut source)
    return lookAhead(lineEnd)  #1238 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_whole_tag)  #1232 (line in Coconut source)


_html_starts: T.List[BlockParser[T.Any]] = list(map(try_, [  #1241 (line in Coconut source)
    satisfyWord(_coconut_partial(isOneOfCI, _verbatim)).__bind__(lambda _: _after_name),  #1242 (line in Coconut source)
    _symbols_of("!--"),  #1243 (line in Coconut source)
    symbol("?"),  #1244 (line in Coconut source)
    symbol("!").__bind__(lambda _: satisfyWord(lambda word: word[0].isascii() and word[0].isalpha())),  #1245 (line in Coconut source)
    _symbols_of("![").__bind__(lambda _: satisfyWord((_coconut_complex_partial(_coconut.operator.eq, {1: "CDATA"}, 2, ())))).__bind__(lambda _: symbol("[")),  #1246 (line in Coconut source)
    optional(symbol("/")).__bind__(lambda _: satisfyWord(_coconut_partial(isOneOfCI, _block_tags))).__bind__(  #1247 (line in Coconut source)
        lambda _: _after_name.__alt__(_symbols_of("/>"))),  #1248 (line in Coconut source)
    _whole_tag]))  #1250 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1241 (line in Coconut source)


@_coconut_tco  #1254 (line in Coconut source)
def _skip_to(ending: BlockParser[T.Any]) -> BlockParser[Unit]:  #1254 (line in Coconut source)
    return _coconut_tail_call_of(try_)(skipManyTill(satisfyTok(lambda tok: not (isinstance)(tok.tokType, LineEnd)), try_(ending)))  #1255 (line in Coconut source)


# (the last two kinds go on until a blank line)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_skip_to)  #1254 (line in Coconut source)


_html_ends: T.List[BlockParser[Unit]] = list(map(_skip_to, [  #1259 (line in Coconut source)
    _symbols_of("</").__bind__(lambda _: satisfyWord(_coconut_partial(isOneOfCI, _verbatim))).__bind__(lambda _: symbol(">")),  #1260 (line in Coconut source)
    _symbols_of("-->"),  #1261 (line in Coconut source)
    _symbols_of("?>"),  #1262 (line in Coconut source)
    symbol(">"),  #1263 (line in Coconut source)
    _symbols_of("]]>")]))  #1264 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1259 (line in Coconut source)


@lazy  #1268 (line in Coconut source)
@do  #1269 (line in Coconut source)
async def _html_line() -> BlockParser[int]:  #1270 (line in Coconut source)
    """The first line of a block of HTML, and what kind it is, or 0 if it also ends there."""  #1271 (line in Coconut source)
    await nonindentSpaces  #1272 (line in Coconut source)
    await symbol("<")  #1273 (line in Coconut source)
    kind = await lookAhead(choice([p.__fmap__(const(n)) for n, p in enumerate(_html_starts, 1)]))  #1274 (line in Coconut source)
    finished = await option(False, _html_ends[kind - 1].__fmap__(const(True)) if kind <= 5 else parserZero)  #1275 (line in Coconut source)
    if kind == 7:  #1276 (line in Coconut source)
        await _not_in_paragraph  #1277 (line in Coconut source)
    await takeWhileTok(lambda tok: not (isinstance)(tok.tokType, LineEnd))  #1278 (line in Coconut source)
    return pure(0 if finished else kind)  #1279 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_html_line)  #1268 (line in Coconut source)


@lazy  #1282 (line in Coconut source)
@do  #1283 (line in Coconut source)
async def _html_start() -> BlockParser[BlockStartResult]:  #1284 (line in Coconut source)
    pos = await getPosition  #1285 (line in Coconut source)
    kind, toks = await withRaw(_html_line)  #1286 (line in Coconut source)
    await addNodeToStack(_new_node(rawHtmlSpec, pos, blockData=kind, blockLines=[toks,]))  #1287 (line in Coconut source)
    return pure(BlockStartMatch())  #1288 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_html_start)  #1282 (line in Coconut source)


@do  #1291 (line in Coconut source)
async def _html_continue(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #1292 (line in Coconut source)
    pos = await getPosition  #1293 (line in Coconut source)
    kind = node.rootLabel.blockData  #1294 (line in Coconut source)
    await guard_(kind)  #1295 (line in Coconut source)
    if kind >= 6:  #1296 (line in Coconut source)
        await notFollowedBy(blankLine)  #1297 (line in Coconut source)
        return pure((pos, node))  #1298 (line in Coconut source)
    if not await option(False, lookAhead(_html_ends[kind - 1]).__fmap__(const(True))):  #1299 (line in Coconut source)
        return pure((pos, node))  #1300 (line in Coconut source)
    await endOfBlock  #1301 (line in Coconut source)
    toks = await takeWhileTok(lambda tok: not (isinstance)(tok.tokType, LineEnd))  #1302 (line in Coconut source)
    ending = await option([], lookAhead(lineEnd).__fmap__(lambda tok: [tok,]))  #1303 (line in Coconut source)
    return pure((pos, _with_data(node, blockData=0, blockLines=[toks + ending, *node.rootLabel.blockLines])))  #1304 (line in Coconut source)


#: rawHtmlSpec :: (Monad m, IsBlock il bl) => BlockSpec m il bl

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_html_continue)  #1291 (line in Coconut source)


rawHtmlSpec = BlockSpec(  #1308 (line in Coconut source)
    "RawHTML",  #1309 (line in Coconut source)
    _html_start,  #1310 (line in Coconut source)
    lambda node: _made(lambda output: rawBlock(output, Format("html"), untokenize(getBlockText(node)))),  #1311 (line in Coconut source)
    _coconut_partial(nonindentedStart, [Symbol("<"),]),  #1312 (line in Coconut source)
    blockContainsLines=True,  #1313 (line in Coconut source)
    blockContinue=lambda node: try_(_html_continue(node)))  #1314 (line in Coconut source)

#: defaultBlockSpecs :: (Monad m, IsBlock il bl) => [BlockSpec m il bl]
defaultBlockSpecs: T.List[BlockSpec] = [  #1318 (line in Coconut source)
    indentedCodeSpec,  #1319 (line in Coconut source)
    fencedCodeSpec,  #1320 (line in Coconut source)
    blockQuoteSpec,  #1321 (line in Coconut source)
    atxHeadingSpec,  #1322 (line in Coconut source)
    setextHeadingSpec,  #1323 (line in Coconut source)
    thematicBreakSpec,  #1324 (line in Coconut source)
    listItemSpec(bulletListMarker.__alt__(orderedListMarker)),  #1325 (line in Coconut source)
    rawHtmlSpec,  #1326 (line in Coconut source)
    attributeSpec]  #1327 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1318 (line in Coconut source)


__all__ = [  #1331 (line in Coconut source)
    "BlockStartResult",  #1332 (line in Coconut source)
    "anyBlockStart",  #1333 (line in Coconut source)
    "noBlockStart",  #1334 (line in Coconut source)
    "nonindentedStart",  #1335 (line in Coconut source)
    "defaultFinalizer",  #1336 (line in Coconut source)
    "BlockSpec",  #1337 (line in Coconut source)
    "BlockData",  #1338 (line in Coconut source)
    "defBlockData",  #1339 (line in Coconut source)
    "BPState",  #1340 (line in Coconut source)
    "getBlockOutput",  #1341 (line in Coconut source)
    "bspec",  #1342 (line in Coconut source)
    "mkBlockParser",  #1343 (line in Coconut source)
    "collapseNodeStack",  #1344 (line in Coconut source)
    "endOfBlock",  #1345 (line in Coconut source)
    "addNodeToStack",  #1346 (line in Coconut source)
    "interruptsParagraph",  #1347 (line in Coconut source)
    "getBlockText",  #1348 (line in Coconut source)
    "removeIndent",  #1349 (line in Coconut source)
    "runInlineParser",  #1350 (line in Coconut source)
    "renderChildren",  #1351 (line in Coconut source)
    "docSpec",  #1352 (line in Coconut source)
    "refLinkDefSpec",  #1353 (line in Coconut source)
    "linkReferenceDef",  #1354 (line in Coconut source)
    "extractReferenceLinks",  #1355 (line in Coconut source)
    "paraSpec",  #1356 (line in Coconut source)
    "plainSpec",  #1357 (line in Coconut source)
    "attributeSpec",  #1358 (line in Coconut source)
    "parseFinalAttributes",  #1359 (line in Coconut source)
    "atxHeadingSpec",  #1360 (line in Coconut source)
    "setextHeadingSpec",  #1361 (line in Coconut source)
    "blockQuoteSpec",  #1362 (line in Coconut source)
    "ListData",  #1363 (line in Coconut source)
    "ListItemData",  #1364 (line in Coconut source)
    "getParentListType",  #1365 (line in Coconut source)
    "bulletListMarker",  #1366 (line in Coconut source)
    "orderedListMarker",  #1367 (line in Coconut source)
    "listItemSpec",  #1368 (line in Coconut source)
    "tightened",  #1369 (line in Coconut source)
    "listSpec",  #1370 (line in Coconut source)
    "thematicBreakSpec",  #1371 (line in Coconut source)
    "indentedCodeSpec",  #1372 (line in Coconut source)
    "FencedData",  #1373 (line in Coconut source)
    "fencedCodeSpec",  #1374 (line in Coconut source)
    "rawHtmlSpec",  #1375 (line in Coconut source)
    "defaultBlockSpecs",  #1376 (line in Coconut source)
    "BlockParser",  #1377 (line in Coconut source)
    "BlockNode",  #1378 (line in Coconut source)
    "BlockStartMatch",  #1379 (line in Coconut source)
    "BlockStartNoMatchBefore"]  #1380 (line in Coconut source)
