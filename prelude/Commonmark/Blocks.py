#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd4b18e0f

# Compiled with Coconut version 3.4.0-post_dev38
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
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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
from prelude.Commonmark.ReferenceMap import LinkInfo  #21 (line in Coconut source)
from prelude.Commonmark.ReferenceMap import ReferenceMap  #21 (line in Coconut source)
from prelude.Commonmark.ReferenceMap import emptyReferenceMap  #21 (line in Coconut source)
from prelude.Commonmark.ReferenceMap import insertReference  #21 (line in Coconut source)
from prelude.Commonmark.Tag import htmlClosingTag  #27 (line in Coconut source)
from prelude.Commonmark.Tag import htmlOpenTag  #27 (line in Coconut source)
from prelude.Commonmark.Tokens import LineEnd  #28 (line in Coconut source)
from prelude.Commonmark.Tokens import Spaces  #28 (line in Coconut source)
from prelude.Commonmark.Tokens import Symbol  #28 (line in Coconut source)
from prelude.Commonmark.Tokens import Tok  #28 (line in Coconut source)
from prelude.Commonmark.Tokens import TokType  #28 (line in Coconut source)
from prelude.Commonmark.Tokens import posEq  #28 (line in Coconut source)
from prelude.Commonmark.Tokens import posLT  #28 (line in Coconut source)
from prelude.Commonmark.Tokens import tokenize  #28 (line in Coconut source)
from prelude.Commonmark.Tokens import untokenize  #28 (line in Coconut source)
from prelude.Commonmark.TokParsers import anyTok  #39 (line in Coconut source)
from prelude.Commonmark.TokParsers import atLineEnd  #39 (line in Coconut source)
from prelude.Commonmark.TokParsers import blankLine  #39 (line in Coconut source)
from prelude.Commonmark.TokParsers import gobbleSpaces  #39 (line in Coconut source)
from prelude.Commonmark.TokParsers import gobbleUpToSpaces  #39 (line in Coconut source)
from prelude.Commonmark.TokParsers import guard_  #39 (line in Coconut source)
from prelude.Commonmark.TokParsers import isOneOfCI  #39 (line in Coconut source)
from prelude.Commonmark.TokParsers import isSymbol  #39 (line in Coconut source)
from prelude.Commonmark.TokParsers import lineEnd  #39 (line in Coconut source)
from prelude.Commonmark.TokParsers import nonindentSpaces  #39 (line in Coconut source)
from prelude.Commonmark.TokParsers import restOfLine  #39 (line in Coconut source)
from prelude.Commonmark.TokParsers import satisfyTok  #39 (line in Coconut source)
from prelude.Commonmark.TokParsers import satisfyWord  #39 (line in Coconut source)
from prelude.Commonmark.TokParsers import skipManyTill  #39 (line in Coconut source)
from prelude.Commonmark.TokParsers import skipSpaces  #39 (line in Coconut source)
from prelude.Commonmark.TokParsers import spaceTok  #39 (line in Coconut source)
from prelude.Commonmark.TokParsers import symbol  #39 (line in Coconut source)
from prelude.Commonmark.TokParsers import symbols  #39 (line in Coconut source)
from prelude.Commonmark.TokParsers import takeWhileTok  #39 (line in Coconut source)
from prelude.Commonmark.TokParsers import whitespace  #39 (line in Coconut source)
from prelude.Commonmark.TokParsers import withRaw  #39 (line in Coconut source)
from prelude.Commonmark.Types import Attributes  #62 (line in Coconut source)
from prelude.Commonmark.Types import BulletList  #62 (line in Coconut source)
from prelude.Commonmark.Types import Decimal  #62 (line in Coconut source)
from prelude.Commonmark.Types import Format  #62 (line in Coconut source)
from prelude.Commonmark.Types import ListSpacing  #62 (line in Coconut source)
from prelude.Commonmark.Types import ListType  #62 (line in Coconut source)
from prelude.Commonmark.Types import LooseList  #62 (line in Coconut source)
from prelude.Commonmark.Types import LowerAlpha  #62 (line in Coconut source)
from prelude.Commonmark.Types import LowerRoman  #62 (line in Coconut source)
from prelude.Commonmark.Types import OneParen  #62 (line in Coconut source)
from prelude.Commonmark.Types import OrderedList  #62 (line in Coconut source)
from prelude.Commonmark.Types import Period  #62 (line in Coconut source)
from prelude.Commonmark.Types import SourcePos  #62 (line in Coconut source)
from prelude.Commonmark.Types import SourceRange  #62 (line in Coconut source)
from prelude.Commonmark.Types import TightList  #62 (line in Coconut source)
from prelude.Commonmark.Types import UpperAlpha  #62 (line in Coconut source)
from prelude.Commonmark.Types import UpperRoman  #62 (line in Coconut source)
from prelude.Commonmark.Types import addAttributes  #62 (line in Coconut source)
from prelude.Commonmark.Types import blockQuote  #62 (line in Coconut source)
from prelude.Commonmark.Types import codeBlock  #62 (line in Coconut source)
from prelude.Commonmark.Types import heading  #62 (line in Coconut source)
from prelude.Commonmark.Types import list_  #62 (line in Coconut source)
from prelude.Commonmark.Types import noContent  #62 (line in Coconut source)
from prelude.Commonmark.Types import paragraph  #62 (line in Coconut source)
from prelude.Commonmark.Types import plain  #62 (line in Coconut source)
from prelude.Commonmark.Types import ranged  #62 (line in Coconut source)
from prelude.Commonmark.Types import rawBlock  #62 (line in Coconut source)
from prelude.Commonmark.Types import referenceLinkDefinition  #62 (line in Coconut source)
from prelude.Commonmark.Types import thematicBreak  #62 (line in Coconut source)
from prelude.Data.Tree import Node  #93 (line in Coconut source)
from prelude.Data.Tree import Tree  #93 (line in Coconut source)
from prelude.Text.Parsec import Parsec  #94 (line in Coconut source)
from prelude.Text.Parsec import ParseError  #94 (line in Coconut source)
from prelude.Text.Parsec import choice  #94 (line in Coconut source)
from prelude.Text.Parsec import eof  #94 (line in Coconut source)
from prelude.Text.Parsec import getInput  #94 (line in Coconut source)
from prelude.Text.Parsec import getParserState  #94 (line in Coconut source)
from prelude.Text.Parsec import getPosition  #94 (line in Coconut source)
from prelude.Text.Parsec import getState  #94 (line in Coconut source)
from prelude.Text.Parsec import lazy  #94 (line in Coconut source)
from prelude.Text.Parsec import lookAhead  #94 (line in Coconut source)
from prelude.Text.Parsec import many  #94 (line in Coconut source)
from prelude.Text.Parsec import many1  #94 (line in Coconut source)
from prelude.Text.Parsec import notFollowedBy  #94 (line in Coconut source)
from prelude.Text.Parsec import option  #94 (line in Coconut source)
from prelude.Text.Parsec import optional  #94 (line in Coconut source)
from prelude.Text.Parsec import parserFail  #94 (line in Coconut source)
from prelude.Text.Parsec import parserReturn  #94 (line in Coconut source)
from prelude.Text.Parsec import parserZero  #94 (line in Coconut source)
from prelude.Text.Parsec import putState  #94 (line in Coconut source)
from prelude.Text.Parsec import runParser  #94 (line in Coconut source)
from prelude.Text.Parsec import setParserState  #94 (line in Coconut source)
from prelude.Text.Parsec import setPosition  #94 (line in Coconut source)
from prelude.Text.Parsec import try_  #94 (line in Coconut source)
from prelude.Text.Parsec import updateState  #94 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #122 (line in Coconut source)
if TYPE_CHECKING:  #122 (line in Coconut source)
    BlockParser = _coconut.TypeAliasType("BlockParser", 'Parsec[_coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #122 (line in Coconut source)
else:  #122 (line in Coconut source)
    BlockParser = _coconut_type_alias('BlockParser', 'Parsec[_coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #122 (line in Coconut source)

if TYPE_CHECKING:  #123 (line in Coconut source)
    BlockNode = _coconut.TypeAliasType("BlockNode", 'Tree[BlockData]')  # type: _coconut.typing.TypeAlias  #123 (line in Coconut source)
else:  #123 (line in Coconut source)
    BlockNode = _coconut_type_alias('BlockNode', 'Tree[BlockData]', _coconut.globals())  #123 (line in Coconut source)



class _coconut_union_BlockStartResult(_coconut.union_base):  #126 (line in Coconut source)
    """
    data BlockStartResult = BlockStartMatch | BlockStartNoMatchBefore SourcePos
    -- the second is to say that no block of this type starts before then, so
    --  that it isn't looked for again and again
    """  #131 (line in Coconut source)
    __slots__ = ()  #126 (line in Coconut source)
    if TYPE_CHECKING:  #126 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[BlockStartMatch], _coconut.typing.Type[BlockStartNoMatchBefore]], ...]]'  #126 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_BlockStartResult]]'  #126 (line in Coconut source)
    else:  #126 (line in Coconut source)
        _coconut_union_variants = ('BlockStartMatch', 'BlockStartNoMatchBefore')  #126 (line in Coconut source)
_coconut.class_named(_coconut_py_str('BlockStartResult'))(_coconut_union_BlockStartResult)  #126 (line in Coconut source)
class BlockStartMatch(_coconut_union_BlockStartResult, _coconut.collections.namedtuple("BlockStartMatch", ()), _coconut.union_variant):  #132 (line in Coconut source)
    __slots__ = ()  #132 (line in Coconut source)
    _coconut_is_data = True  #132 (line in Coconut source)
    __match_args__ = ()  #132 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #132 (line in Coconut source)
    def __eq__(self, other):  #132 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #132 (line in Coconut source)
    def __hash__(self):  #132 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #132 (line in Coconut source)
    if not TYPE_CHECKING:  #132 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #132 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #132 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #132 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #132 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #132 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #132 (line in Coconut source)

class BlockStartNoMatchBefore(_coconut_union_BlockStartResult, _coconut.typing.NamedTuple("BlockStartNoMatchBefore", [("before", 'SourcePos')]), _coconut.union_variant):  #133 (line in Coconut source)
    __slots__ = ()  #133 (line in Coconut source)
    _coconut_is_data = True  #133 (line in Coconut source)
    __match_args__ = ('before',)  #133 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #133 (line in Coconut source)
    def __eq__(self, other):  #133 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #133 (line in Coconut source)
    def __hash__(self):  #133 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #133 (line in Coconut source)
    if not TYPE_CHECKING:  #133 (line in Coconut source)
        before: SourcePos  #133 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #133 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #133 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #133 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #133 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #133 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (before,) = _coconut.data_field_getters(1)  #133 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #133 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('before',))  #133 (line in Coconut source)


# The starts of blocks, by the indentation and the type of the first token:


if TYPE_CHECKING:  #126 (line in Coconut source)
    BlockStartResult = BlockStartMatch | BlockStartNoMatchBefore  #126 (line in Coconut source)
else:  #126 (line in Coconut source)
    _coconut_union_BlockStartResult.__union_variants__ = (BlockStartMatch, BlockStartNoMatchBefore)  #126 (line in Coconut source)
    _coconut_union_BlockStartResult.__union__ = _coconut_union_BlockStartResult  #126 (line in Coconut source)
    BlockStartResult = _coconut_union_BlockStartResult  #126 (line in Coconut source)

def anyBlockStart(_indent: int, _kind: TokType) -> bool:  #139 (line in Coconut source)
    """
    anyBlockStart :: Int -> TokType -> Bool
    """  #142 (line in Coconut source)
    return True  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anyBlockStart)  #139 (line in Coconut source)


def noBlockStart(_indent: int, _kind: TokType) -> bool:  #146 (line in Coconut source)
    """
    noBlockStart :: Int -> TokType -> Bool
    """  #149 (line in Coconut source)
    return False  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noBlockStart)  #146 (line in Coconut source)


def nonindentedStart(kinds: _coconut.typing.Sequence[TokType], indent: int, kind: TokType) -> bool:  #153 (line in Coconut source)
    """
    nonindentedStart :: [TokType] -> Int -> TokType -> Bool
    """  #156 (line in Coconut source)
    return indent <= 3 and kind in kinds  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonindentedStart)  #153 (line in Coconut source)


def _no_continue(_node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #160 (line in Coconut source)
    return parserZero  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_continue)  #160 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def _always_continue(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #163 (line in Coconut source)
    return _coconut_tail_call_of(getPosition.__fmap__)(lambda pos: (pos, node))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_always_continue)  #163 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def defaultFinalizer(child: BlockNode, parent: BlockNode) -> BlockParser[BlockNode]:  #166 (line in Coconut source)
    """
    defaultFinalizer :: Monad m => BlockNode m il bl -> BlockNode m il bl -> BlockParser m il bl (BlockNode m il bl)
    -- adds a block that's finished to the one that it's in
    """  #170 (line in Coconut source)
    ident_ = dict(child.rootLabel.blockAttributes).get("id")  #171 (line in Coconut source)
    added = _with_children(parent, [_closed(child), *parent.subForest])  #172 (line in Coconut source)
# (not `pure`, so that a deeply nested block is finished one step at a time)
    if ident_ is None:  #174 (line in Coconut source)
        return _coconut_tail_call_of(parserReturn)(added)  #174 (line in Coconut source)
    return _coconut_tail_call_of(updateState(  #174 (line in Coconut source)
        lambda st: st._replace(counters=st.counters | {"identifier:" + ident_: 0})  #175 (line in Coconut source)
        ).__fmap__)(const(added))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultFinalizer)  #166 (line in Coconut source)


class BlockSpec(_coconut.typing.NamedTuple("BlockSpec", [("blockType", 'str'), ("blockStart", 'BlockParser[BlockStartResult]'), ("blockConstructor", '_coconut.typing.Callable[[BlockNode], BlockParser[T.Any]]'), ("blockCanStart", '_coconut.typing.Callable[[int, TokType], bool]'), ("blockCanContain", '_coconut.typing.Callable[[BlockSpec], bool]'), ("blockContainsLines", 'bool'), ("blockParagraph", 'bool'), ("blockContinue", '_coconut.typing.Callable[[BlockNode], BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]]'), ("blockFinalize", '_coconut.typing.Callable[[BlockNode, BlockNode], BlockParser[BlockNode]]')])):  #179 (line in Coconut source)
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
    """  #206 (line in Coconut source)
    __slots__ = ()  #179 (line in Coconut source)
    _coconut_is_data = True  #179 (line in Coconut source)
    __match_args__ = ('blockType', 'blockStart', 'blockConstructor', 'blockCanStart', 'blockCanContain', 'blockContainsLines', 'blockParagraph', 'blockContinue', 'blockFinalize')  #179 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #179 (line in Coconut source)
    def __eq__(self, other):  #179 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #179 (line in Coconut source)
    def __hash__(self):  #179 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #179 (line in Coconut source)
    if not TYPE_CHECKING:  #179 (line in Coconut source)
        blockType: str  #179 (line in Coconut source)
        blockStart: BlockParser[BlockStartResult]  #179 (line in Coconut source)
        blockConstructor: _coconut.typing.Callable[[BlockNode], BlockParser[T.Any]]  #179 (line in Coconut source)
        blockCanStart: _coconut.typing.Callable[[int, TokType], bool]  #179 (line in Coconut source)
        blockCanContain: _coconut.typing.Callable[[BlockSpec], bool]  #179 (line in Coconut source)
        blockContainsLines: bool  #179 (line in Coconut source)
        blockParagraph: bool  #179 (line in Coconut source)
        blockContinue: _coconut.typing.Callable[[BlockNode], BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]]  #179 (line in Coconut source)
        blockFinalize: _coconut.typing.Callable[[BlockNode, BlockNode], BlockParser[BlockNode]]  #179 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #179 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #179 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #179 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #179 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (blockType, blockStart, blockConstructor, blockCanStart, blockCanContain, blockContainsLines, blockParagraph, blockContinue, blockFinalize,) = _coconut.data_field_getters(9)  #179 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #179 (line in Coconut source)
    def __new__(cls,  #179 (line in Coconut source)
        blockType: str,  #180 (line in Coconut source)
        blockStart: BlockParser[BlockStartResult],  #181 (line in Coconut source)
        blockConstructor: _coconut.typing.Callable[[BlockNode], BlockParser[T.Any]],  #182 (line in Coconut source)
        blockCanStart: _coconut.typing.Callable[[int, TokType], bool]=noBlockStart,  #183 (line in Coconut source)
        blockCanContain: _coconut.typing.Callable[[BlockSpec], bool]=const(False),  #184 (line in Coconut source)
        blockContainsLines: bool=False,  #185 (line in Coconut source)
        blockParagraph: bool=False,  #186 (line in Coconut source)
        blockContinue: _coconut.typing.Callable[[BlockNode], BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]]=_no_continue,  #187 (line in Coconut source)
        blockFinalize: _coconut.typing.Callable[[BlockNode, BlockNode], BlockParser[BlockNode]]=defaultFinalizer):  #188 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (blockType, blockStart, blockConstructor, blockCanStart, blockCanContain, blockContainsLines, blockParagraph, blockContinue, blockFinalize))  #179 (line in Coconut source)
    if not TYPE_CHECKING:  #179 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0], 4: __new__.__defaults__[1], 5: __new__.__defaults__[2], 6: __new__.__defaults__[3], 7: __new__.__defaults__[4], 8: __new__.__defaults__[5]}  #179 (line in Coconut source)
        _field_defaults = {"blockCanStart": __new__.__defaults__[0], "blockCanContain": __new__.__defaults__[1], "blockContainsLines": __new__.__defaults__[2], "blockParagraph": __new__.__defaults__[3], "blockContinue": __new__.__defaults__[4], "blockFinalize": __new__.__defaults__[5]}  #179 (line in Coconut source)

    def __repr__(self) -> str:  #207 (line in Coconut source)
        return f"<BlockSpec {self.blockType}>"  #207 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('blockType', 'blockStart', 'blockConstructor', 'blockCanStart', 'blockCanContain', 'blockContainsLines', 'blockParagraph', 'blockContinue', 'blockFinalize'))  #207 (line in Coconut source)

class BlockData(_coconut.typing.NamedTuple("BlockData", [("blockSpec", 'BlockSpec'), ("blockLines", 'T.List[T.List[Tok]]'), ("blockStartPos", 'T.List[SourcePos]'), ("blockData", 'T.Any'), ("blockBlanks", 'T.List[int]'), ("blockAttributes", 'Attributes')])):  #210 (line in Coconut source)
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
    """  #229 (line in Coconut source)


    __slots__ = ()  #210 (line in Coconut source)
    _coconut_is_data = True  #210 (line in Coconut source)
    __match_args__ = ('blockSpec', 'blockLines', 'blockStartPos', 'blockData', 'blockBlanks', 'blockAttributes')  #210 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #210 (line in Coconut source)
    def __eq__(self, other):  #210 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #210 (line in Coconut source)
    def __hash__(self):  #210 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #210 (line in Coconut source)
    if not TYPE_CHECKING:  #210 (line in Coconut source)
        blockSpec: BlockSpec  #210 (line in Coconut source)
        blockLines: T.List[T.List[Tok]]  #210 (line in Coconut source)
        blockStartPos: T.List[SourcePos]  #210 (line in Coconut source)
        blockData: T.Any  #210 (line in Coconut source)
        blockBlanks: T.List[int]  #210 (line in Coconut source)
        blockAttributes: Attributes  #210 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #210 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #210 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #210 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #210 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #210 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (blockSpec, blockLines, blockStartPos, blockData, blockBlanks, blockAttributes,) = _coconut.data_field_getters(6)  #210 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #210 (line in Coconut source)
    def __new__(cls,  #210 (line in Coconut source)
        blockSpec: BlockSpec,  #211 (line in Coconut source)
        blockLines: T.List[T.List[Tok]]=[],  #212 (line in Coconut source)
        blockStartPos: T.List[SourcePos]=[],  #213 (line in Coconut source)
        blockData: T.Any=(),  #214 (line in Coconut source)
        blockBlanks: T.List[int]=[],  #215 (line in Coconut source)
        blockAttributes: Attributes=()):  #216 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (blockSpec, blockLines, blockStartPos, blockData, blockBlanks, blockAttributes))  #210 (line in Coconut source)
    if not TYPE_CHECKING:  #210 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4]}  #210 (line in Coconut source)
        _field_defaults = {"blockLines": __new__.__defaults__[0], "blockStartPos": __new__.__defaults__[1], "blockData": __new__.__defaults__[2], "blockBlanks": __new__.__defaults__[3], "blockAttributes": __new__.__defaults__[4]}  #210 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('blockSpec', 'blockLines', 'blockStartPos', 'blockData', 'blockBlanks', 'blockAttributes'))  #210 (line in Coconut source)

def defBlockData(spec: BlockSpec) -> BlockData:  #232 (line in Coconut source)
    """
    defBlockData :: BlockSpec m il bl -> BlockData m il bl
    """  #235 (line in Coconut source)
    return BlockData(spec)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defBlockData)  #232 (line in Coconut source)


class BPState(_coconut.typing.NamedTuple("BPState", [("bpOutput", 'T.Any'), ("referenceMap", 'ReferenceMap'), ("inlineParser", '_coconut.typing.Callable[[ReferenceMap, T.List[Tok]], Either[ParseError, T.Any]]'), ("nodeStack", 'T.List[BlockNode]'), ("blockMatched", 'bool'), ("maybeLazy", 'bool'), ("maybeBlank", 'bool'), ("counters", 'frozendict[str, T.Any]'), ("failurePositions", 'frozendict[str, SourcePos]'), ("attributeParsers", 'T.List[BlockParser[Attributes]]'), ("nextAttributes", 'Attributes')])):  #239 (line in Coconut source)
    """
    data BPState m il bl
    -- the state of a BlockParser. bpOutput is the type to parse to, and the
    --  first of the nodeStack is the innermost block
    """  #256 (line in Coconut source)


#: getBlockOutput :: BlockParser m il bl (Proxy bl)
#: -- the type to parse to
    __slots__ = ()  #239 (line in Coconut source)
    _coconut_is_data = True  #239 (line in Coconut source)
    __match_args__ = ('bpOutput', 'referenceMap', 'inlineParser', 'nodeStack', 'blockMatched', 'maybeLazy', 'maybeBlank', 'counters', 'failurePositions', 'attributeParsers', 'nextAttributes')  #239 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #239 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #239 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #239 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #239 (line in Coconut source)
    def __eq__(self, other):  #239 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #239 (line in Coconut source)
    def __hash__(self):  #239 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #239 (line in Coconut source)
    if not TYPE_CHECKING:  #239 (line in Coconut source)
        bpOutput: T.Any  #239 (line in Coconut source)
        referenceMap: ReferenceMap  #239 (line in Coconut source)
        inlineParser: _coconut.typing.Callable[[ReferenceMap, T.List[Tok]], Either[ParseError, T.Any]]  #239 (line in Coconut source)
        nodeStack: T.List[BlockNode]  #239 (line in Coconut source)
        blockMatched: bool  #239 (line in Coconut source)
        maybeLazy: bool  #239 (line in Coconut source)
        maybeBlank: bool  #239 (line in Coconut source)
        counters: frozendict[str, T.Any]  #239 (line in Coconut source)
        failurePositions: frozendict[str, SourcePos]  #239 (line in Coconut source)
        attributeParsers: T.List[BlockParser[Attributes]]  #239 (line in Coconut source)
        nextAttributes: Attributes  #239 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #239 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #239 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #239 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #239 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #239 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bpOutput, referenceMap, inlineParser, nodeStack, blockMatched, maybeLazy, maybeBlank, counters, failurePositions, attributeParsers, nextAttributes,) = _coconut.data_field_getters(11)  #239 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #239 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bpOutput', 'referenceMap', 'inlineParser', 'nodeStack', 'blockMatched', 'maybeLazy', 'maybeBlank', 'counters', 'failurePositions', 'attributeParsers', 'nextAttributes'))  #239 (line in Coconut source)

getBlockOutput: BlockParser[T.Any] = getState.__fmap__(((lambda _coconut_obj: _coconut_obj.bpOutput) if TYPE_CHECKING else _coconut.operator.attrgetter("bpOutput")))  #261 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #261 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def _modify(**changes: T.Any) -> BlockParser[Unit]:  #264 (line in Coconut source)
    return _coconut_tail_call_of(updateState)(_coconut.operator.methodcaller("_replace", **changes))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_modify)  #264 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def _with_data(node: BlockNode, **changes: T.Any) -> BlockNode:  #267 (line in Coconut source)
    return _coconut_tail_call_of(node._replace)(rootLabel=node.rootLabel._replace(**changes))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_data)  #267 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def _with_children(  #271 (line in Coconut source)
    node: BlockNode,  #272 (line in Coconut source)
    children: T.List[BlockNode]  #273 (line in Coconut source)
    ) -> BlockNode:  #274 (line in Coconut source)
    return _coconut_tail_call_of(node._replace)(subForest=children)  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_children)  #271 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def _new_node(spec: BlockSpec, pos: SourcePos, **changes: T.Any) -> BlockNode:  #277 (line in Coconut source)
    return _coconut_tail_call_of(Node)(BlockData(spec, blockStartPos=[pos,], **changes), [])  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_node)  #277 (line in Coconut source)


def bspec(node: BlockNode) -> BlockSpec:  #281 (line in Coconut source)
    """
    bspec :: BlockNode m il bl -> BlockSpec m il bl
    """  #284 (line in Coconut source)
    return node.rootLabel.blockSpec  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bspec)  #281 (line in Coconut source)


def _is_type(name: str, node: BlockNode) -> bool:  #288 (line in Coconut source)
    return bspec(node).blockType == name  #288 (line in Coconut source)


#: _tip: the innermost block
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_type)  #288 (line in Coconut source)


_tip: BlockParser[BlockNode] = getState.__fmap__(lambda st: st.nodeStack[0])  #292 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #292 (line in Coconut source)


# Reading lines:


@_coconut_tco  #298 (line in Coconut source)
def mkBlockParser(  #298 (line in Coconut source)
    output: T.Any,  #299 (line in Coconut source)
    specs: _coconut.typing.Sequence[BlockSpec],  #300 (line in Coconut source)
    finalParsers: _coconut.typing.Sequence[BlockParser[T.Any]],  #301 (line in Coconut source)
    inlines: _coconut.typing.Callable[[ReferenceMap, T.List[Tok]], Either[ParseError, T.Any]],  #302 (line in Coconut source)
    attributes: T.List[BlockParser[Attributes]],  #303 (line in Coconut source)
    toks: T.List[Tok]  #304 (line in Coconut source)
    ) -> Either[ParseError, T.Any]:  #305 (line in Coconut source)
    """
    mkBlockParser :: (Monad m, IsBlock il bl) => [BlockSpec m il bl] -> [BlockParser m il bl bl]
      -> (ReferenceMap -> [Tok] -> m (Either ParseError il)) -> [BlockParser m il bl Attributes]
      -> [Tok] -> m (Either ParseError bl)
    -- first, it's given the type to parse to
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(runParser)(  #312 (line in Coconut source)
        (setPosition(toks[0].tokPos) if toks else pure(())).__bind__(  #313 (line in Coconut source)
            lambda _: _document(specs, finalParsers)),  #314 (line in Coconut source)
        BPState(  #316 (line in Coconut source)
            output,  #317 (line in Coconut source)
            emptyReferenceMap,  #318 (line in Coconut source)
            inlines,  #319 (line in Coconut source)
            [Node(BlockData(docSpec), []),],  #320 (line in Coconut source)
            False,  #321 (line in Coconut source)
            True,  #322 (line in Coconut source)
            True,  #323 (line in Coconut source)
            frozendict(),  #324 (line in Coconut source)
            frozendict(),  #325 (line in Coconut source)
            attributes, ()),  #326 (line in Coconut source)
        "source",  #329 (line in Coconut source)
        toks)  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkBlockParser)  #298 (line in Coconut source)


@_coconut_tco  #334 (line in Coconut source)
def _closed(node: BlockNode) -> BlockNode:  #334 (line in Coconut source)
    """A block that nothing more is added to, whose children have the first one first."""  #335 (line in Coconut source)
    return _coconut_tail_call_of(_with_children)(node, list(reversed(node.subForest)))  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_closed)  #334 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def _blocks_of(nodes: T.List[BlockNode]) -> _coconut.typing.Iterable[BlockNode]:  #339 (line in Coconut source)
    """All of the blocks in these, each of them before those inside of it."""  #340 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(lambda todo: (todo[0], [*todo[0].subForest, *todo[1:]]) if todo else None, nodes)  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_blocks_of)  #339 (line in Coconut source)


@do  #344 (line in Coconut source)
async def _document(  #345 (line in Coconut source)
    specs: _coconut.typing.Sequence[BlockSpec],  #346 (line in Coconut source)
    final: _coconut.typing.Sequence[BlockParser[T.Any]]  #347 (line in Coconut source)
    ) -> BlockParser[T.Any]:  #348 (line in Coconut source)
    line = _line(specs)  #349 (line in Coconut source)
    await many(lookAhead(anyTok).__bind__(lambda _: line))  #350 (line in Coconut source)
    st = await getState  #351 (line in Coconut source)
    tree = await collapseNodeStack(st.nodeStack)  #352 (line in Coconut source)
    await _modify(nodeStack=[_closed(tree),])  #353 (line in Coconut source)
    endings = [await p for p in final]  #354 (line in Coconut source)
    document = await _tip  #355 (line in Coconut source)
    body = await bspec(document).blockConstructor(document)  #356 (line in Coconut source)
    return pure(reduce(mappend, endings, body))  #357 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_document)  #344 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def _line(specs: _coconut.typing.Sequence[BlockSpec]) -> BlockParser[Unit]:  #360 (line in Coconut source)
    starts = _block_starts(specs)  #361 (line in Coconut source)

    @do  #363 (line in Coconut source)
    async def line() -> BlockParser[Unit]:  #364 (line in Coconut source)
        await _modify(  #365 (line in Coconut source)
            blockMatched=True,  #366 (line in Coconut source)
            maybeLazy=True,  #367 (line in Coconut source)
            maybeBlank=True,  #368 (line in Coconut source)
            failurePositions=frozendict())  #369 (line in Coconut source)
        before = await getState  #371 (line in Coconut source)
        matched, unmatched = await _check_continue(list(reversed(before.nodeStack)), [])  #372 (line in Coconut source)
        await updateState(lambda st: st._replace(  #373 (line in Coconut source)
            maybeLazy=st.maybeLazy  #374 (line in Coconut source)
            and bool(unmatched)  #375 (line in Coconut source)
            and bspec(unmatched[0]).blockParagraph))  #376 (line in Coconut source)
        lazily = await getState  #378 (line in Coconut source)
        if unmatched:  #379 (line in Coconut source)
            closed = await collapseNodeStack([*unmatched, matched[0]])  #380 (line in Coconut source)
            await _modify(nodeStack=[closed, *matched[1:]])  #381 (line in Coconut source)
        else:  #382 (line in Coconut source)
            await _modify(nodeStack=matched)  #383 (line in Coconut source)
        blank = await option(False, lookAhead(blankLine).__fmap__(const(True)))  #384 (line in Coconut source)
        if not blank:  #385 (line in Coconut source)
            await _start_or_go_on(starts, lazily)  #386 (line in Coconut source)
        tip = await _tip  #387 (line in Coconut source)
        if bspec(tip).blockParagraph:  #388 (line in Coconut source)
            await skipSpaces  #389 (line in Coconut source)
        pos = await getPosition  #390 (line in Coconut source)
        toks = await restOfLine  #391 (line in Coconut source)
        return updateState(  #392 (line in Coconut source)
            lambda st: st._replace(  #393 (line in Coconut source)
                nodeStack=[_with_line(st, blank, pos, toks), *st.nodeStack[1:]]))  #394 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(line, None, lambda: {"BlockParser": lambda: BlockParser, "Unit": lambda: Unit})  #363 (line in Coconut source)


    return _coconut_tail_call_of(line)()  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line)  #360 (line in Coconut source)


@_coconut_tco  #401 (line in Coconut source)
def _with_line(  #401 (line in Coconut source)
    st: BPState,  #402 (line in Coconut source)
    blank: bool,  #403 (line in Coconut source)
    pos: SourcePos,  #404 (line in Coconut source)
    toks: T.List[Tok]  #405 (line in Coconut source)
    ) -> BlockNode:  #406 (line in Coconut source)
    _coconut_where_tip_0 = st.nodeStack[0]  #412 (line in Coconut source)


    if bspec(_coconut_where_tip_0).blockContainsLines:  #408 (line in Coconut source)
        return _coconut_tail_call_of(_with_data)(_coconut_where_tip_0, blockLines=[toks, *_coconut_where_tip_0.rootLabel.blockLines])  #408 (line in Coconut source)
    if st.maybeBlank and blank:  #409 (line in Coconut source)
        return _coconut_tail_call_of(_with_data)(_coconut_where_tip_0, blockBlanks=[pos.sourceLine, *_coconut_where_tip_0.rootLabel.blockBlanks])  #409 (line in Coconut source)
    return _coconut_where_tip_0  #409 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_line)  #401 (line in Coconut source)


@do  #415 (line in Coconut source)
async def _start_or_go_on(  #416 (line in Coconut source)
    starts: BlockParser[Unit],  #417 (line in Coconut source)
    lazily: BPState  #418 (line in Coconut source)
    ) -> BlockParser[Unit]:  #419 (line in Coconut source)
    """Starts the blocks that a line does, or else goes on with a paragraph."""  #420 (line in Coconut source)
    started = await option(  #421 (line in Coconut source)
        False, starts.__bind__(lambda _: many(starts)).__fmap__(const(True)))  #422 (line in Coconut source)
    st = await getState  #424 (line in Coconut source)
    if not started and st.maybeLazy:  #425 (line in Coconut source)
# (a line that's still part of a paragraph, although it doesn't start as that would)
        pos = await getPosition  #427 (line in Coconut source)
        return putState(lazily._replace(nodeStack=[  #428 (line in Coconut source)
            _with_data(node, blockStartPos=[pos, *node.rootLabel.blockStartPos])  #429 (line in Coconut source)
            for node in lazily.nodeStack]))  #430 (line in Coconut source)
    return optional(try_(paraSpec.blockStart))  #432 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start_or_go_on)  #415 (line in Coconut source)


@_coconut_tco  #435 (line in Coconut source)
def _block_starts(specs: _coconut.typing.Sequence[BlockSpec]) -> BlockParser[Unit]:  #435 (line in Coconut source)
    """The start of any one block."""  #436 (line in Coconut source)

    @do  #438 (line in Coconut source)
    async def attempt(spec: BlockSpec) -> BlockParser[bool]:  #439 (line in Coconut source)
        """Whether this kind of block starts here."""  #440 (line in Coconut source)
        before = await getParserState  #441 (line in Coconut source)
        result = await spec.blockStart  #442 (line in Coconut source)
        _coconut_case_match_to_0 = result  #443 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #444 (line in Coconut source)
        if TYPE_CHECKING:  #444 (line in Coconut source)
            _coconut_match_set_name_pos = _coconut_sentinel  #444 (line in Coconut source)
            pos = _coconut_sentinel  #444 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, BlockStartNoMatchBefore):  #444 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is BlockStartNoMatchBefore and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, BlockStartNoMatchBefore, 'BlockStartNoMatchBefore', 1)  #444 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #444 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_match_temp_0[0]  #444 (line in Coconut source)
                _coconut_case_match_check_0 = True  #444 (line in Coconut source)
        if _coconut_case_match_check_0:  #444 (line in Coconut source)
            pos = _coconut_match_set_name_pos  #444 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #444 (line in Coconut source)
            await setParserState(before)  #445 (line in Coconut source)
            if not posEq(pos, before.statePos):  #446 (line in Coconut source)
                await updateState(  #447 (line in Coconut source)
                    lambda st: st._replace(  #448 (line in Coconut source)
                        failurePositions=st.failurePositions | {spec.blockType: pos}))  #449 (line in Coconut source)
            return pure(False)  #452 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #453 (line in Coconut source)
            return pure(True)  #454 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(attempt, None, lambda: {"BlockSpec": lambda: BlockSpec, "BlockParser": lambda: BlockParser, "bool": lambda: bool})  #438 (line in Coconut source)


    @_coconut_tco  #456 (line in Coconut source)
    def go(  #456 (line in Coconut source)
        start: SourcePos,  #457 (line in Coconut source)
        indent: int,  #458 (line in Coconut source)
        kind: TokType,  #459 (line in Coconut source)
        st: BPState,  #460 (line in Coconut source)
        i: int  #461 (line in Coconut source)
        ) -> BlockParser[Unit]:  #462 (line in Coconut source)
        spec = next((  #463 (line in Coconut source)
            (n, spec) for n, spec in enumerate(specs[i:], i)  #464 (line in Coconut source)
            if spec.blockCanStart(indent, kind) and _can_be_here(spec, st, start))  #465 (line in Coconut source)
            , None)  #466 (line in Coconut source)
        if spec is None:  #467 (line in Coconut source)
            return parserZero  #468 (line in Coconut source)
        n, found = spec  #469 (line in Coconut source)
        return _coconut_tail_call_of(option(False, try_(attempt(found))).__bind__)(  #470 (line in Coconut source)
            lambda started: pure(()) if started else go(start, indent, kind, st, n + 1))  #471 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None,  #456 (line in Coconut source)
        lambda: {"SourcePos": lambda: SourcePos,  #457 (line in Coconut source)
        "int": lambda: int,  #458 (line in Coconut source)
        "TokType": lambda: TokType,  #459 (line in Coconut source)
        "BPState": lambda: BPState,  #460 (line in Coconut source)
        "BlockParser": lambda: BlockParser, "Unit": lambda: Unit})  #462 (line in Coconut source)


    @do  #474 (line in Coconut source)
    async def start() -> BlockParser[Unit]:  #475 (line in Coconut source)
        pos = await getPosition  #476 (line in Coconut source)
        first = await _after_spaces  #477 (line in Coconut source)
        st = await getState  #478 (line in Coconut source)
        return go(  #479 (line in Coconut source)
            pos, first.tokPos.sourceColumn - pos.sourceColumn, first.tokType, st, 0)  #480 (line in Coconut source)

# (a kind that's given up on after it went on is still nothing to go on from)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(start, None, lambda: {"BlockParser": lambda: BlockParser, "Unit": lambda: Unit})  #474 (line in Coconut source)


    return _coconut_tail_call_of(try_)(start())  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_starts)  #435 (line in Coconut source)


def _can_be_here(spec: BlockSpec, st: BPState, pos: SourcePos) -> bool:  #487 (line in Coconut source)
    _coconut_where_known_0 = st.failurePositions.get(spec.blockType)  #489 (line in Coconut source)


#: _after_spaces: the first token that isn't one
    return _coconut_where_known_0 is None or not posLT(pos, _coconut_where_known_0)  #488 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_can_be_here)  #487 (line in Coconut source)


_after_spaces: BlockParser[Tok] = lookAhead(skipSpaces.__bind__(lambda _: anyTok))  #493 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #493 (line in Coconut source)


@do  #496 (line in Coconut source)
async def _check_continue(  #497 (line in Coconut source)
    nodes: T.List[BlockNode], matched: T.List[BlockNode]  #498 (line in Coconut source)
    ) -> BlockParser[(_coconut.typing.Tuple[T.List[BlockNode], T.List[BlockNode]])]:  #499 (line in Coconut source)
    """
    Which of the open blocks a line goes on with, and which it doesn't. (nodes
    has the outermost block first, and both of the results the innermost.)
    """  #503 (line in Coconut source)
    if not nodes:  #504 (line in Coconut source)
        return pure((matched, []))  #505 (line in Coconut source)
    node = nodes[0]  #506 (line in Coconut source)
    found = await option(None, bspec(node).blockContinue(node))  #507 (line in Coconut source)
    if found is None:  #508 (line in Coconut source)
        await _modify(blockMatched=False)  #509 (line in Coconut source)
        return pure((matched, nodes[::-1]))  #510 (line in Coconut source)
    pos, new = found  #511 (line in Coconut source)
    added = _with_data(new, blockStartPos=[pos, *new.rootLabel.blockStartPos])  #512 (line in Coconut source)
    st = await getState  #513 (line in Coconut source)
    if st.blockMatched:  #514 (line in Coconut source)
        return _check_continue(nodes[1:], [added, *matched])  #515 (line in Coconut source)
# (the line ends this block)
    await _modify(maybeBlank=False, maybeLazy=False)  #517 (line in Coconut source)
    return pure((matched, [*nodes[:0:-1], added]))  #518 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_continue)  #496 (line in Coconut source)


@do  #521 (line in Coconut source)
async def collapseNodeStack(stack: T.List[BlockNode]) -> BlockParser[BlockNode]:  #522 (line in Coconut source)
    """
    collapseNodeStack :: [BlockNode m il bl] -> BlockParser m il bl (BlockNode m il bl)
    -- ends all of these blocks but the last, each of which goes in the next
    """  #526 (line in Coconut source)
    if len(stack) == 1:  #527 (line in Coconut source)
        return pure(stack[0])  #528 (line in Coconut source)
    child, parent, *rest = stack  #529 (line in Coconut source)
    if not bspec(parent).blockCanContain(bspec(child)):  #530 (line in Coconut source)
        raise ValueError(  #531 (line in Coconut source)
            f"collapseNodeStack: {bspec(parent).blockType} cannot contain {bspec(child).blockType}")  #532 (line in Coconut source)
    joined = await bspec(child).blockFinalize(child, parent)  #534 (line in Coconut source)
    return collapseNodeStack([joined, *rest])  #535 (line in Coconut source)


#: endOfBlock :: Monad m => BlockParser m il bl ()
#: -- for a blockContinue: that the block ends with this line

if not TYPE_CHECKING: _coconut_lazy_annotate_def(collapseNodeStack)  #521 (line in Coconut source)


endOfBlock: BlockParser[Unit] = _modify(blockMatched=False)  #540 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #540 (line in Coconut source)


@do  #543 (line in Coconut source)
async def addNodeToStack(node: BlockNode) -> BlockParser[Unit]:  #544 (line in Coconut source)
    """
    addNodeToStack :: Monad m => BlockNode m bl il -> BlockParser m bl il ()
    -- opens a block in the innermost one that can have it, and ends the ones inside of that
    """  #548 (line in Coconut source)
    st = await getState  #549 (line in Coconut source)
    tip, *rest = st.nodeStack  #550 (line in Coconut source)
    await guard_(bspec(tip).blockParagraph or not bspec(tip).blockContainsLines)  #551 (line in Coconut source)
    if bspec(tip).blockCanContain(bspec(node)):  #552 (line in Coconut source)
        added = (  #553 (line in Coconut source)
            _with_data(node, blockAttributes=st.nextAttributes)  #554 (line in Coconut source)
            if st.nextAttributes  #555 (line in Coconut source)
            else node)  #556 (line in Coconut source)
        return _modify(nextAttributes=(), nodeStack=[added, tip, *rest], maybeLazy=False)  #558 (line in Coconut source)
    await guard_(rest)  #559 (line in Coconut source)
    joined = await collapseNodeStack([tip, rest[0]])  #560 (line in Coconut source)
    await _modify(nodeStack=[joined, *rest[1:]])  #561 (line in Coconut source)
    return addNodeToStack(node)  #562 (line in Coconut source)


#: interruptsParagraph :: Monad m => BlockParser m bl il Bool
#: -- whether a block that starts here does

if not TYPE_CHECKING: _coconut_lazy_annotate_def(addNodeToStack)  #543 (line in Coconut source)


interruptsParagraph: BlockParser[bool] = _tip.__fmap__(  #567 (line in Coconut source)
    lambda node: bspec(node).blockParagraph)  #568 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #567 (line in Coconut source)

_not_in_paragraph: BlockParser[Unit] = interruptsParagraph.__bind__(  #571 (line in Coconut source)
    lambda inside: guard_(not inside))  #572 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #571 (line in Coconut source)


# What blocks turn into:


def getBlockText(node: BlockNode) -> T.List[Tok]:  #579 (line in Coconut source)
    """
    getBlockText :: BlockNode m il bl -> [Tok]
    """  #582 (line in Coconut source)
    return list(flatten(reversed(node.rootLabel.blockLines)))  #583 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getBlockText)  #579 (line in Coconut source)


def removeIndent(toks: T.List[Tok]) -> T.List[Tok]:  #586 (line in Coconut source)
    """
    removeIndent :: [Tok] -> [Tok]
    """  #589 (line in Coconut source)
    return list(dropwhile(lambda tok: (isinstance)(tok.tokType, Spaces), toks))  #590 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeIndent)  #586 (line in Coconut source)


@do  #593 (line in Coconut source)
async def runInlineParser(toks: T.List[Tok]) -> BlockParser[T.Any]:  #594 (line in Coconut source)
    """
    runInlineParser :: Monad m => [Tok] -> BlockParser m il bl il
    """  #597 (line in Coconut source)
    st = await getState  #598 (line in Coconut source)
    found: Either[ParseError, T.Any] = st.inlineParser(st.referenceMap, toks)  #599 (line in Coconut source)
    _coconut_case_match_to_1 = found  #600 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #601 (line in Coconut source)
    if TYPE_CHECKING:  #601 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #601 (line in Coconut source)
        _coconut_match_set_name_inlines = _coconut_sentinel  #601 (line in Coconut source)
        inlines = _coconut_sentinel  #601 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right):  #601 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #601 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #601 (line in Coconut source)
            _coconut_match_set_name_inlines = _coconut_match_temp_1[0]  #601 (line in Coconut source)
            _coconut_case_match_check_1 = True  #601 (line in Coconut source)
    if _coconut_case_match_check_1:  #601 (line in Coconut source)
        inlines = _coconut_match_set_name_inlines  #601 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #601 (line in Coconut source)
        return pure(inlines)  #602 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #603 (line in Coconut source)
        if TYPE_CHECKING:  #603 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #603 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #603 (line in Coconut source)
            err = _coconut_sentinel  #603 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left):  #603 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #603 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #603 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_2[0]  #603 (line in Coconut source)
                _coconut_case_match_check_1 = True  #603 (line in Coconut source)
        if _coconut_case_match_check_1:  #603 (line in Coconut source)
            err = _coconut_match_set_name_err  #603 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #603 (line in Coconut source)
            return parserFail(str(err))  #604 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #600 (line in Coconut source)
        if TYPE_CHECKING:  #600 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #600 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #600 (line in Coconut source)
                _coconut.match_already_handled()  #600 (line in Coconut source)
            else:  #600 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #600 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #600 (line in Coconut source)
            try: assert not _coconut.isinstance(found, (_coconut.unhandled_data_type(Right, 1)[0] or Right, _coconut.unhandled_data_type(Left, 1)[0] or Left))  #600 (line in Coconut source)
            finally: pass  #600 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runInlineParser)  #593 (line in Coconut source)


@_coconut_tco  #607 (line in Coconut source)
def _add_range(output: T.Any, node: BlockNode, x: T.Any) -> T.Any:  #607 (line in Coconut source)
    return _coconut_tail_call_of(ranged)(  #608 (line in Coconut source)
        output,  #609 (line in Coconut source)
        SourceRange(tuple(_block_ranges(list(reversed(node.rootLabel.blockStartPos))))),  #610 (line in Coconut source)
        x)  #611 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_range)  #607 (line in Coconut source)


def _block_ranges(starts: T.List[SourcePos]) -> T.List[(_coconut.typing.Tuple[SourcePos, SourcePos])]:  #615 (line in Coconut source)
    """The lines of a block, from where it starts on each, with those that go on from each other joined."""  #616 (line in Coconut source)

    def add(done: T.List[T.Any], pos: SourcePos) -> T.List[T.Any]:  #618 (line in Coconut source)
        end = SourcePos(pos.sourceName, pos.sourceLine + 1, 1)  #619 (line in Coconut source)
        return (  #620 (line in Coconut source)
            [*done[:-1], (done[-1][0], end)]  #621 (line in Coconut source)
            if done and (pos == done[-1][1] or (pos, end) == done[-1])  #622 (line in Coconut source)
            else [*done, (pos, end)])  #623 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(add, None, lambda: {"T": lambda: T, "SourcePos": lambda: SourcePos})  #618 (line in Coconut source)


    return reduce(add, starts, [])  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_ranges)  #615 (line in Coconut source)


@do  #629 (line in Coconut source)
async def renderChildren(node: BlockNode) -> BlockParser[T.List[T.Any]]:  #630 (line in Coconut source)
    """
    renderChildren :: (Monad m, IsBlock il bl) => BlockNode m il bl -> BlockParser m il bl [bl]
    """  #633 (line in Coconut source)
    output = await getBlockOutput  #634 (line in Coconut source)
    made = [  #635 (line in Coconut source)
        (child, await bspec(child).blockConstructor(child)) for child in node.subForest]  #636 (line in Coconut source)
    return pure([  #638 (line in Coconut source)
            addAttributes(child.rootLabel.blockAttributes, _add_range(output, child, x))  #640 (line in Coconut source)
            for child, x in made])  #641 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderChildren)  #629 (line in Coconut source)


@do  #646 (line in Coconut source)
async def _render_all(node: BlockNode) -> BlockParser[T.Any]:  #647 (line in Coconut source)
    """Its children, together."""  #648 (line in Coconut source)
    output = await getBlockOutput  #649 (line in Coconut source)
    children = await renderChildren(node)  #650 (line in Coconut source)
    return pure(reduce(mappend, children, noContent(output)))  #651 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_all)  #646 (line in Coconut source)


@do  #654 (line in Coconut source)
async def _render_text(  #655 (line in Coconut source)
    make: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #656 (line in Coconut source)
    node: BlockNode  #657 (line in Coconut source)
    ) -> BlockParser[T.Any]:  #658 (line in Coconut source)
    """What make does with the type to parse to, and the inlines in node."""  #659 (line in Coconut source)
    output = await getBlockOutput  #660 (line in Coconut source)
    inlines = await runInlineParser(getBlockText(node))  #661 (line in Coconut source)
    return pure(make(output, inlines))  #662 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_text)  #654 (line in Coconut source)


@_coconut_tco  #665 (line in Coconut source)
def _made(make: _coconut.typing.Callable[[T.Any], T.Any]) -> BlockParser[T.Any]:  #665 (line in Coconut source)
    return _coconut_tail_call_of(getBlockOutput.__fmap__)(make)  #665 (line in Coconut source)


#: docSpec :: (Monad m, IsBlock il bl, Monoid bl) => BlockSpec m il bl
#: -- the whole document
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_made)  #665 (line in Coconut source)


docSpec = BlockSpec(  #670 (line in Coconut source)
    "Doc",  #671 (line in Coconut source)
    parserZero,  #672 (line in Coconut source)
    _render_all,  #673 (line in Coconut source)
    blockCanContain=const(True),  #674 (line in Coconut source)
    blockContinue=_always_continue)  #675 (line in Coconut source)


# Definitions of what links refer to, which are at the start of paragraphs:


@_coconut_tco  #682 (line in Coconut source)
def _render_definitions(node: BlockNode) -> BlockParser[T.Any]:  #682 (line in Coconut source)
    return _coconut_tail_call_of(_made)(lambda output: reduce(mappend, (  #683 (line in Coconut source)
        ranged(output, place, addAttributes(info.linkAttributes, referenceLinkDefinition(  #684 (line in Coconut source)
            output, name, (info.linkDestination, info.linkTitle))))  #685 (line in Coconut source)
        for (place, name), info in node.rootLabel.blockData)  #687 (line in Coconut source)
        , noContent(output)))  #688 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_definitions)  #682 (line in Coconut source)


refLinkDefSpec = BlockSpec("ReferenceLinkDefinition", parserZero, _render_definitions)  #691 (line in Coconut source)


@do  #694 (line in Coconut source)
async def linkReferenceDef(attributes: Parsec[Attributes]) -> Parsec[(_coconut.typing.Tuple[(_coconut.typing.Tuple[SourceRange, str]), LinkInfo])]:  #695 (line in Coconut source)
    """
    linkReferenceDef :: Monad m => ParsecT [Tok] s m Attributes -> ParsecT [Tok] s m ((SourceRange, Text), LinkInfo)
    -- where a definition such as `[label]: /url "title"` is, its label, and what that refers to
    """  #699 (line in Coconut source)
    start = await getPosition  #700 (line in Coconut source)
    name = await pLinkLabel  #701 (line in Coconut source)
    await guard_(name.strip())  #702 (line in Coconut source)
    await symbol(":")  #703 (line in Coconut source)
    await optional(whitespace)  #704 (line in Coconut source)
    pos = await getPosition  #705 (line in Coconut source)
    target = await pLinkDestination  #706 (line in Coconut source)
    title, added = await option(([], ()), try_(_title_and_attributes(attributes)))  #707 (line in Coconut source)
    end = await getPosition  #708 (line in Coconut source)
    await lineEnd.__fmap__(const(())).__alt__(eof)  #709 (line in Coconut source)
    return pure((  #710 (line in Coconut source)
            (SourceRange(((start, end),)), name),  #712 (line in Coconut source)
            LinkInfo(unEntity(target), unEntity(title), added, Just(pos))))  #713 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(linkReferenceDef)  #694 (line in Coconut source)


@do  #718 (line in Coconut source)
async def _title_and_attributes(attributes: Parsec[Attributes]) -> Parsec[(_coconut.typing.Tuple[T.List[Tok], Attributes])]:  #719 (line in Coconut source)
    title = await option([], try_(whitespace.__bind__(lambda _: pLinkTitle)))  #720 (line in Coconut source)
    await skipSpaces  #721 (line in Coconut source)
    added = await option((), attributes)  #722 (line in Coconut source)
    await skipSpaces  #723 (line in Coconut source)
    await atLineEnd  #724 (line in Coconut source)
    return pure((title, added))  #725 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_title_and_attributes)  #718 (line in Coconut source)


@do  #728 (line in Coconut source)
async def _definitions(attributes: Parsec[Attributes]) -> Parsec[(_coconut.typing.Tuple[T.List[T.Any], T.List[Tok]])]:  #729 (line in Coconut source)
    first = await lookAhead(anyTok)  #730 (line in Coconut source)
    await setPosition(first.tokPos)  #731 (line in Coconut source)
    found = await many1(try_(linkReferenceDef(attributes)))  #732 (line in Coconut source)
    rest = T.cast(T.List[Tok], await getInput)  #733 (line in Coconut source)
    return pure((found, rest))  #734 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_definitions)  #728 (line in Coconut source)


@do  #737 (line in Coconut source)
async def extractReferenceLinks(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[_coconut.typing.Optional[BlockNode], _coconut.typing.Optional[BlockNode]])]:  #738 (line in Coconut source)
    """
    extractReferenceLinks :: (Monad m, IsBlock il bl) =>
      BlockNode m il bl -> BlockParser m il bl (Maybe (BlockNode m il bl), Maybe (BlockNode m il bl))
    -- a paragraph without the definitions at its start, and those, if there are any
    """  #743 (line in Coconut source)
    toks = getBlockText(node)  #744 (line in Coconut source)
    if not toks or toks[0].tokContents != "[":  #745 (line in Coconut source)
        return pure((node, None))  #746 (line in Coconut source)
    st = await getState  #747 (line in Coconut source)
    _coconut_case_match_to_2 = runParser(_definitions(choice(st.attributeParsers)), st, "", toks)  #748 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #749 (line in Coconut source)
    if TYPE_CHECKING:  #749 (line in Coconut source)
        _coconut_match_set_name_found = _coconut_sentinel  #749 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #749 (line in Coconut source)
        found = _coconut_sentinel  #749 (line in Coconut source)
        rest = _coconut_sentinel  #749 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Right):  #749 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #749 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #749 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_temp_3[0]  #749 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #749 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_4[0]  #749 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_4[1]  #749 (line in Coconut source)
                _coconut_case_match_check_2 = True  #749 (line in Coconut source)
    if _coconut_case_match_check_2:  #749 (line in Coconut source)
        found = _coconut_match_set_name_found  #749 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #749 (line in Coconut source)
    if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #749 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((found, rest)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #749 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #749 (line in Coconut source)
        await updateState(lambda st: st._replace(referenceMap=reduce(  #750 (line in Coconut source)
            lambda refs, item: insertReference(item[0][1], item[1], refs),  #751 (line in Coconut source)
            found,  #752 (line in Coconut source)
            st.referenceMap)))  #753 (line in Coconut source)
        starts = node.rootLabel.blockStartPos  #755 (line in Coconut source)
        defined = [pos for pos in starts if not rest or posLT(pos, rest[0].tokPos)]  #756 (line in Coconut source)
        return pure((  #757 (line in Coconut source)
            _with_data(  #758 (line in Coconut source)
                node,  #759 (line in Coconut source)
                blockLines=[rest,],  #760 (line in Coconut source)
                blockStartPos=starts[:len(starts) - len(defined)]  #761 (line in Coconut source)
            ) if rest else None,  #762 (line in Coconut source)
            Node(node.rootLabel._replace(  #763 (line in Coconut source)
                blockLines=[],  #764 (line in Coconut source)
                blockStartPos=defined,  #765 (line in Coconut source)
                blockData=found,  #766 (line in Coconut source)
                blockSpec=refLinkDefSpec), [])))  #767 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #770 (line in Coconut source)
        return pure((node, None))  #771 (line in Coconut source)


# Paragraphs:



if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractReferenceLinks)  #737 (line in Coconut source)


@lazy  #777 (line in Coconut source)
@do  #778 (line in Coconut source)
async def _paragraph_start() -> BlockParser[BlockStartResult]:  #779 (line in Coconut source)
    await _not_in_paragraph  #780 (line in Coconut source)
    await skipSpaces  #781 (line in Coconut source)
    pos = await getPosition  #782 (line in Coconut source)
    await notFollowedBy(lineEnd)  #783 (line in Coconut source)
    await addNodeToStack(_new_node(paraSpec, pos))  #784 (line in Coconut source)
    return pure(BlockStartMatch())  #785 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paragraph_start)  #777 (line in Coconut source)


@do  #788 (line in Coconut source)
async def _paragraph_continue(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #789 (line in Coconut source)
    await skipSpaces  #790 (line in Coconut source)
    pos = await getPosition  #791 (line in Coconut source)
    await notFollowedBy(lineEnd)  #792 (line in Coconut source)
    return pure((pos, node))  #793 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paragraph_continue)  #788 (line in Coconut source)


@do  #796 (line in Coconut source)
async def _paragraph_end(child: BlockNode, parent: BlockNode) -> BlockParser[BlockNode]:  #797 (line in Coconut source)
    text, definitions = await extractReferenceLinks(child)  #798 (line in Coconut source)
    if definitions is None:  #799 (line in Coconut source)
        return defaultFinalizer(child, parent)  #800 (line in Coconut source)
    return pure(  #801 (line in Coconut source)
        _with_children(  #802 (line in Coconut source)
            parent, [*([] if text is None else [text,]), definitions, *parent.subForest]))  #803 (line in Coconut source)


#: paraSpec :: (Monad m, IsBlock il bl) => BlockSpec m il bl

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paragraph_end)  #796 (line in Coconut source)


paraSpec = BlockSpec(  #809 (line in Coconut source)
    "Paragraph",  #810 (line in Coconut source)
    _paragraph_start,  #811 (line in Coconut source)
    _coconut_partial(_render_text, paragraph),  #812 (line in Coconut source)
    anyBlockStart,  #813 (line in Coconut source)
    blockContainsLines=True,  #814 (line in Coconut source)
    blockParagraph=True,  #815 (line in Coconut source)
    blockContinue=lambda node: lookAhead(try_(_paragraph_continue(node))),  #816 (line in Coconut source)
    blockFinalize=_paragraph_end)  #817 (line in Coconut source)

#: plainSpec :: (Monad m, IsBlock il bl) => BlockSpec m il bl
#: -- a paragraph in a tight list
plainSpec = paraSpec._replace(blockConstructor=_coconut_partial(_render_text, plain))  #822 (line in Coconut source)


# Attributes, for the next block:


@lazy  #828 (line in Coconut source)
@do  #829 (line in Coconut source)
async def _some_attributes() -> BlockParser[(_coconut.typing.Tuple[SourcePos, Attributes])]:  #830 (line in Coconut source)
    st = await getState  #831 (line in Coconut source)
    await guard_(st.attributeParsers)  #832 (line in Coconut source)
    await nonindentSpaces  #833 (line in Coconut source)
    pos = await getPosition  #834 (line in Coconut source)
    attributes = await choice(st.attributeParsers)  #835 (line in Coconut source)
    await skipSpaces  #836 (line in Coconut source)
    await atLineEnd  #837 (line in Coconut source)
    return pure((pos, attributes))  #838 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_some_attributes)  #828 (line in Coconut source)


@lazy  #841 (line in Coconut source)
@do  #842 (line in Coconut source)
async def _attributes_start() -> BlockParser[BlockStartResult]:  #843 (line in Coconut source)
    await _not_in_paragraph  #844 (line in Coconut source)
    pos, attributes = await _some_attributes  #845 (line in Coconut source)
    await addNodeToStack(_new_node(attributeSpec, pos, blockData=attributes))  #846 (line in Coconut source)
    return pure(BlockStartMatch())  #847 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attributes_start)  #841 (line in Coconut source)


@_coconut_tco  #850 (line in Coconut source)
def _attributes_continue(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #850 (line in Coconut source)
    if TYPE_CHECKING:  #851 (line in Coconut source)
        _coconut_lambda_0 = (  #852 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #851 (line in Coconut source)
            (pos, _with_data(node, blockData=node.rootLabel.blockData + more)))) for  #852 (line in Coconut source)
            [pos, more] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #851 (line in Coconut source)
    else:  #851 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #851 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #851 (line in Coconut source)
            _coconut_match_check_0 = False  #851 (line in Coconut source)
            if TYPE_CHECKING:  #851 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_sentinel  #851 (line in Coconut source)
                _coconut_match_set_name_more = _coconut_sentinel  #851 (line in Coconut source)
                pos = _coconut_sentinel  #851 (line in Coconut source)
                more = _coconut_sentinel  #851 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #852 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #851 (line in Coconut source)
            if _coconut_match_args_len == 1:  #851 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #851 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #851 (line in Coconut source)
                    _coconut_match_set_name_pos = _coconut_match_temp_5[0]  #851 (line in Coconut source)
                    _coconut_match_set_name_more = _coconut_match_temp_5[1]  #851 (line in Coconut source)
                    if not _coconut_match_kwargs:  #851 (line in Coconut source)
                        _coconut_match_check_0 = True  #851 (line in Coconut source)
            if _coconut_match_check_0:  #851 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #851 (line in Coconut source)
                more = _coconut_match_set_name_more  #851 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #851 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'try_(_some_attributes).__fmap__(def ((pos, more)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #851 (line in Coconut source)
            if _coconut_match_check_0 is False:  #851 (line in Coconut source)
                raise _coconut_FunctionMatchError('try_(_some_attributes).__fmap__(def ((pos, more)) => (', _coconut_match_args, _coconut_match_kwargs)  #851 (line in Coconut source)
            return ((pos, _with_data(node, blockData=node.rootLabel.blockData + more)))  #852 (line in Coconut source)

    return _coconut_tail_call_of(try_(_some_attributes).__fmap__)(((lambda _coconut_lambda_arg_0: ([((  #851 (line in Coconut source)
        (pos, _with_data(node, blockData=node.rootLabel.blockData + more)))) for  #852 (line in Coconut source)
        [pos, more] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #851 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attributes_continue)  #850 (line in Coconut source)


@_coconut_tco  #856 (line in Coconut source)
def _attributes_end(node: BlockNode, parent: BlockNode) -> BlockParser[BlockNode]:  #856 (line in Coconut source)
    return _coconut_tail_call_of(_modify(nextAttributes=node.rootLabel.blockData).__bind__)(  #857 (line in Coconut source)
        lambda _: defaultFinalizer(node, parent))  #858 (line in Coconut source)


#: attributeSpec :: (Monad m, IsBlock il bl) => BlockSpec m il bl
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attributes_end)  #856 (line in Coconut source)


attributeSpec = BlockSpec(  #863 (line in Coconut source)
    "Attribute",  #864 (line in Coconut source)
    _attributes_start,  #865 (line in Coconut source)
    lambda _: _made(noContent),  #866 (line in Coconut source)
    lambda indent, _: indent <= 3,  #867 (line in Coconut source)
    blockContinue=_attributes_continue,  #868 (line in Coconut source)
    blockFinalize=_attributes_end)  #869 (line in Coconut source)


@do  #873 (line in Coconut source)
async def parseFinalAttributes(needs_space: bool, toks: T.List[Tok]) -> BlockParser[(_coconut.typing.Tuple[T.List[Tok], Attributes])]:  #874 (line in Coconut source)
    """
    parseFinalAttributes :: Monad m => Bool -> [Tok] -> BlockParser m il bl ([Tok], Attributes)
    -- toks without the attributes at its end, and those
    """  #878 (line in Coconut source)
    st = await getState  #879 (line in Coconut source)
    if not st.attributeParsers:  #880 (line in Coconut source)
        return pure((toks, ()))  #881 (line in Coconut source)

    @do  #883 (line in Coconut source)
    async def attributes() -> Parsec[Attributes]:  #884 (line in Coconut source)
        await (whitespace if needs_space else optional(whitespace))  #885 (line in Coconut source)
        found = await choice(st.attributeParsers)  #886 (line in Coconut source)
        await optional(whitespace)  #887 (line in Coconut source)
        await eof  #888 (line in Coconut source)
        return pure(found)  #889 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(attributes, None, lambda: {"Parsec": lambda: Parsec, "Attributes": lambda: Attributes})  #883 (line in Coconut source)


    ending = try_(attributes())  #891 (line in Coconut source)
    parser = many(notFollowedBy(ending).__bind__(lambda _: anyTok)).__bind__(  #892 (line in Coconut source)
        lambda rest: option((), ending).__fmap__(lambda found: (rest, found)))  #893 (line in Coconut source)
    return pure(  #895 (line in Coconut source)
        (either)(const((toks, ())), ident,  #897 (line in Coconut source)
        runParser(parser, st, "heading contents", toks)))  #896 (line in Coconut source)


# Headings:



if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFinalAttributes)  #873 (line in Coconut source)


@_coconut_tco  #904 (line in Coconut source)
def _heading_end(node: BlockNode, parent: BlockNode) -> BlockParser[BlockNode]:  #904 (line in Coconut source)
    if TYPE_CHECKING:  #905 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(defaultFinalizer(_with_data(  #905 (line in Coconut source)
            node, blockAttributes=node.rootLabel.blockAttributes + attributes, blockLines=[toks,])  #906 (line in Coconut source)
            , parent)) for  #907 (line in Coconut source)
            [toks, attributes] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #905 (line in Coconut source)
    else:  #905 (line in Coconut source)
        @_coconut_tco  #905 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #905 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #905 (line in Coconut source)
            _coconut_match_check_1 = False  #905 (line in Coconut source)
            if TYPE_CHECKING:  #905 (line in Coconut source)
                _coconut_match_set_name_toks = _coconut_sentinel  #905 (line in Coconut source)
                _coconut_match_set_name_attributes = _coconut_sentinel  #905 (line in Coconut source)
                toks = _coconut_sentinel  #905 (line in Coconut source)
                attributes = _coconut_sentinel  #905 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #905 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #905 (line in Coconut source)
            if _coconut_match_args_len == 1:  #905 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #905 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2):  #905 (line in Coconut source)
                    _coconut_match_set_name_toks = _coconut_match_temp_6[0]  #905 (line in Coconut source)
                    _coconut_match_set_name_attributes = _coconut_match_temp_6[1]  #905 (line in Coconut source)
                    if not _coconut_match_kwargs:  #905 (line in Coconut source)
                        _coconut_match_check_1 = True  #905 (line in Coconut source)
            if _coconut_match_check_1:  #905 (line in Coconut source)
                toks = _coconut_match_set_name_toks  #905 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #905 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #905 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'parseFinalAttributes(True, getBlockText(node)).__bind__(def ((toks, attributes)) => defaultFinalizer(_with_data(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #905 (line in Coconut source)
            if _coconut_match_check_1 is False:  #905 (line in Coconut source)
                raise _coconut_FunctionMatchError('parseFinalAttributes(True, getBlockText(node)).__bind__(def ((toks, attributes)) => defaultFinalizer(_with_data(', _coconut_match_args, _coconut_match_kwargs)  #905 (line in Coconut source)
            return _coconut_tail_call_of(defaultFinalizer)(_with_data(  #905 (line in Coconut source)
                node, blockAttributes=node.rootLabel.blockAttributes + attributes, blockLines=[toks,])  #906 (line in Coconut source)
                , parent)  #907 (line in Coconut source)

    return _coconut_tail_call_of(parseFinalAttributes(True, getBlockText(node)).__bind__)(((lambda _coconut_lambda_arg_0: ([(defaultFinalizer(_with_data(  #905 (line in Coconut source)
        node, blockAttributes=node.rootLabel.blockAttributes + attributes, blockLines=[toks,])  #906 (line in Coconut source)
        , parent)) for  #907 (line in Coconut source)
        [toks, attributes] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))  #905 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_heading_end)  #904 (line in Coconut source)


@_coconut_tco  #910 (line in Coconut source)
def _render_heading(node: BlockNode) -> BlockParser[T.Any]:  #910 (line in Coconut source)
    return _coconut_tail_call_of(_render_text)(  #911 (line in Coconut source)
        lambda output, inlines: heading(output, node.rootLabel.blockData, inlines), node)  #912 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_heading)  #910 (line in Coconut source)


def _without_closing_hashes(toks: T.List[Tok]) -> T.List[Tok]:  #916 (line in Coconut source)
    """What a heading says, without the "#"s that can be at its end."""  #917 (line in Coconut source)
    stripped = _strip_spaces(toks)  #918 (line in Coconut source)
    before = list(reversed(list(dropwhile(_coconut_partial(isSymbol, "#"), reversed(stripped)))))  #919 (line in Coconut source)
    return (  #920 (line in Coconut source)
        [] if not before  #921 (line in Coconut source)
        else before if len(before) == len(stripped)  #922 (line in Coconut source)
        else before[:-1] if (isinstance)(before[-1].tokType, Spaces)  #923 (line in Coconut source)
        else toks)  #925 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_closing_hashes)  #916 (line in Coconut source)


@_coconut_tco  #929 (line in Coconut source)
def _strip_spaces(toks: T.List[Tok]) -> T.List[Tok]:  #929 (line in Coconut source)
    while True:  #929 (line in Coconut source)
        if not (toks and (isinstance)(toks[-1].tokType, Spaces)):  #931 (line in Coconut source)
            return toks  #931 (line in Coconut source)
        try:  #932 (line in Coconut source)
            _coconut_tre_check_0 = _strip_spaces is _coconut_recursive_func_0  #932 (line in Coconut source)
        except _coconut.NameError:  #932 (line in Coconut source)
            _coconut_tre_check_0 = False  #932 (line in Coconut source)
        if _coconut_tre_check_0:  #932 (line in Coconut source)
            (toks,) = (toks[:-1],)  #932 (line in Coconut source)
            continue  #932 (line in Coconut source)
        else:  #932 (line in Coconut source)
            return _coconut_tail_call_of(_strip_spaces)(toks[:-1])  #932 (line in Coconut source)
        return None  #929 (line in Coconut source)


_coconut_recursive_func_0 = _strip_spaces  #929 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_strip_spaces)  #929 (line in Coconut source)


@lazy  #936 (line in Coconut source)
@do  #937 (line in Coconut source)
async def _atx_start() -> BlockParser[BlockStartResult]:  #938 (line in Coconut source)
    await nonindentSpaces  #939 (line in Coconut source)
    pos = await getPosition  #940 (line in Coconut source)
    level = len(await symbols("#"))  #941 (line in Coconut source)
    await guard_(1 <= level <= 6)  #942 (line in Coconut source)
    await spaceTok.__fmap__(const(())).__alt__(atLineEnd)  #943 (line in Coconut source)
    await skipSpaces  #944 (line in Coconut source)
    raw = await takeWhileTok(lambda tok: not (isinstance)(tok.tokType, LineEnd))  #945 (line in Coconut source)
    await addNodeToStack(  #946 (line in Coconut source)
        _new_node(  #947 (line in Coconut source)
            atxHeadingSpec,  #948 (line in Coconut source)
            pos,  #949 (line in Coconut source)
            blockData=level,  #950 (line in Coconut source)
            blockLines=[_without_closing_hashes(raw),]))  #951 (line in Coconut source)
    return pure(BlockStartMatch())  #954 (line in Coconut source)


#: atxHeadingSpec :: (Monad m, IsBlock il bl) => BlockSpec m il bl
#: -- a line that starts with "#"

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_atx_start)  #936 (line in Coconut source)


atxHeadingSpec = BlockSpec(  #959 (line in Coconut source)
    "ATXHeading",  #960 (line in Coconut source)
    _atx_start,  #961 (line in Coconut source)
    _render_heading,  #962 (line in Coconut source)
    _coconut_partial(nonindentedStart, [Symbol("#"),]),  #963 (line in Coconut source)
    blockFinalize=_heading_end)  #964 (line in Coconut source)


@lazy  #968 (line in Coconut source)
@do  #969 (line in Coconut source)
async def _setext_start() -> BlockParser[BlockStartResult]:  #970 (line in Coconut source)
    before = await _tip  #971 (line in Coconut source)
    await guard_(bspec(before).blockParagraph)  #972 (line in Coconut source)
    await nonindentSpaces  #973 (line in Coconut source)
    pos = await getPosition  #974 (line in Coconut source)
    level = (  #975 (line in Coconut source)
        await many1(symbol("-"))  #976 (line in Coconut source)
        .__fmap__(const(2))  #977 (line in Coconut source)
        .__alt__(many1(symbol("=")).__fmap__(const(1))))  #978 (line in Coconut source)
    await skipSpaces  #980 (line in Coconut source)
    await atLineEnd  #981 (line in Coconut source)
    text, definitions = await extractReferenceLinks(before)  #982 (line in Coconut source)
    st = await getState  #983 (line in Coconut source)
    outer, *rest = st.nodeStack[1:]  #984 (line in Coconut source)
    await _modify(nodeStack=[  #985 (line in Coconut source)
        outer if definitions is None else _with_children(  #986 (line in Coconut source)
            outer, [definitions, *outer.subForest]),  #987 (line in Coconut source)
        *rest])  #989 (line in Coconut source)
    await guard_(text is not None)  #991 (line in Coconut source)
    node = T.cast(BlockNode, text)  #992 (line in Coconut source)
    await addNodeToStack(Node(node.rootLabel._replace(  #993 (line in Coconut source)
        blockSpec=setextHeadingSpec,  #994 (line in Coconut source)
        blockData=level,  #995 (line in Coconut source)
        blockStartPos=[*node.rootLabel.blockStartPos, pos]), []))  #996 (line in Coconut source)
    return pure(BlockStartMatch())  #998 (line in Coconut source)


#: setextHeadingSpec :: (Monad m, IsBlock il bl) => BlockSpec m il bl
#: -- a paragraph with a line of "=" or "-" below it

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_setext_start)  #968 (line in Coconut source)


setextHeadingSpec = BlockSpec(  #1003 (line in Coconut source)
    "SetextHeading",  #1004 (line in Coconut source)
    _setext_start,  #1005 (line in Coconut source)
    _render_heading,  #1006 (line in Coconut source)
    _coconut_partial(nonindentedStart, [Symbol("-"), Symbol("=")]),  #1007 (line in Coconut source)
    blockContainsLines=True,  #1008 (line in Coconut source)
    blockFinalize=_heading_end)  #1009 (line in Coconut source)


# Quotes:


@do  #1016 (line in Coconut source)
async def _quote_marker(space: BlockParser[T.Any]) -> BlockParser[SourcePos]:  #1017 (line in Coconut source)
    await nonindentSpaces  #1018 (line in Coconut source)
    pos = await getPosition  #1019 (line in Coconut source)
    await symbol(">")  #1020 (line in Coconut source)
    await space  #1021 (line in Coconut source)
    return pure(pos)  #1022 (line in Coconut source)


#: blockQuoteSpec :: (Monad m, IsBlock il bl) => BlockSpec m il bl

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quote_marker)  #1016 (line in Coconut source)


blockQuoteSpec = BlockSpec(  #1026 (line in Coconut source)
    "BlockQuote",  #1027 (line in Coconut source)
    _quote_marker(gobbleUpToSpaces(1)).__bind__(  #1028 (line in Coconut source)
        lambda pos: addNodeToStack(_new_node(blockQuoteSpec, pos)).__fmap__(  #1029 (line in Coconut source)
            const(BlockStartMatch()))),  #1030 (line in Coconut source)
    lambda node: _render_all(node).__fmap__(blockQuote),  #1033 (line in Coconut source)
    _coconut_partial(nonindentedStart, [Symbol(">"),]),  #1034 (line in Coconut source)
    const(True),  #1035 (line in Coconut source)
    blockContinue=lambda node: try_(_quote_marker(gobbleUpToSpaces(1))).__fmap__(  #1036 (line in Coconut source)
        lambda pos: (pos, node)))  #1037 (line in Coconut source)


# Lists:


class ListData(_coconut.typing.NamedTuple("ListData", [("listType", 'ListType'), ("listSpacing", 'ListSpacing')])):  #1045 (line in Coconut source)
    __slots__ = ()  #1045 (line in Coconut source)
    _coconut_is_data = True  #1045 (line in Coconut source)
    __match_args__ = ('listType', 'listSpacing')  #1045 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1045 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1045 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1045 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1045 (line in Coconut source)
    def __eq__(self, other):  #1045 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1045 (line in Coconut source)
    def __hash__(self):  #1045 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1045 (line in Coconut source)
    if not TYPE_CHECKING:  #1045 (line in Coconut source)
        listType: ListType  #1045 (line in Coconut source)
        listSpacing: ListSpacing  #1045 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1045 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1045 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1045 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1045 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1045 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (listType, listSpacing,) = _coconut.data_field_getters(2)  #1045 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1045 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('listType', 'listSpacing'))  #1045 (line in Coconut source)

class ListItemData(_coconut.typing.NamedTuple("ListItemData", [("listItemType", 'ListType'), ("listItemIndent", 'int'), ("listItemBlanksInside", 'bool'), ("listItemBlanksAtEnd", 'bool')])):  #1047 (line in Coconut source)
    __slots__ = ()  #1047 (line in Coconut source)
    _coconut_is_data = True  #1047 (line in Coconut source)
    __match_args__ = ('listItemType', 'listItemIndent', 'listItemBlanksInside', 'listItemBlanksAtEnd')  #1047 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1047 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1047 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1047 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1047 (line in Coconut source)
    def __eq__(self, other):  #1047 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1047 (line in Coconut source)
    def __hash__(self):  #1047 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1047 (line in Coconut source)
    if not TYPE_CHECKING:  #1047 (line in Coconut source)
        listItemType: ListType  #1047 (line in Coconut source)
        listItemIndent: int  #1047 (line in Coconut source)
        listItemBlanksInside: bool  #1047 (line in Coconut source)
        listItemBlanksAtEnd: bool  #1047 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1047 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1047 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1047 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1047 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1047 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (listItemType, listItemIndent, listItemBlanksInside, listItemBlanksAtEnd,) = _coconut.data_field_getters(4)  #1047 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1047 (line in Coconut source)
    def __new__(cls,  #1047 (line in Coconut source)
        listItemType: ListType,  #1048 (line in Coconut source)
        listItemIndent: int,  #1049 (line in Coconut source)
        listItemBlanksInside: bool=False,  #1050 (line in Coconut source)
        listItemBlanksAtEnd: bool=False):  #1051 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (listItemType, listItemIndent, listItemBlanksInside, listItemBlanksAtEnd))  #1047 (line in Coconut source)
    if not TYPE_CHECKING:  #1047 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1]}  #1047 (line in Coconut source)
        _field_defaults = {"listItemBlanksInside": __new__.__defaults__[0], "listItemBlanksAtEnd": __new__.__defaults__[1]}  #1047 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('listItemType', 'listItemIndent', 'listItemBlanksInside', 'listItemBlanksAtEnd'))  #1047 (line in Coconut source)


#: getParentListType :: Monad m => BlockParser m il bl (Maybe ListType)
#: -- the type of the list that an item would go in
getParentListType: BlockParser[Maybe[ListType]] = _tip.__fmap__(  #1057 (line in Coconut source)
    lambda node: Just(node.rootLabel.blockData.listType) if _is_type(  #1058 (line in Coconut source)
        "List", node  #1059 (line in Coconut source)
    ) else nothing)  #1060 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1057 (line in Coconut source)


#: bulletListMarker :: Monad m => BlockParser m il bl ListType
bulletListMarker: BlockParser[ListType] = satisfyTok(lambda tok: tok.tokContents in ("-", "*", "+")).__fmap__(  #1065 (line in Coconut source)
    lambda tok: BulletList(tok.tokContents))  #1066 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1065 (line in Coconut source)


#: orderedListMarker :: Monad m => BlockParser m il bl ListType
orderedListMarker: BlockParser[ListType] = satisfyWord(  #1071 (line in Coconut source)
    lambda word: word.isascii() and word.isdigit() and len(word) < 10  #1072 (line in Coconut source)
    ).__bind__(lambda tok: (  #1073 (line in Coconut source)
    symbol(".").__fmap__(const(Period())).__alt__(  #1074 (line in Coconut source)
        symbol(")").__fmap__(const(OneParen())))  #1075 (line in Coconut source)
    .__fmap__(lambda delimiter: OrderedList(int(tok.tokContents), Decimal(), delimiter))))  #1077 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1071 (line in Coconut source)


if TYPE_CHECKING:  #1081 (line in Coconut source)
    def _same_list(ours: ListType, theirs: ListType) -> bool:  #1081 (line in Coconut source)
        """Whether an item of the second type can go in a list of the first."""  #1081 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, BulletList, 'BulletList', 1)  # type: _coconut_matched_fields  #1084 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, OrderedList, 'OrderedList', 3)  # type: _coconut_matched_fields  #1085 (line in Coconut source)
        if _coconut.isinstance(ours, BulletList) and _coconut.isinstance(theirs, BulletList):  #1084 (line in Coconut source)
            _coconut_case_a_0 = _coconut.fields_of(BulletList)(ours)[0]  #1084 (line in Coconut source)
            _coconut_case_b_0 = _coconut.fields_of(BulletList)(theirs)[0]  #1084 (line in Coconut source)
            return _coconut_case_a_0 == _coconut_case_b_0  #1084 (line in Coconut source)
        if _coconut.isinstance(ours, OrderedList) and _coconut.isinstance(theirs, OrderedList):  #1085 (line in Coconut source)
            _coconut_case_a_1 = _coconut.fields_of(OrderedList)(ours)[1]  #1085 (line in Coconut source)
            d1 = _coconut.fields_of(OrderedList)(ours)[2]  #1085 (line in Coconut source)
            start = _coconut.fields_of(OrderedList)(theirs)[0]  #1085 (line in Coconut source)
            _coconut_case_b_1 = _coconut.fields_of(OrderedList)(theirs)[1]  #1085 (line in Coconut source)
            d2 = _coconut.fields_of(OrderedList)(theirs)[2]  #1085 (line in Coconut source)
            return d1 == d2 and (_coconut_case_a_1 == _coconut_case_b_1 or start in (1, 5, 10, 50, 100, 500, 1000) and {_coconut_case_a_1, _coconut_case_b_1} in (  #1086 (line in Coconut source)
                {LowerAlpha(), LowerRoman()}, {UpperAlpha(), UpperRoman()}))  #1088 (line in Coconut source)
        return False  #1090 (line in Coconut source)


else:  #1081 (line in Coconut source)
    @_coconut_match_params('2 ours, theirs', {"ours": 'ListType', "theirs": 'ListType', "return": 'bool'})  #1081 (line in Coconut source)
    def _same_list(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1081 (line in Coconut source)
        """Whether an item of the second type can go in a list of the first."""  #1081 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #1081 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1081 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1081 (line in Coconut source)
        if not _coconut_match_check_2:  #1084 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1084 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #1084 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #1084 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_7, BulletList)) and (_coconut.isinstance(_coconut_match_temp_8, BulletList)):  #1084 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, BulletList, 'BulletList', 1)  # type: _coconut_matched_fields  #1084 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, BulletList, 'BulletList', 1)  # type: _coconut_matched_fields  #1084 (line in Coconut source)
                    if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_10 is not None):  #1084 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_9[0]  #1084 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_10[0]  #1084 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1084 (line in Coconut source)
                            _coconut_match_check_2 = True  #1084 (line in Coconut source)
            if _coconut_match_check_2:  #1084 (line in Coconut source)
                a = _coconut_match_set_name_a  #1084 (line in Coconut source)
                b = _coconut_match_set_name_b  #1084 (line in Coconut source)

                return a == b  #1084 (line in Coconut source)

        if not _coconut_match_check_2:  #1085 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1085 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #1085 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #1085 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_11, OrderedList)) and (_coconut.isinstance(_coconut_match_temp_12, OrderedList)):  #1085 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_11, OrderedList, 'OrderedList', 3)  # type: _coconut_matched_fields  #1085 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, OrderedList, 'OrderedList', 3)  # type: _coconut_matched_fields  #1085 (line in Coconut source)
                    if (_coconut_match_temp_13 is not None) and (_coconut_match_temp_14 is not None):  #1085 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_13[1]  #1085 (line in Coconut source)
                        _coconut_match_set_name_d1 = _coconut_match_temp_13[2]  #1085 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_14[0]  #1085 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_14[1]  #1085 (line in Coconut source)
                        _coconut_match_set_name_d2 = _coconut_match_temp_14[2]  #1085 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1085 (line in Coconut source)
                            _coconut_match_check_2 = True  #1085 (line in Coconut source)
            if _coconut_match_check_2:  #1085 (line in Coconut source)
                a = _coconut_match_set_name_a  #1085 (line in Coconut source)
                d1 = _coconut_match_set_name_d1  #1085 (line in Coconut source)
                start = _coconut_match_set_name_start  #1085 (line in Coconut source)
                b = _coconut_match_set_name_b  #1085 (line in Coconut source)
                d2 = _coconut_match_set_name_d2  #1085 (line in Coconut source)

                return d1 == d2 and (a == b or start in (1, 5, 10, 50, 100, 500, 1000) and {a, b} in (  #1086 (line in Coconut source)
                    {LowerAlpha(), LowerRoman()}, {UpperAlpha(), UpperRoman()}))  #1088 (line in Coconut source)

        if not _coconut_match_check_2:  #1090 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1090 (line in Coconut source)
                if not _coconut_match_kwargs:  #1090 (line in Coconut source)
                    _coconut_match_check_2 = True  #1090 (line in Coconut source)
            if _coconut_match_check_2:  #1090 (line in Coconut source)

                return False  #1090 (line in Coconut source)



        if _coconut_match_check_2 is False:  #1081 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _same_list:', _coconut_match_args, _coconut_match_kwargs)  #1081 (line in Coconut source)




if TYPE_CHECKING:  #1093 (line in Coconut source)
    def _can_interrupt(kind: ListType) -> bool:  #1093 (line in Coconut source)
        """Whether a list of this type can come right after a paragraph's line."""  #1093 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #1093 (line in Coconut source)
            if _coconut.isinstance(kind, _coconut.unhandled_data_type(BulletList, 1)[0] or BulletList) or _coconut.isinstance(kind, _coconut.unhandled_data_type(OrderedList, 3)[0] or OrderedList):  #1093 (line in Coconut source)
                pass  #1093 (line in Coconut source)
            else:  #1093 (line in Coconut source)
                _coconut.match_must_be_total(kind)  #1093 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, BulletList, 'BulletList', 1)  # type: _coconut_matched_fields  #1096 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, OrderedList, 'OrderedList', 3)  # type: _coconut_matched_fields  #1097 (line in Coconut source)
        if _coconut.isinstance(kind, BulletList):  #1096 (line in Coconut source)
            return True  #1096 (line in Coconut source)
        if _coconut.isinstance(kind, OrderedList):  #1097 (line in Coconut source)
            start = _coconut.fields_of(OrderedList)(kind)[0]  #1097 (line in Coconut source)
            _coconut_case_kind_0 = _coconut.fields_of(OrderedList)(kind)[1]  #1097 (line in Coconut source)
            return start == 1 and _coconut_case_kind_0 == Decimal()  #1097 (line in Coconut source)


        raise _coconut.NotImplementedError  #1093 (line in Coconut source)
else:  #1093 (line in Coconut source)
    @_coconut_match_params('1 kind', {"kind": 'ListType', "return": 'bool'})  #1093 (line in Coconut source)
    def _can_interrupt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1093 (line in Coconut source)
        """Whether a list of this type can come right after a paragraph's line."""  #1093 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #1093 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1093 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1093 (line in Coconut source)
        if not _coconut_match_check_3:  #1096 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1096 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #1096 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, BulletList):  #1096 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, BulletList, 'BulletList', 1)  # type: _coconut_matched_fields  #1096 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #1096 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1096 (line in Coconut source)
                            _coconut_match_check_3 = True  #1096 (line in Coconut source)
            if _coconut_match_check_3:  #1096 (line in Coconut source)

                return True  #1096 (line in Coconut source)

        if not _coconut_match_check_3:  #1097 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1097 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #1097 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, OrderedList):  #1097 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, OrderedList, 'OrderedList', 3)  # type: _coconut_matched_fields  #1097 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #1097 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_18[0]  #1097 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_18[1]  #1097 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1097 (line in Coconut source)
                            _coconut_match_check_3 = True  #1097 (line in Coconut source)
            if _coconut_match_check_3:  #1097 (line in Coconut source)
                start = _coconut_match_set_name_start  #1097 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #1097 (line in Coconut source)

                return start == 1 and kind == Decimal()  #1097 (line in Coconut source)



        if _coconut_match_check_3 is False:  #1093 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _can_interrupt:', _coconut_match_args, _coconut_match_kwargs)  #1093 (line in Coconut source)




@do  #1100 (line in Coconut source)
async def _item_marker(marker: BlockParser[ListType]) -> BlockParser[(_coconut.typing.Tuple[SourcePos, ListItemData])]:  #1101 (line in Coconut source)
    """Where a list's item starts, its type, and how far the rest of it is indented."""  #1102 (line in Coconut source)
    start = await getPosition  #1103 (line in Coconut source)
    await gobbleUpToSpaces(3)  #1104 (line in Coconut source)
    pos = await getPosition  #1105 (line in Coconut source)
    kind = await marker  #1106 (line in Coconut source)
    end = await getPosition  #1107 (line in Coconut source)
    await lookAhead(whitespace)  #1108 (line in Coconut source)
    spaces = await choice([  #1109 (line in Coconut source)
        try_(  #1110 (line in Coconut source)
            gobbleUpToSpaces(4).__bind__(  #1111 (line in Coconut source)
                lambda n: notFollowedBy(whitespace).__fmap__(const(n)))),  #1112 (line in Coconut source)
        gobbleSpaces(1),  #1115 (line in Coconut source)
        lookAhead(lineEnd).__fmap__(const(1))])  #1116 (line in Coconut source)
    return pure(  #1118 (line in Coconut source)
        (pos, ListItemData(kind, end.sourceColumn - start.sourceColumn + spaces)))  #1119 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_item_marker)  #1100 (line in Coconut source)


@do  #1123 (line in Coconut source)
async def _add_item(  #1124 (line in Coconut source)
    lists: BlockSpec,  #1125 (line in Coconut source)
    items: BlockSpec,  #1126 (line in Coconut source)
    pos: SourcePos,  #1127 (line in Coconut source)
    item: T.Any  #1128 (line in Coconut source)
    ) -> BlockParser[Unit]:  #1129 (line in Coconut source)
    """Opens an item, in a new list if this isn't one that it can go in."""  #1130 (line in Coconut source)
    tip = await _tip  #1131 (line in Coconut source)
    if bspec(tip).blockParagraph:  #1132 (line in Coconut source)
        await guard_(_can_interrupt(item.listItemType))  #1133 (line in Coconut source)
        await notFollowedBy(blankLine)  #1134 (line in Coconut source)
    if not (  #1135 (line in Coconut source)
        _is_type(lists.blockType, tip)  #1136 (line in Coconut source)
        and _same_list(tip.rootLabel.blockData.listType, item.listItemType)):  #1137 (line in Coconut source)
        await addNodeToStack(  #1139 (line in Coconut source)
            _new_node(lists, pos, blockData=ListData(item.listItemType, TightList())))  #1140 (line in Coconut source)
    return addNodeToStack(_new_node(items, pos, blockData=item))  #1142 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_item)  #1123 (line in Coconut source)


def listItemSpec(marker: BlockParser[ListType]) -> BlockSpec:  #1145 (line in Coconut source)
    """
    listItemSpec :: (Monad m, IsBlock il bl) => BlockParser m il bl ListType -> BlockSpec m il bl
    -- the items of lists, given a parser of what they start with
    """  #1149 (line in Coconut source)

    @do  #1151 (line in Coconut source)
    async def start() -> BlockParser[BlockStartResult]:  #1152 (line in Coconut source)
        pos, item = await _item_marker(marker)  #1153 (line in Coconut source)
        await _add_item(listSpec, spec, pos, item)  #1154 (line in Coconut source)
        return pure(BlockStartMatch())  #1155 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(start, None, lambda: {"BlockParser": lambda: BlockParser, "BlockStartResult": lambda: BlockStartResult})  #1151 (line in Coconut source)


    spec = BlockSpec(  #1157 (line in Coconut source)
        "ListItem",  #1158 (line in Coconut source)
        start(),  #1159 (line in Coconut source)
        _render_all,  #1160 (line in Coconut source)
        lambda indent, _: indent <= 3,  #1161 (line in Coconut source)
        const(True),  #1162 (line in Coconut source)
        blockContinue=_item_continue,  #1163 (line in Coconut source)
        blockFinalize=_item_end)  #1164 (line in Coconut source)
    return spec  #1166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listItemSpec)  #1145 (line in Coconut source)


@do  #1169 (line in Coconut source)
async def _item_continue(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #1170 (line in Coconut source)
    pos = await getPosition  #1171 (line in Coconut source)
# (an item that starts with a blank line can't have a second one)
    if not (node.rootLabel.blockBlanks and not node.subForest) and (  #1173 (line in Coconut source)
        await option(  #1174 (line in Coconut source)
            False,  #1175 (line in Coconut source)
            gobbleSpaces(node.rootLabel.blockData.listItemIndent).__fmap__(const(True)))):  #1176 (line in Coconut source)
        return pure((pos, node))  #1179 (line in Coconut source)
    await lookAhead(blankLine)  #1180 (line in Coconut source)
    return pure((pos, node))  #1181 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_item_continue)  #1169 (line in Coconut source)


def _runs(lines: T.List[int]) -> int:  #1184 (line in Coconut source)
    """How many groups of consecutive lines there are."""  #1185 (line in Coconut source)
    return len({n + i for i, n in enumerate(lines)})  #1186 (line in Coconut source)


# (which is the one that this is on, at the end of a document that doesn't end
#  with a newline: commonmark-0.4 would say that a blank line before that is the
#  item's last one, so the list would be tight)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_runs)  #1184 (line in Coconut source)


_last_line: BlockParser[int] = getPosition.__bind__(lambda pos: (  #1192 (line in Coconut source)
    option(1, eof.__fmap__(const(0 if pos.sourceColumn > 1 else 1))).__fmap__(  #1193 (line in Coconut source)
        _coconut_left_section(_coconut_minus, pos.sourceLine))))  #1194 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1192 (line in Coconut source)


@do  #1199 (line in Coconut source)
async def _item_end(node: BlockNode, parent: BlockNode) -> BlockParser[BlockNode]:  #1200 (line in Coconut source)
    lists = [  #1201 (line in Coconut source)
        child.rootLabel.blockBlanks  #1202 (line in Coconut source)
        for child in node.subForest  #1203 (line in Coconut source)
        if bspec(child).blockType in ("List", "TaskList")]  #1204 (line in Coconut source)
    blanks = sorted(set(flatten([node.rootLabel.blockBlanks, *lists])), reverse=True)  #1206 (line in Coconut source)
    last = await _last_line  #1207 (line in Coconut source)
    at_end = bool(blanks) and blanks[0] >= last  #1208 (line in Coconut source)
    groups = _runs(blanks)  #1209 (line in Coconut source)
    item = node.rootLabel.blockData._replace(  #1210 (line in Coconut source)
        listItemBlanksInside=groups > 1 or groups == 1 and not at_end,  #1211 (line in Coconut source)
        listItemBlanksAtEnd=at_end)  #1212 (line in Coconut source)
    return defaultFinalizer(_with_data(node, blockData=item), parent)  #1214 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_item_end)  #1199 (line in Coconut source)


@_coconut_tco  #1217 (line in Coconut source)
def tightened(node: BlockNode) -> BlockNode:  #1217 (line in Coconut source)
    """A block whose paragraphs are plain text."""  #1218 (line in Coconut source)
    return _coconut_tail_call_of(_with_children)(node, [  #1219 (line in Coconut source)
        _with_data(child, blockSpec=plainSpec) if _is_type("Paragraph", child) else child  #1220 (line in Coconut source)
        for child in node.subForest])  #1221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tightened)  #1217 (line in Coconut source)


@do  #1225 (line in Coconut source)
async def _list_end(node: BlockNode, parent: BlockNode) -> BlockParser[BlockNode]:  #1226 (line in Coconut source)
    items = [child.rootLabel.blockData for child in node.subForest]  #1227 (line in Coconut source)
    loose = any(map(((lambda _coconut_obj: _coconut_obj.listItemBlanksInside) if TYPE_CHECKING else _coconut.operator.attrgetter("listItemBlanksInside")), items)) or any(  #1228 (line in Coconut source)
        map(((lambda _coconut_obj: _coconut_obj.listItemBlanksAtEnd) if TYPE_CHECKING else _coconut.operator.attrgetter("listItemBlanksAtEnd")), items[1:]))  #1229 (line in Coconut source)
    last = await _last_line  #1231 (line in Coconut source)
    blanks = node.rootLabel.blockBlanks  #1232 (line in Coconut source)
    ended = bool(items) and items[0].listItemBlanksAtEnd and blanks[:1] != [last,]  #1233 (line in Coconut source)
    return defaultFinalizer(_with_children(  #1234 (line in Coconut source)
        _with_data(  #1235 (line in Coconut source)
            node,  #1236 (line in Coconut source)
            blockData=node.rootLabel.blockData._replace(  #1237 (line in Coconut source)
                listSpacing=LooseList() if loose else TightList()),  #1238 (line in Coconut source)
            blockBlanks=[last, *blanks] if ended else blanks),  #1240 (line in Coconut source)
        list(node.subForest) if loose else list(map(tightened, node.subForest)))  #1242 (line in Coconut source)
        , parent)  #1243 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list_end)  #1225 (line in Coconut source)


@do  #1246 (line in Coconut source)
async def _render_list(node: BlockNode) -> BlockParser[T.Any]:  #1247 (line in Coconut source)
    output = await getBlockOutput  #1248 (line in Coconut source)
    items = await renderChildren(node)  #1249 (line in Coconut source)
    found = node.rootLabel.blockData  #1250 (line in Coconut source)
    return pure(list_(output, found.listType, found.listSpacing, items))  #1251 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_list)  #1246 (line in Coconut source)


listSpec = BlockSpec(  #1254 (line in Coconut source)
    "List",  #1255 (line in Coconut source)
    parserZero,  #1256 (line in Coconut source)
    _render_list,  #1257 (line in Coconut source)
    blockCanContain=lambda spec: spec.blockType == "ListItem",  #1258 (line in Coconut source)
    blockContinue=_always_continue,  #1259 (line in Coconut source)
    blockFinalize=_list_end)  #1260 (line in Coconut source)


# Lines:


@lazy  #1267 (line in Coconut source)
@do  #1268 (line in Coconut source)
async def _break_start() -> BlockParser[BlockStartResult]:  #1269 (line in Coconut source)
    await nonindentSpaces  #1270 (line in Coconut source)
    pos = await getPosition  #1271 (line in Coconut source)
    first = await satisfyTok(lambda tok: tok.tokContents in ("-", "_", "*"))  #1272 (line in Coconut source)
    rest = await takeWhileTok(  #1273 (line in Coconut source)
        lambda tok: (isinstance)(tok.tokType, Spaces) or tok.tokContents == first.tokContents)  #1274 (line in Coconut source)
    await guard_(sum((not (isinstance)(tok.tokType, Spaces) for tok in rest)) >= 2)  #1276 (line in Coconut source)
    return option(None, atLineEnd.__fmap__(const(True))).__bind__(lambda ended: (  #1277 (line in Coconut source)
        getPosition.__fmap__(BlockStartNoMatchBefore) if ended is None  #1278 (line in Coconut source)
        else addNodeToStack(_new_node(thematicBreakSpec, pos)).__fmap__(  #1279 (line in Coconut source)
            const(BlockStartMatch()))))  #1280 (line in Coconut source)


#: thematicBreakSpec :: (Monad m, IsBlock il bl) => BlockSpec m il bl

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_break_start)  #1267 (line in Coconut source)


thematicBreakSpec = BlockSpec(  #1286 (line in Coconut source)
    "ThematicBreak",  #1287 (line in Coconut source)
    _break_start,  #1288 (line in Coconut source)
    lambda _: _made(thematicBreak),  #1289 (line in Coconut source)
    _coconut_partial(nonindentedStart, [Symbol("-"), Symbol("_"), Symbol("*")]))  #1290 (line in Coconut source)


# Code:


@lazy  #1297 (line in Coconut source)
@do  #1298 (line in Coconut source)
async def _indented_start() -> BlockParser[BlockStartResult]:  #1299 (line in Coconut source)
    await _not_in_paragraph  #1300 (line in Coconut source)
    st = await getState  #1301 (line in Coconut source)
    await guard_(not st.maybeLazy)  #1302 (line in Coconut source)
    await gobbleSpaces(4)  #1303 (line in Coconut source)
    pos = await getPosition  #1304 (line in Coconut source)
    await notFollowedBy(blankLine)  #1305 (line in Coconut source)
    await addNodeToStack(_new_node(indentedCodeSpec, pos))  #1306 (line in Coconut source)
    return pure(BlockStartMatch())  #1307 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indented_start)  #1297 (line in Coconut source)


@_coconut_tco  #1310 (line in Coconut source)
def _indented_continue(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #1310 (line in Coconut source)
    return _coconut_tail_call_of(gobbleSpaces(4).__fmap__(const(())).__alt__(  #1311 (line in Coconut source)
        try_(skipSpaces.__bind__(lambda _: lookAhead(lineEnd)).__fmap__(const(())))  #1312 (line in Coconut source)
        ).__bind__)(lambda _: getPosition.__fmap__(lambda pos: (pos, node)))  #1313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indented_continue)  #1310 (line in Coconut source)


def _is_blank(toks: T.List[Tok]) -> bool:  #1316 (line in Coconut source)
    return all(  #1316 (line in Coconut source)
        ((isinstance)(tok.tokType, (Spaces, LineEnd)) for tok in toks))  #1317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_blank)  #1316 (line in Coconut source)


@_coconut_tco  #1321 (line in Coconut source)
def _indented_end(node: BlockNode, parent: BlockNode) -> BlockParser[BlockNode]:  #1321 (line in Coconut source)
    _coconut_where_blanks_0 = len(list(takewhile(_is_blank, node.rootLabel.blockLines)))  #1325 (line in Coconut source)


#: indentedCodeSpec :: (Monad m, IsBlock il bl) => BlockSpec m il bl
    return _coconut_tail_call_of(defaultFinalizer)(_with_data(  #1322 (line in Coconut source)
        node, blockLines=node.rootLabel.blockLines[_coconut_where_blanks_0:], blockStartPos=node.rootLabel.blockStartPos[_coconut_where_blanks_0:])  #1323 (line in Coconut source)
        , parent)  #1324 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indented_end)  #1321 (line in Coconut source)


indentedCodeSpec = BlockSpec(  #1329 (line in Coconut source)
    "IndentedCode",  #1330 (line in Coconut source)
    _indented_start,  #1331 (line in Coconut source)
    lambda node: _made(lambda output: codeBlock(output, "", untokenize(getBlockText(node)))),  #1332 (line in Coconut source)
    lambda indent, _: indent >= 4,  #1333 (line in Coconut source)
    blockContainsLines=True,  #1334 (line in Coconut source)
    blockContinue=_indented_continue,  #1335 (line in Coconut source)
    blockFinalize=_indented_end)  #1336 (line in Coconut source)

class FencedData(_coconut.typing.NamedTuple("FencedData", [("fence", 'str'), ("fenceLength", 'int'), ("fenceIndent", 'int'), ("fenceInfo", 'str'), ("fenceAttributes", 'Attributes')])):  #1339 (line in Coconut source)
    __slots__ = ()  #1339 (line in Coconut source)
    _coconut_is_data = True  #1339 (line in Coconut source)
    __match_args__ = ('fence', 'fenceLength', 'fenceIndent', 'fenceInfo', 'fenceAttributes')  #1339 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1339 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1339 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1339 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1339 (line in Coconut source)
    def __eq__(self, other):  #1339 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1339 (line in Coconut source)
    def __hash__(self):  #1339 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1339 (line in Coconut source)
    if not TYPE_CHECKING:  #1339 (line in Coconut source)
        fence: str  #1339 (line in Coconut source)
        fenceLength: int  #1339 (line in Coconut source)
        fenceIndent: int  #1339 (line in Coconut source)
        fenceInfo: str  #1339 (line in Coconut source)
        fenceAttributes: Attributes  #1339 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1339 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1339 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1339 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1339 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1339 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fence, fenceLength, fenceIndent, fenceInfo, fenceAttributes,) = _coconut.data_field_getters(5)  #1339 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1339 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fence', 'fenceLength', 'fenceIndent', 'fenceInfo', 'fenceAttributes'))  #1339 (line in Coconut source)


@lazy  #1348 (line in Coconut source)
@do  #1349 (line in Coconut source)
async def _fenced_start() -> BlockParser[BlockStartResult]:  #1350 (line in Coconut source)
    before = await getPosition  #1351 (line in Coconut source)
    await nonindentSpaces  #1352 (line in Coconut source)
    pos = await getPosition  #1353 (line in Coconut source)
    ticks = await many1(symbol("`")).__alt__(many1(symbol("~")))  #1354 (line in Coconut source)
    await guard_(len(ticks) >= 3)  #1355 (line in Coconut source)
    fence = ticks[0].tokContents  #1356 (line in Coconut source)
    await skipSpaces  #1357 (line in Coconut source)
    info = await many(pEscapedSymbol.__alt__(satisfyTok(  #1358 (line in Coconut source)
        lambda tok: not (isinstance)(tok.tokType, LineEnd) and (  #1359 (line in Coconut source)
            fence != "`" or tok.tokContents != "`"))))  #1360 (line in Coconut source)
    await atLineEnd  #1363 (line in Coconut source)
    toks, attributes = await parseFinalAttributes(  #1364 (line in Coconut source)
        False, tokenize("info string", unEntity(info).strip()))  #1365 (line in Coconut source)
    found = FencedData(  #1367 (line in Coconut source)
        fence,  #1368 (line in Coconut source)
        len(ticks),  #1369 (line in Coconut source)
        pos.sourceColumn - before.sourceColumn,  #1370 (line in Coconut source)
        untokenize(toks),  #1371 (line in Coconut source)
        attributes)  #1372 (line in Coconut source)
    await addNodeToStack(_new_node(fencedCodeSpec, pos, blockData=found))  #1374 (line in Coconut source)
    return pure(BlockStartMatch())  #1375 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fenced_start)  #1348 (line in Coconut source)


@do  #1378 (line in Coconut source)
async def _fence_end(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #1379 (line in Coconut source)
    await nonindentSpaces  #1380 (line in Coconut source)
    pos = await getPosition  #1381 (line in Coconut source)
    ticks = await symbols(node.rootLabel.blockData.fence)  #1382 (line in Coconut source)
    await guard_(len(ticks) >= node.rootLabel.blockData.fenceLength)  #1383 (line in Coconut source)
    await skipSpaces  #1384 (line in Coconut source)
    await atLineEnd  #1385 (line in Coconut source)
    await endOfBlock  #1386 (line in Coconut source)
    return pure((pos, node))  #1387 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fence_end)  #1378 (line in Coconut source)


@do  #1390 (line in Coconut source)
async def _fenced_line(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #1391 (line in Coconut source)
    pos = await getPosition  #1392 (line in Coconut source)
    await gobbleUpToSpaces(node.rootLabel.blockData.fenceIndent)  #1393 (line in Coconut source)
    return pure((pos, node))  #1394 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fenced_line)  #1390 (line in Coconut source)


@_coconut_tco  #1397 (line in Coconut source)
def _render_fenced(node: BlockNode) -> BlockParser[T.Any]:  #1397 (line in Coconut source)
    _coconut_where_found_0: FencedData = node.rootLabel.blockData  #1401 (line in Coconut source)


#: fencedCodeSpec :: (Monad m, IsBlock il bl) => BlockSpec m il bl
    return _coconut_tail_call_of(_made)(lambda output: addAttributes(_coconut_where_found_0.fenceAttributes, codeBlock(  #1398 (line in Coconut source)
        output, _coconut_where_found_0.fenceInfo, untokenize(getBlockText(node)[1:]))))  #1399 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_fenced)  #1397 (line in Coconut source)


fencedCodeSpec = BlockSpec(  #1405 (line in Coconut source)
    "FencedCode",  #1406 (line in Coconut source)
    _fenced_start,  #1407 (line in Coconut source)
    _render_fenced,  #1408 (line in Coconut source)
    _coconut_partial(nonindentedStart, [Symbol("`"), Symbol("~")]),  #1409 (line in Coconut source)
    blockContainsLines=True,  #1410 (line in Coconut source)
    blockContinue=lambda node: try_(_fence_end(node)).__alt__(_fenced_line(node)))  #1411 (line in Coconut source)


# HTML, whose blocks CommonMark has seven kinds of, that start and end differently:


_verbatim = ("script", "pre", "style", "textarea")  #1418 (line in Coconut source)

_block_tags = frozenset("""
    address article aside base basefont blockquote body caption center col colgroup dd details dialog dir div dl dt
    fieldset figcaption figure footer form frame frameset h1 h2 h3 h4 h5 h6 head header hr html iframe legend li link
    main menu menuitem nav noframes ol optgroup option p param search section summary table tbody td tfoot th thead
    title tr track ul
""".split())  #1425 (line in Coconut source)


def _symbols_of(text: str) -> BlockParser[T.Any]:  #1428 (line in Coconut source)
    return reduce(  #1428 (line in Coconut source)
        lambda p, q: p.__bind__(lambda _: q), map(symbol, text))  #1429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_symbols_of)  #1428 (line in Coconut source)


_after_name: BlockParser[T.Any] = choice([spaceTok, symbol(">"), lookAhead(lineEnd)])  #1433 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1433 (line in Coconut source)


@lazy  #1436 (line in Coconut source)
@do  #1437 (line in Coconut source)
async def _whole_tag() -> BlockParser[T.Any]:  #1438 (line in Coconut source)
    toks = await htmlOpenTag.__alt__(htmlClosingTag)  #1439 (line in Coconut source)
    await guard_(not any(((isinstance)(tok.tokType, LineEnd) for tok in toks)))  #1440 (line in Coconut source)
    await skipSpaces  #1441 (line in Coconut source)
    return lookAhead(lineEnd)  #1442 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_whole_tag)  #1436 (line in Coconut source)


_html_starts: T.List[BlockParser[T.Any]] = list(map(try_, [  #1445 (line in Coconut source)
    satisfyWord(_coconut_partial(isOneOfCI, _verbatim)).__bind__(lambda _: _after_name),  #1446 (line in Coconut source)
    _symbols_of("!--"),  #1447 (line in Coconut source)
    symbol("?"),  #1448 (line in Coconut source)
    symbol("!").__bind__(  #1449 (line in Coconut source)
        lambda _: satisfyWord(lambda word: word[0].isascii() and word[0].isalpha())),  #1450 (line in Coconut source)
    _symbols_of("![").__bind__(lambda _: satisfyWord((_coconut_complex_partial(_coconut.operator.eq, {1: "CDATA"}, 2, ())))).__bind__(  #1452 (line in Coconut source)
        lambda _: symbol("[")),  #1453 (line in Coconut source)
    optional(symbol("/")).__bind__(lambda _: satisfyWord(_coconut_partial(isOneOfCI, _block_tags))).__bind__(  #1455 (line in Coconut source)
        lambda _: _after_name.__alt__(_symbols_of("/>"))),  #1456 (line in Coconut source)
    _whole_tag]))  #1458 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1445 (line in Coconut source)


@_coconut_tco  #1462 (line in Coconut source)
def _skip_to(ending: BlockParser[T.Any]) -> BlockParser[Unit]:  #1462 (line in Coconut source)
    return _coconut_tail_call_of(try_)(  #1463 (line in Coconut source)
        skipManyTill(  #1464 (line in Coconut source)
            satisfyTok(lambda tok: not (isinstance)(tok.tokType, LineEnd)), try_(ending)))  #1465 (line in Coconut source)


# (the last two kinds go on until a blank line)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_skip_to)  #1462 (line in Coconut source)


_html_ends: T.List[BlockParser[Unit]] = list(map(_skip_to, [  #1471 (line in Coconut source)
    _symbols_of("</").__bind__(lambda _: satisfyWord(_coconut_partial(isOneOfCI, _verbatim))).__bind__(  #1472 (line in Coconut source)
        lambda _: symbol(">")),  #1473 (line in Coconut source)
    _symbols_of("-->"),  #1475 (line in Coconut source)
    _symbols_of("?>"),  #1476 (line in Coconut source)
    symbol(">"),  #1477 (line in Coconut source)
    _symbols_of("]]>")]))  #1478 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1471 (line in Coconut source)


@lazy  #1482 (line in Coconut source)
@do  #1483 (line in Coconut source)
async def _html_line() -> BlockParser[int]:  #1484 (line in Coconut source)
    """The first line of a block of HTML, and what kind it is, or 0 if it also ends there."""  #1485 (line in Coconut source)
    await nonindentSpaces  #1486 (line in Coconut source)
    await symbol("<")  #1487 (line in Coconut source)
    kind = await lookAhead(  #1488 (line in Coconut source)
        choice([p.__fmap__(const(n)) for n, p in enumerate(_html_starts, 1)]))  #1489 (line in Coconut source)
    finished = await option(  #1491 (line in Coconut source)
        False, _html_ends[kind - 1].__fmap__(const(True)) if kind <= 5 else parserZero)  #1492 (line in Coconut source)
    if kind == 7:  #1494 (line in Coconut source)
        await _not_in_paragraph  #1495 (line in Coconut source)
    await takeWhileTok(lambda tok: not (isinstance)(tok.tokType, LineEnd))  #1496 (line in Coconut source)
    return pure(0 if finished else kind)  #1497 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_html_line)  #1482 (line in Coconut source)


@lazy  #1500 (line in Coconut source)
@do  #1501 (line in Coconut source)
async def _html_start() -> BlockParser[BlockStartResult]:  #1502 (line in Coconut source)
    pos = await getPosition  #1503 (line in Coconut source)
    kind, toks = await withRaw(_html_line)  #1504 (line in Coconut source)
    await addNodeToStack(_new_node(rawHtmlSpec, pos, blockData=kind, blockLines=[toks,]))  #1505 (line in Coconut source)
    return pure(BlockStartMatch())  #1506 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_html_start)  #1500 (line in Coconut source)


@do  #1509 (line in Coconut source)
async def _html_continue(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #1510 (line in Coconut source)
    pos = await getPosition  #1511 (line in Coconut source)
    kind = node.rootLabel.blockData  #1512 (line in Coconut source)
    await guard_(kind)  #1513 (line in Coconut source)
    if kind >= 6:  #1514 (line in Coconut source)
        await notFollowedBy(blankLine)  #1515 (line in Coconut source)
        return pure((pos, node))  #1516 (line in Coconut source)
    if not await option(False, lookAhead(_html_ends[kind - 1]).__fmap__(const(True))):  #1517 (line in Coconut source)
        return pure((pos, node))  #1518 (line in Coconut source)
    await endOfBlock  #1519 (line in Coconut source)
    toks = await takeWhileTok(lambda tok: not (isinstance)(tok.tokType, LineEnd))  #1520 (line in Coconut source)
    ending = await option([], lookAhead(lineEnd).__fmap__(lambda tok: [tok,]))  #1521 (line in Coconut source)
    return pure((  #1522 (line in Coconut source)
            pos,  #1524 (line in Coconut source)
            _with_data(  #1525 (line in Coconut source)
                node, blockData=0, blockLines=[toks + ending, *node.rootLabel.blockLines])))  #1526 (line in Coconut source)


#: rawHtmlSpec :: (Monad m, IsBlock il bl) => BlockSpec m il bl

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_html_continue)  #1509 (line in Coconut source)


rawHtmlSpec = BlockSpec(  #1533 (line in Coconut source)
    "RawHTML",  #1534 (line in Coconut source)
    _html_start,  #1535 (line in Coconut source)
    lambda node: _made(  #1536 (line in Coconut source)
        lambda output: rawBlock(output, Format("html"), untokenize(getBlockText(node)))),  #1537 (line in Coconut source)
    _coconut_partial(nonindentedStart, [Symbol("<"),]),  #1539 (line in Coconut source)
    blockContainsLines=True,  #1540 (line in Coconut source)
    blockContinue=lambda node: try_(_html_continue(node)))  #1541 (line in Coconut source)

#: defaultBlockSpecs :: (Monad m, IsBlock il bl) => [BlockSpec m il bl]
defaultBlockSpecs: T.List[BlockSpec] = [  #1545 (line in Coconut source)
    indentedCodeSpec,  #1546 (line in Coconut source)
    fencedCodeSpec,  #1547 (line in Coconut source)
    blockQuoteSpec,  #1548 (line in Coconut source)
    atxHeadingSpec,  #1549 (line in Coconut source)
    setextHeadingSpec,  #1550 (line in Coconut source)
    thematicBreakSpec,  #1551 (line in Coconut source)
    listItemSpec(bulletListMarker.__alt__(orderedListMarker)),  #1552 (line in Coconut source)
    rawHtmlSpec,  #1553 (line in Coconut source)
    attributeSpec]  #1554 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1545 (line in Coconut source)


__all__ = [  #1558 (line in Coconut source)
    "BlockStartResult",  #1559 (line in Coconut source)
    "anyBlockStart",  #1560 (line in Coconut source)
    "noBlockStart",  #1561 (line in Coconut source)
    "nonindentedStart",  #1562 (line in Coconut source)
    "defaultFinalizer",  #1563 (line in Coconut source)
    "BlockSpec",  #1564 (line in Coconut source)
    "BlockData",  #1565 (line in Coconut source)
    "defBlockData",  #1566 (line in Coconut source)
    "BPState",  #1567 (line in Coconut source)
    "getBlockOutput",  #1568 (line in Coconut source)
    "bspec",  #1569 (line in Coconut source)
    "mkBlockParser",  #1570 (line in Coconut source)
    "collapseNodeStack",  #1571 (line in Coconut source)
    "endOfBlock",  #1572 (line in Coconut source)
    "addNodeToStack",  #1573 (line in Coconut source)
    "interruptsParagraph",  #1574 (line in Coconut source)
    "getBlockText",  #1575 (line in Coconut source)
    "removeIndent",  #1576 (line in Coconut source)
    "runInlineParser",  #1577 (line in Coconut source)
    "renderChildren",  #1578 (line in Coconut source)
    "docSpec",  #1579 (line in Coconut source)
    "refLinkDefSpec",  #1580 (line in Coconut source)
    "linkReferenceDef",  #1581 (line in Coconut source)
    "extractReferenceLinks",  #1582 (line in Coconut source)
    "paraSpec",  #1583 (line in Coconut source)
    "plainSpec",  #1584 (line in Coconut source)
    "attributeSpec",  #1585 (line in Coconut source)
    "parseFinalAttributes",  #1586 (line in Coconut source)
    "atxHeadingSpec",  #1587 (line in Coconut source)
    "setextHeadingSpec",  #1588 (line in Coconut source)
    "blockQuoteSpec",  #1589 (line in Coconut source)
    "ListData",  #1590 (line in Coconut source)
    "ListItemData",  #1591 (line in Coconut source)
    "getParentListType",  #1592 (line in Coconut source)
    "bulletListMarker",  #1593 (line in Coconut source)
    "orderedListMarker",  #1594 (line in Coconut source)
    "listItemSpec",  #1595 (line in Coconut source)
    "tightened",  #1596 (line in Coconut source)
    "listSpec",  #1597 (line in Coconut source)
    "thematicBreakSpec",  #1598 (line in Coconut source)
    "indentedCodeSpec",  #1599 (line in Coconut source)
    "FencedData",  #1600 (line in Coconut source)
    "fencedCodeSpec",  #1601 (line in Coconut source)
    "rawHtmlSpec",  #1602 (line in Coconut source)
    "defaultBlockSpecs",  #1603 (line in Coconut source)
    "BlockParser",  #1604 (line in Coconut source)
    "BlockNode",  #1605 (line in Coconut source)
    "BlockStartMatch",  #1606 (line in Coconut source)
    "BlockStartNoMatchBefore"]  #1607 (line in Coconut source)
