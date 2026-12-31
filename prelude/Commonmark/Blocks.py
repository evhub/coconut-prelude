#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc47ee04f

# Compiled with Coconut version 3.4.0-post_dev116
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
    _coconut_header_info = ('3.4.0-post_dev116', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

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
if not TYPE_CHECKING: _coconut_union_BlockStartResult = _coconut.class_named(_coconut_py_str('BlockStartResult'))(_coconut_union_BlockStartResult)  #126 (line in Coconut source)
class BlockStartMatch(_coconut_union_BlockStartResult, _coconut.collections.namedtuple("BlockStartMatch", ()), _coconut.union_variant):  #132 (line in Coconut source)
    __slots__ = ()  #132 (line in Coconut source)
    _coconut_is_data = True  #132 (line in Coconut source)
    __match_args__ = ()  #132 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #132 (line in Coconut source)
    def __eq__(self, other):  #132 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #132 (line in Coconut source)
    def __hash__(self):  #132 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #132 (line in Coconut source)
    if not TYPE_CHECKING:  #132 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #132 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #132 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #132 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #132 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #132 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #132 (line in Coconut source)

class BlockStartNoMatchBefore(_coconut_union_BlockStartResult, _coconut.NamedTuple("BlockStartNoMatchBefore", [("before", 'SourcePos')]), _coconut.union_variant):  #133 (line in Coconut source)
    __slots__ = ()  #133 (line in Coconut source)
    _coconut_is_data = True  #133 (line in Coconut source)
    __match_args__ = ('before',)  #133 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #133 (line in Coconut source)
    def __eq__(self, other):  #133 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #133 (line in Coconut source)
    def __hash__(self):  #133 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #133 (line in Coconut source)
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
    BlockStartResult: _coconut.typing.TypeAlias = BlockStartMatch | BlockStartNoMatchBefore  #126 (line in Coconut source)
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
    return _coconut_tail_call_of(getPosition.__fmap__)(lambda pos: (pos, node))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_always_continue)  #163 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def defaultFinalizer(child: BlockNode, parent: BlockNode) -> BlockParser[BlockNode]:  #168 (line in Coconut source)
    """
    defaultFinalizer :: Monad m => BlockNode m il bl -> BlockNode m il bl -> BlockParser m il bl (BlockNode m il bl)
    -- adds a block that's finished to the one that it's in
    """  #172 (line in Coconut source)
    ident_ = dict(child.rootLabel.blockAttributes).get("id")  #173 (line in Coconut source)
    added = _with_children(parent, [_closed(child), *parent.subForest])  #174 (line in Coconut source)
    # (not `pure`, so that a deeply nested block is finished one step at a time)
    if ident_ is None:  #176 (line in Coconut source)
        return _coconut_tail_call_of(parserReturn)(added)  #176 (line in Coconut source)
    return _coconut_tail_call_of(updateState(  #176 (line in Coconut source)
        lambda st: st._replace(counters=st.counters | {"identifier:" + ident_: 0})  #177 (line in Coconut source)
        ).__fmap__)(const(added))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultFinalizer)  #168 (line in Coconut source)


class BlockSpec(_coconut.NamedTuple("BlockSpec", [("blockType", 'str'), ("blockStart", 'BlockParser[BlockStartResult]'), ("blockConstructor", '_coconut.typing.Callable[[BlockNode], BlockParser[T.Any]]'), ("blockCanStart", '_coconut.typing.Callable[[int, TokType], bool]'), ("blockCanContain", '_coconut.typing.Callable[[BlockSpec], bool]'), ("blockContainsLines", 'bool'), ("blockParagraph", 'bool'), ("blockContinue", '_coconut.typing.Callable[[BlockNode], BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]]'), ("blockFinalize", '_coconut.typing.Callable[[BlockNode, BlockNode], BlockParser[BlockNode]]')])):  #181 (line in Coconut source)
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
    """  #208 (line in Coconut source)
    __slots__ = ()  #181 (line in Coconut source)
    _coconut_is_data = True  #181 (line in Coconut source)
    __match_args__ = ('blockType', 'blockStart', 'blockConstructor', 'blockCanStart', 'blockCanContain', 'blockContainsLines', 'blockParagraph', 'blockContinue', 'blockFinalize')  #181 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #181 (line in Coconut source)
    def __eq__(self, other):  #181 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #181 (line in Coconut source)
    def __hash__(self):  #181 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #181 (line in Coconut source)
    if not TYPE_CHECKING:  #181 (line in Coconut source)
        blockType: str  #181 (line in Coconut source)
        blockStart: BlockParser[BlockStartResult]  #181 (line in Coconut source)
        blockConstructor: _coconut.typing.Callable[[BlockNode], BlockParser[T.Any]]  #181 (line in Coconut source)
        blockCanStart: _coconut.typing.Callable[[int, TokType], bool]  #181 (line in Coconut source)
        blockCanContain: _coconut.typing.Callable[[BlockSpec], bool]  #181 (line in Coconut source)
        blockContainsLines: bool  #181 (line in Coconut source)
        blockParagraph: bool  #181 (line in Coconut source)
        blockContinue: _coconut.typing.Callable[[BlockNode], BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]]  #181 (line in Coconut source)
        blockFinalize: _coconut.typing.Callable[[BlockNode, BlockNode], BlockParser[BlockNode]]  #181 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #181 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #181 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #181 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #181 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (blockType, blockStart, blockConstructor, blockCanStart, blockCanContain, blockContainsLines, blockParagraph, blockContinue, blockFinalize,) = _coconut.data_field_getters(9)  #181 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #181 (line in Coconut source)
    def __new__(cls,  #181 (line in Coconut source)
        blockType: str,  #182 (line in Coconut source)
        blockStart: BlockParser[BlockStartResult],  #183 (line in Coconut source)
        blockConstructor: _coconut.typing.Callable[[BlockNode], BlockParser[T.Any]],  #184 (line in Coconut source)
        blockCanStart: _coconut.typing.Callable[[int, TokType], bool]=noBlockStart,  #185 (line in Coconut source)
        blockCanContain: _coconut.typing.Callable[[BlockSpec], bool]=const(False),  #186 (line in Coconut source)
        blockContainsLines: bool=False,  #187 (line in Coconut source)
        blockParagraph: bool=False,  #188 (line in Coconut source)
        blockContinue: _coconut.typing.Callable[[BlockNode], BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]]=_no_continue,  #189 (line in Coconut source)
        blockFinalize: _coconut.typing.Callable[[BlockNode, BlockNode], BlockParser[BlockNode]]=defaultFinalizer):  #190 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (blockType, blockStart, blockConstructor, blockCanStart, blockCanContain, blockContainsLines, blockParagraph, blockContinue, blockFinalize))  #181 (line in Coconut source)
    if not TYPE_CHECKING:  #181 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0], 4: __new__.__defaults__[1], 5: __new__.__defaults__[2], 6: __new__.__defaults__[3], 7: __new__.__defaults__[4], 8: __new__.__defaults__[5]}  #181 (line in Coconut source)
        _field_defaults = {"blockCanStart": __new__.__defaults__[0], "blockCanContain": __new__.__defaults__[1], "blockContainsLines": __new__.__defaults__[2], "blockParagraph": __new__.__defaults__[3], "blockContinue": __new__.__defaults__[4], "blockFinalize": __new__.__defaults__[5]}  #181 (line in Coconut source)

    def __repr__(self) -> str:  #209 (line in Coconut source)
        return f"<BlockSpec {self.blockType}>"  #209 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('blockType', 'blockStart', 'blockConstructor', 'blockCanStart', 'blockCanContain', 'blockContainsLines', 'blockParagraph', 'blockContinue', 'blockFinalize'))  #209 (line in Coconut source)

class BlockData(_coconut.NamedTuple("BlockData", [("blockSpec", 'BlockSpec'), ("blockLines", 'T.List[T.List[Tok]]'), ("blockStartPos", 'T.List[SourcePos]'), ("blockData", 'T.Any'), ("blockBlanks", 'T.List[int]'), ("blockAttributes", 'Attributes')])):  #212 (line in Coconut source)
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
    """  #231 (line in Coconut source)


    __slots__ = ()  #212 (line in Coconut source)
    _coconut_is_data = True  #212 (line in Coconut source)
    __match_args__ = ('blockSpec', 'blockLines', 'blockStartPos', 'blockData', 'blockBlanks', 'blockAttributes')  #212 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #212 (line in Coconut source)
    def __eq__(self, other):  #212 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #212 (line in Coconut source)
    def __hash__(self):  #212 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #212 (line in Coconut source)
    if not TYPE_CHECKING:  #212 (line in Coconut source)
        blockSpec: BlockSpec  #212 (line in Coconut source)
        blockLines: T.List[T.List[Tok]]  #212 (line in Coconut source)
        blockStartPos: T.List[SourcePos]  #212 (line in Coconut source)
        blockData: T.Any  #212 (line in Coconut source)
        blockBlanks: T.List[int]  #212 (line in Coconut source)
        blockAttributes: Attributes  #212 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #212 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #212 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #212 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #212 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #212 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (blockSpec, blockLines, blockStartPos, blockData, blockBlanks, blockAttributes,) = _coconut.data_field_getters(6)  #212 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #212 (line in Coconut source)
    def __new__(cls,  #212 (line in Coconut source)
        blockSpec: BlockSpec,  #213 (line in Coconut source)
        blockLines: T.List[T.List[Tok]]=[],  #214 (line in Coconut source)
        blockStartPos: T.List[SourcePos]=[],  #215 (line in Coconut source)
        blockData: T.Any=(),  #216 (line in Coconut source)
        blockBlanks: T.List[int]=[],  #217 (line in Coconut source)
        blockAttributes: Attributes=()):  #218 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (blockSpec, blockLines, blockStartPos, blockData, blockBlanks, blockAttributes))  #212 (line in Coconut source)
    if not TYPE_CHECKING:  #212 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4]}  #212 (line in Coconut source)
        _field_defaults = {"blockLines": __new__.__defaults__[0], "blockStartPos": __new__.__defaults__[1], "blockData": __new__.__defaults__[2], "blockBlanks": __new__.__defaults__[3], "blockAttributes": __new__.__defaults__[4]}  #212 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('blockSpec', 'blockLines', 'blockStartPos', 'blockData', 'blockBlanks', 'blockAttributes'))  #212 (line in Coconut source)

def defBlockData(spec: BlockSpec) -> BlockData:  #234 (line in Coconut source)
    """
    defBlockData :: BlockSpec m il bl -> BlockData m il bl
    """  #237 (line in Coconut source)
    return BlockData(spec)  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defBlockData)  #234 (line in Coconut source)


class BPState(_coconut.NamedTuple("BPState", [("bpOutput", 'T.Any'), ("referenceMap", 'ReferenceMap'), ("inlineParser", '_coconut.typing.Callable[[ReferenceMap, T.List[Tok]], Either[ParseError, T.Any]]'), ("nodeStack", 'T.List[BlockNode]'), ("blockMatched", 'bool'), ("maybeLazy", 'bool'), ("maybeBlank", 'bool'), ("counters", 'frozendict[str, T.Any]'), ("failurePositions", 'frozendict[str, SourcePos]'), ("attributeParsers", 'T.List[BlockParser[Attributes]]'), ("nextAttributes", 'Attributes')])):  #241 (line in Coconut source)
    """
    data BPState m il bl
    -- the state of a BlockParser. bpOutput is the type to parse to, and the
    --  first of the nodeStack is the innermost block
    """  #258 (line in Coconut source)


    #: getBlockOutput :: BlockParser m il bl (Proxy bl)
    #: -- the type to parse to
    __slots__ = ()  #241 (line in Coconut source)
    _coconut_is_data = True  #241 (line in Coconut source)
    __match_args__ = ('bpOutput', 'referenceMap', 'inlineParser', 'nodeStack', 'blockMatched', 'maybeLazy', 'maybeBlank', 'counters', 'failurePositions', 'attributeParsers', 'nextAttributes')  #241 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #241 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #241 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #241 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #241 (line in Coconut source)
    def __eq__(self, other):  #241 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #241 (line in Coconut source)
    def __hash__(self):  #241 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #241 (line in Coconut source)
    if not TYPE_CHECKING:  #241 (line in Coconut source)
        bpOutput: T.Any  #241 (line in Coconut source)
        referenceMap: ReferenceMap  #241 (line in Coconut source)
        inlineParser: _coconut.typing.Callable[[ReferenceMap, T.List[Tok]], Either[ParseError, T.Any]]  #241 (line in Coconut source)
        nodeStack: T.List[BlockNode]  #241 (line in Coconut source)
        blockMatched: bool  #241 (line in Coconut source)
        maybeLazy: bool  #241 (line in Coconut source)
        maybeBlank: bool  #241 (line in Coconut source)
        counters: frozendict[str, T.Any]  #241 (line in Coconut source)
        failurePositions: frozendict[str, SourcePos]  #241 (line in Coconut source)
        attributeParsers: T.List[BlockParser[Attributes]]  #241 (line in Coconut source)
        nextAttributes: Attributes  #241 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #241 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #241 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #241 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #241 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #241 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bpOutput, referenceMap, inlineParser, nodeStack, blockMatched, maybeLazy, maybeBlank, counters, failurePositions, attributeParsers, nextAttributes,) = _coconut.data_field_getters(11)  #241 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #241 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bpOutput', 'referenceMap', 'inlineParser', 'nodeStack', 'blockMatched', 'maybeLazy', 'maybeBlank', 'counters', 'failurePositions', 'attributeParsers', 'nextAttributes'))  #241 (line in Coconut source)

getBlockOutput: BlockParser[T.Any] = getState.__fmap__(((lambda _coconut_obj: _coconut_obj.bpOutput) if TYPE_CHECKING else _coconut.operator.attrgetter("bpOutput")))  #263 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #263 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def _modify(**changes: T.Any) -> BlockParser[Unit]:  #266 (line in Coconut source)
    return _coconut_tail_call_of(updateState)(_coconut.operator.methodcaller("_replace", **changes))  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_modify)  #266 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def _with_data(node: BlockNode, **changes: T.Any) -> BlockNode:  #269 (line in Coconut source)
    return _coconut_tail_call_of(node._replace)(rootLabel=node.rootLabel._replace(**changes))  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_data)  #269 (line in Coconut source)


@_coconut_tco  #273 (line in Coconut source)
def _with_children(  #273 (line in Coconut source)
    node: BlockNode,  #274 (line in Coconut source)
    children: T.List[BlockNode]  #275 (line in Coconut source)
    ) -> BlockNode:  #276 (line in Coconut source)
    return _coconut_tail_call_of(node._replace)(subForest=children)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_children)  #273 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def _new_node(spec: BlockSpec, pos: SourcePos, **changes: T.Any) -> BlockNode:  #279 (line in Coconut source)
    return _coconut_tail_call_of(Node)(BlockData(spec, blockStartPos=[pos,], **changes), [])  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_node)  #279 (line in Coconut source)


def bspec(node: BlockNode) -> BlockSpec:  #283 (line in Coconut source)
    """
    bspec :: BlockNode m il bl -> BlockSpec m il bl
    """  #286 (line in Coconut source)
    return node.rootLabel.blockSpec  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bspec)  #283 (line in Coconut source)


def _is_type(name: str, node: BlockNode) -> bool:  #290 (line in Coconut source)
    return bspec(node).blockType == name  #290 (line in Coconut source)


#: _tip: the innermost block
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_type)  #290 (line in Coconut source)


_tip: BlockParser[BlockNode] = getState.__fmap__(lambda st: st.nodeStack[0])  #294 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #294 (line in Coconut source)


# Reading lines:


@_coconut_tco  #300 (line in Coconut source)
def mkBlockParser(  #300 (line in Coconut source)
    output: T.Any,  #301 (line in Coconut source)
    specs: _coconut.typing.Sequence[BlockSpec],  #302 (line in Coconut source)
    finalParsers: _coconut.typing.Sequence[BlockParser[T.Any]],  #303 (line in Coconut source)
    inlines: _coconut.typing.Callable[[ReferenceMap, T.List[Tok]], Either[ParseError, T.Any]],  #304 (line in Coconut source)
    attributes: T.List[BlockParser[Attributes]],  #305 (line in Coconut source)
    toks: T.List[Tok]  #306 (line in Coconut source)
    ) -> Either[ParseError, T.Any]:  #307 (line in Coconut source)
    """
    mkBlockParser :: (Monad m, IsBlock il bl) => [BlockSpec m il bl] -> [BlockParser m il bl bl]
      -> (ReferenceMap -> [Tok] -> m (Either ParseError il)) -> [BlockParser m il bl Attributes]
      -> [Tok] -> m (Either ParseError bl)
    -- first, it's given the type to parse to
    """  #313 (line in Coconut source)
    return _coconut_tail_call_of(runParser)(  #314 (line in Coconut source)
        (setPosition(toks[0].tokPos) if toks else pure(())).__bind__(  #315 (line in Coconut source)
            lambda _: _document(specs, finalParsers)),  #316 (line in Coconut source)
        BPState(  #318 (line in Coconut source)
            output,  #319 (line in Coconut source)
            emptyReferenceMap,  #320 (line in Coconut source)
            inlines,  #321 (line in Coconut source)
            [Node(BlockData(docSpec), []),],  #322 (line in Coconut source)
            False,  #323 (line in Coconut source)
            True,  #324 (line in Coconut source)
            True,  #325 (line in Coconut source)
            frozendict(),  #326 (line in Coconut source)
            frozendict(),  #327 (line in Coconut source)
            attributes, ()),  #328 (line in Coconut source)
        "source",  #331 (line in Coconut source)
        toks)  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkBlockParser)  #300 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def _closed(node: BlockNode) -> BlockNode:  #336 (line in Coconut source)
    """A block that nothing more is added to, whose children have the first one first."""  #337 (line in Coconut source)
    return _coconut_tail_call_of(_with_children)(node, list(reversed(node.subForest)))  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_closed)  #336 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def _blocks_of(nodes: T.List[BlockNode]) -> _coconut.typing.Iterable[BlockNode]:  #341 (line in Coconut source)
    """All of the blocks in these, each of them before those inside of it."""  #342 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(lambda todo: (todo[0], [*todo[0].subForest, *todo[1:]]) if todo else None, nodes)  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_blocks_of)  #341 (line in Coconut source)


@do  #346 (line in Coconut source)
async def _document(  #347 (line in Coconut source)
    specs: _coconut.typing.Sequence[BlockSpec],  #348 (line in Coconut source)
    final: _coconut.typing.Sequence[BlockParser[T.Any]]  #349 (line in Coconut source)
    ) -> BlockParser[T.Any]:  #350 (line in Coconut source)
    line = _line(specs)  #351 (line in Coconut source)
    await many(lookAhead(anyTok).__bind__(lambda _: line))  #352 (line in Coconut source)
    st = await getState  #353 (line in Coconut source)
    tree = await collapseNodeStack(st.nodeStack)  #354 (line in Coconut source)
    await _modify(nodeStack=[_closed(tree),])  #355 (line in Coconut source)
    endings = [await p for p in final]  #356 (line in Coconut source)
    document = await _tip  #357 (line in Coconut source)
    body = await bspec(document).blockConstructor(document)  #358 (line in Coconut source)
    return pure(reduce(mappend, endings, body))  #359 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_document)  #346 (line in Coconut source)


@_coconut_tco  #362 (line in Coconut source)
def _line(specs: _coconut.typing.Sequence[BlockSpec]) -> BlockParser[Unit]:  #362 (line in Coconut source)
    starts = _block_starts(specs)  #363 (line in Coconut source)

    @do  #365 (line in Coconut source)
    async def line() -> BlockParser[Unit]:  #366 (line in Coconut source)
        await _modify(  #367 (line in Coconut source)
            blockMatched=True,  #368 (line in Coconut source)
            maybeLazy=True,  #369 (line in Coconut source)
            maybeBlank=True,  #370 (line in Coconut source)
            failurePositions=frozendict())  #371 (line in Coconut source)
        before = await getState  #373 (line in Coconut source)
        matched, unmatched = await _check_continue(list(reversed(before.nodeStack)), [])  #374 (line in Coconut source)
        await updateState(lambda st: st._replace(  #375 (line in Coconut source)
            maybeLazy=st.maybeLazy  #376 (line in Coconut source)
            and bool(unmatched)  #377 (line in Coconut source)
            and bspec(unmatched[0]).blockParagraph))  #378 (line in Coconut source)
        lazily = await getState  #380 (line in Coconut source)
        if unmatched:  #381 (line in Coconut source)
            closed = await collapseNodeStack([*unmatched, matched[0]])  #382 (line in Coconut source)
            await _modify(nodeStack=[closed, *matched[1:]])  #383 (line in Coconut source)
        else:  #384 (line in Coconut source)
            await _modify(nodeStack=matched)  #385 (line in Coconut source)
        blank = await option(False, lookAhead(blankLine).__fmap__(const(True)))  #386 (line in Coconut source)
        if not blank:  #387 (line in Coconut source)
            await _start_or_go_on(starts, lazily)  #388 (line in Coconut source)
        tip = await _tip  #389 (line in Coconut source)
        if bspec(tip).blockParagraph:  #390 (line in Coconut source)
            await skipSpaces  #391 (line in Coconut source)
        pos = await getPosition  #392 (line in Coconut source)
        toks = await restOfLine  #393 (line in Coconut source)
        return updateState(  #394 (line in Coconut source)
            lambda st: st._replace(  #395 (line in Coconut source)
                nodeStack=[_with_line(st, blank, pos, toks), *st.nodeStack[1:]]))  #396 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(line, None, lambda: {"BlockParser": lambda: BlockParser, "Unit": lambda: Unit})  #365 (line in Coconut source)


    return _coconut_tail_call_of(line)()  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line)  #362 (line in Coconut source)


@_coconut_tco  #403 (line in Coconut source)
def _with_line(  #403 (line in Coconut source)
    st: BPState,  #404 (line in Coconut source)
    blank: bool,  #405 (line in Coconut source)
    pos: SourcePos,  #406 (line in Coconut source)
    toks: T.List[Tok]  #407 (line in Coconut source)
    ) -> BlockNode:  #408 (line in Coconut source)
    _coconut_where_tip_0 = st.nodeStack[0]  #417 (line in Coconut source)


    if bspec(_coconut_where_tip_0).blockContainsLines:  #411 (line in Coconut source)
        return _coconut_tail_call_of(_with_data)(_coconut_where_tip_0, blockLines=[toks, *_coconut_where_tip_0.rootLabel.blockLines])  #410 (line in Coconut source)
    if st.maybeBlank and blank:  #414 (line in Coconut source)
        return _coconut_tail_call_of(_with_data)(_coconut_where_tip_0, blockBlanks=[pos.sourceLine, *_coconut_where_tip_0.rootLabel.blockBlanks])  #413 (line in Coconut source)
    return _coconut_where_tip_0  #414 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_line)  #403 (line in Coconut source)


@do  #420 (line in Coconut source)
async def _start_or_go_on(  #421 (line in Coconut source)
    starts: BlockParser[Unit],  #422 (line in Coconut source)
    lazily: BPState  #423 (line in Coconut source)
    ) -> BlockParser[Unit]:  #424 (line in Coconut source)
    """Starts the blocks that a line does, or else goes on with a paragraph."""  #425 (line in Coconut source)
    started = await option(  #426 (line in Coconut source)
        False, starts.__bind__(lambda _: many(starts)).__fmap__(const(True)))  #427 (line in Coconut source)
    st = await getState  #429 (line in Coconut source)
    if not started and st.maybeLazy:  #430 (line in Coconut source)
        # (a line that's still part of a paragraph, although it doesn't start as that would)
        pos = await getPosition  #432 (line in Coconut source)
        return putState(lazily._replace(nodeStack=[  #433 (line in Coconut source)
            _with_data(node, blockStartPos=[pos, *node.rootLabel.blockStartPos])  #434 (line in Coconut source)
            for node in lazily.nodeStack]))  #435 (line in Coconut source)
    return optional(try_(paraSpec.blockStart))  #437 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start_or_go_on)  #420 (line in Coconut source)


@_coconut_tco  #440 (line in Coconut source)
def _block_starts(specs: _coconut.typing.Sequence[BlockSpec]) -> BlockParser[Unit]:  #440 (line in Coconut source)
    """The start of any one block."""  #441 (line in Coconut source)

    @do  #443 (line in Coconut source)
    async def attempt(spec: BlockSpec) -> BlockParser[bool]:  #444 (line in Coconut source)
        """Whether this kind of block starts here."""  #445 (line in Coconut source)
        before = await getParserState  #446 (line in Coconut source)
        result = await spec.blockStart  #447 (line in Coconut source)
        _coconut_case_match_to_0 = result  #448 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #449 (line in Coconut source)
        if TYPE_CHECKING:  #449 (line in Coconut source)
            _coconut_match_set_name_pos = _coconut_sentinel  #449 (line in Coconut source)
            pos = _coconut_sentinel  #449 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, BlockStartNoMatchBefore):  #449 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is BlockStartNoMatchBefore and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, BlockStartNoMatchBefore, 'BlockStartNoMatchBefore', 1)  #449 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #449 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_match_temp_0[0]  #449 (line in Coconut source)
                _coconut_case_match_check_0 = True  #449 (line in Coconut source)
        if _coconut_case_match_check_0:  #449 (line in Coconut source)
            pos = _coconut_match_set_name_pos  #449 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #449 (line in Coconut source)
            await setParserState(before)  #450 (line in Coconut source)
            if not posEq(pos, before.statePos):  #451 (line in Coconut source)
                await updateState(  #452 (line in Coconut source)
                    lambda st: st._replace(  #453 (line in Coconut source)
                        failurePositions=st.failurePositions | {spec.blockType: pos}))  #454 (line in Coconut source)
            return pure(False)  #457 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #458 (line in Coconut source)
            return pure(True)  #459 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(attempt, None, lambda: {"BlockSpec": lambda: BlockSpec, "BlockParser": lambda: BlockParser, "bool": lambda: bool})  #443 (line in Coconut source)


    @_coconut_tco  #461 (line in Coconut source)
    def go(  #461 (line in Coconut source)
        start: SourcePos,  #462 (line in Coconut source)
        indent: int,  #463 (line in Coconut source)
        kind: TokType,  #464 (line in Coconut source)
        st: BPState,  #465 (line in Coconut source)
        i: int  #466 (line in Coconut source)
        ) -> BlockParser[Unit]:  #467 (line in Coconut source)
        spec = next((  #468 (line in Coconut source)
            (n, spec) for n, spec in enumerate(specs[i:], i)  #469 (line in Coconut source)
            if spec.blockCanStart(indent, kind) and _can_be_here(spec, st, start))  #470 (line in Coconut source)
            , None)  #471 (line in Coconut source)
        if spec is None:  #472 (line in Coconut source)
            return parserZero  #473 (line in Coconut source)
        n, found = spec  #474 (line in Coconut source)
        return _coconut_tail_call_of(option(False, try_(attempt(found))).__bind__)(  #475 (line in Coconut source)
            lambda started: pure(()) if started else go(start, indent, kind, st, n + 1))  #476 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None,  #461 (line in Coconut source)
        lambda: {"SourcePos": lambda: SourcePos,  #462 (line in Coconut source)
        "int": lambda: int,  #463 (line in Coconut source)
        "TokType": lambda: TokType,  #464 (line in Coconut source)
        "BPState": lambda: BPState,  #465 (line in Coconut source)
        "BlockParser": lambda: BlockParser, "Unit": lambda: Unit})  #467 (line in Coconut source)


    @do  #479 (line in Coconut source)
    async def start() -> BlockParser[Unit]:  #480 (line in Coconut source)
        pos = await getPosition  #481 (line in Coconut source)
        first = await _after_spaces  #482 (line in Coconut source)
        st = await getState  #483 (line in Coconut source)
        return go(  #484 (line in Coconut source)
            pos, first.tokPos.sourceColumn - pos.sourceColumn, first.tokType, st, 0)  #485 (line in Coconut source)

    # (a kind that's given up on after it went on is still nothing to go on from)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(start, None, lambda: {"BlockParser": lambda: BlockParser, "Unit": lambda: Unit})  #479 (line in Coconut source)


    return _coconut_tail_call_of(try_)(start())  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_starts)  #440 (line in Coconut source)


def _can_be_here(spec: BlockSpec, st: BPState, pos: SourcePos) -> bool:  #492 (line in Coconut source)
    _coconut_where_known_0 = st.failurePositions.get(spec.blockType)  #494 (line in Coconut source)


    #: _after_spaces: the first token that isn't one
    return _coconut_where_known_0 is None or not posLT(pos, _coconut_where_known_0)  #493 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_can_be_here)  #492 (line in Coconut source)


_after_spaces: BlockParser[Tok] = lookAhead(skipSpaces.__bind__(lambda _: anyTok))  #498 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #498 (line in Coconut source)


@do  #501 (line in Coconut source)
async def _check_continue(  #502 (line in Coconut source)
    nodes: T.List[BlockNode],  #503 (line in Coconut source)
    matched: T.List[BlockNode]  #504 (line in Coconut source)
    ) -> BlockParser[(_coconut.typing.Tuple[T.List[BlockNode], T.List[BlockNode]])]:  #505 (line in Coconut source)
    """
    Which of the open blocks a line goes on with, and which it doesn't. (nodes
    has the outermost block first, and both of the results the innermost.)
    """  #509 (line in Coconut source)
    if not nodes:  #510 (line in Coconut source)
        return pure((matched, []))  #511 (line in Coconut source)
    node = nodes[0]  #512 (line in Coconut source)
    found = await option(None, bspec(node).blockContinue(node))  #513 (line in Coconut source)
    if found is None:  #514 (line in Coconut source)
        await _modify(blockMatched=False)  #515 (line in Coconut source)
        return pure((matched, nodes[::-1]))  #516 (line in Coconut source)
    pos, new = found  #517 (line in Coconut source)
    added = _with_data(new, blockStartPos=[pos, *new.rootLabel.blockStartPos])  #518 (line in Coconut source)
    st = await getState  #519 (line in Coconut source)
    if st.blockMatched:  #520 (line in Coconut source)
        return _check_continue(nodes[1:], [added, *matched])  #521 (line in Coconut source)
    # (the line ends this block)
    await _modify(maybeBlank=False, maybeLazy=False)  #523 (line in Coconut source)
    return pure((matched, [*nodes[:0:-1], added]))  #524 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_continue)  #501 (line in Coconut source)


@do  #527 (line in Coconut source)
async def collapseNodeStack(stack: T.List[BlockNode]) -> BlockParser[BlockNode]:  #528 (line in Coconut source)
    """
    collapseNodeStack :: [BlockNode m il bl] -> BlockParser m il bl (BlockNode m il bl)
    -- ends all of these blocks but the last, each of which goes in the next
    """  #532 (line in Coconut source)
    if len(stack) == 1:  #533 (line in Coconut source)
        return pure(stack[0])  #534 (line in Coconut source)
    child, parent, *rest = stack  #535 (line in Coconut source)
    if not bspec(parent).blockCanContain(bspec(child)):  #536 (line in Coconut source)
        raise ValueError(  #537 (line in Coconut source)
            f"collapseNodeStack: {bspec(parent).blockType} cannot contain {bspec(child).blockType}")  #538 (line in Coconut source)
    joined = await bspec(child).blockFinalize(child, parent)  #540 (line in Coconut source)
    return collapseNodeStack([joined, *rest])  #541 (line in Coconut source)


#: endOfBlock :: Monad m => BlockParser m il bl ()
#: -- for a blockContinue: that the block ends with this line

if not TYPE_CHECKING: _coconut_lazy_annotate_def(collapseNodeStack)  #527 (line in Coconut source)


endOfBlock: BlockParser[Unit] = _modify(blockMatched=False)  #546 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #546 (line in Coconut source)


@do  #549 (line in Coconut source)
async def addNodeToStack(node: BlockNode) -> BlockParser[Unit]:  #550 (line in Coconut source)
    """
    addNodeToStack :: Monad m => BlockNode m bl il -> BlockParser m bl il ()
    -- opens a block in the innermost one that can have it, and ends the ones inside of that
    """  #554 (line in Coconut source)
    st = await getState  #555 (line in Coconut source)
    tip, *rest = st.nodeStack  #556 (line in Coconut source)
    await guard_(bspec(tip).blockParagraph or not bspec(tip).blockContainsLines)  #557 (line in Coconut source)
    if bspec(tip).blockCanContain(bspec(node)):  #558 (line in Coconut source)
        added = (  #559 (line in Coconut source)
            _with_data(node, blockAttributes=st.nextAttributes)  #560 (line in Coconut source)
            if st.nextAttributes  #561 (line in Coconut source)
            else node)  #562 (line in Coconut source)
        return _modify(nextAttributes=(), nodeStack=[added, tip, *rest], maybeLazy=False)  #564 (line in Coconut source)
    await guard_(rest)  #565 (line in Coconut source)
    joined = await collapseNodeStack([tip, rest[0]])  #566 (line in Coconut source)
    await _modify(nodeStack=[joined, *rest[1:]])  #567 (line in Coconut source)
    return addNodeToStack(node)  #568 (line in Coconut source)


#: interruptsParagraph :: Monad m => BlockParser m bl il Bool
#: -- whether a block that starts here does

if not TYPE_CHECKING: _coconut_lazy_annotate_def(addNodeToStack)  #549 (line in Coconut source)


interruptsParagraph: BlockParser[bool] = _tip.__fmap__(  #573 (line in Coconut source)
    lambda node: bspec(node).blockParagraph)  #574 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #573 (line in Coconut source)

_not_in_paragraph: BlockParser[Unit] = interruptsParagraph.__bind__(  #577 (line in Coconut source)
    lambda inside: guard_(not inside))  #578 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #577 (line in Coconut source)


# What blocks turn into:


def getBlockText(node: BlockNode) -> T.List[Tok]:  #585 (line in Coconut source)
    """
    getBlockText :: BlockNode m il bl -> [Tok]
    """  #588 (line in Coconut source)
    return list(flatten(reversed(node.rootLabel.blockLines)))  #589 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getBlockText)  #585 (line in Coconut source)


def removeIndent(toks: T.List[Tok]) -> T.List[Tok]:  #592 (line in Coconut source)
    """
    removeIndent :: [Tok] -> [Tok]
    """  #595 (line in Coconut source)
    return list(dropwhile(lambda tok: (isinstance)(tok.tokType, Spaces), toks))  #596 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeIndent)  #592 (line in Coconut source)


@do  #599 (line in Coconut source)
async def runInlineParser(toks: T.List[Tok]) -> BlockParser[T.Any]:  #600 (line in Coconut source)
    """
    runInlineParser :: Monad m => [Tok] -> BlockParser m il bl il
    """  #603 (line in Coconut source)
    st = await getState  #604 (line in Coconut source)
    found: Either[ParseError, T.Any] = st.inlineParser(st.referenceMap, toks)  #605 (line in Coconut source)
    _coconut_case_match_to_1 = found  #606 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #607 (line in Coconut source)
    if TYPE_CHECKING:  #607 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #607 (line in Coconut source)
        _coconut_match_set_name_inlines = _coconut_sentinel  #607 (line in Coconut source)
        inlines = _coconut_sentinel  #607 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right):  #607 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #607 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #607 (line in Coconut source)
            _coconut_match_set_name_inlines = _coconut_match_temp_1[0]  #607 (line in Coconut source)
            _coconut_case_match_check_1 = True  #607 (line in Coconut source)
    if _coconut_case_match_check_1:  #607 (line in Coconut source)
        inlines = _coconut_match_set_name_inlines  #607 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #607 (line in Coconut source)
        return pure(inlines)  #608 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #609 (line in Coconut source)
        if TYPE_CHECKING:  #609 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #609 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #609 (line in Coconut source)
            err = _coconut_sentinel  #609 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left):  #609 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #609 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #609 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_2[0]  #609 (line in Coconut source)
                _coconut_case_match_check_1 = True  #609 (line in Coconut source)
        if _coconut_case_match_check_1:  #609 (line in Coconut source)
            err = _coconut_match_set_name_err  #609 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #609 (line in Coconut source)
            return parserFail(str(err))  #610 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #606 (line in Coconut source)
        if TYPE_CHECKING:  #606 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #606 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #606 (line in Coconut source)
                _coconut.match_already_handled()  #606 (line in Coconut source)
            else:  #606 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #606 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #606 (line in Coconut source)
            assert not _coconut.isinstance(found, (_coconut.unhandled_data_type(Right, 1)[0] or Right, _coconut.unhandled_data_type(Left, 1)[0] or Left))  #606 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runInlineParser)  #599 (line in Coconut source)


@_coconut_tco  #613 (line in Coconut source)
def _add_range(output: T.Any, node: BlockNode, x: T.Any) -> T.Any:  #613 (line in Coconut source)
    return _coconut_tail_call_of(ranged)(  #614 (line in Coconut source)
        output,  #615 (line in Coconut source)
        SourceRange(tuple(_block_ranges(list(reversed(node.rootLabel.blockStartPos))))),  #616 (line in Coconut source)
        x)  #617 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_range)  #613 (line in Coconut source)


def _block_ranges(starts: T.List[SourcePos]) -> T.List[(_coconut.typing.Tuple[SourcePos, SourcePos])]:  #621 (line in Coconut source)
    """The lines of a block, from where it starts on each, with those that go on from each other joined."""  #622 (line in Coconut source)

    def add(done: T.List[T.Any], pos: SourcePos) -> T.List[T.Any]:  #624 (line in Coconut source)
        end = SourcePos(pos.sourceName, pos.sourceLine + 1, 1)  #625 (line in Coconut source)
        return (  #626 (line in Coconut source)
            [*done[:-1], (done[-1][0], end)]  #627 (line in Coconut source)
            if done and (pos == done[-1][1] or (pos, end) == done[-1])  #628 (line in Coconut source)
            else [*done, (pos, end)])  #629 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(add, None, lambda: {"T": lambda: T, "SourcePos": lambda: SourcePos})  #624 (line in Coconut source)


    return reduce(add, starts, [])  #632 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_ranges)  #621 (line in Coconut source)


@do  #635 (line in Coconut source)
async def renderChildren(node: BlockNode) -> BlockParser[T.List[T.Any]]:  #636 (line in Coconut source)
    """
    renderChildren :: (Monad m, IsBlock il bl) => BlockNode m il bl -> BlockParser m il bl [bl]
    """  #639 (line in Coconut source)
    output = await getBlockOutput  #640 (line in Coconut source)
    made = [  #641 (line in Coconut source)
        (child, await bspec(child).blockConstructor(child)) for child in node.subForest]  #642 (line in Coconut source)
    return pure([  #644 (line in Coconut source)
            addAttributes(child.rootLabel.blockAttributes, _add_range(output, child, x))  #646 (line in Coconut source)
            for child, x in made])  #647 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderChildren)  #635 (line in Coconut source)


@do  #652 (line in Coconut source)
async def _render_all(node: BlockNode) -> BlockParser[T.Any]:  #653 (line in Coconut source)
    """Its children, together."""  #654 (line in Coconut source)
    output = await getBlockOutput  #655 (line in Coconut source)
    children = await renderChildren(node)  #656 (line in Coconut source)
    return pure(reduce(mappend, children, noContent(output)))  #657 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_all)  #652 (line in Coconut source)


@do  #660 (line in Coconut source)
async def _render_text(  #661 (line in Coconut source)
    make: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #662 (line in Coconut source)
    node: BlockNode  #663 (line in Coconut source)
    ) -> BlockParser[T.Any]:  #664 (line in Coconut source)
    """What make does with the type to parse to, and the inlines in node."""  #665 (line in Coconut source)
    output = await getBlockOutput  #666 (line in Coconut source)
    inlines = await runInlineParser(getBlockText(node))  #667 (line in Coconut source)
    return pure(make(output, inlines))  #668 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_text)  #660 (line in Coconut source)


@_coconut_tco  #671 (line in Coconut source)
def _made(make: _coconut.typing.Callable[[T.Any], T.Any]) -> BlockParser[T.Any]:  #671 (line in Coconut source)
    return _coconut_tail_call_of(getBlockOutput.__fmap__)(make)  #671 (line in Coconut source)


#: docSpec :: (Monad m, IsBlock il bl, Monoid bl) => BlockSpec m il bl
#: -- the whole document
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_made)  #671 (line in Coconut source)


docSpec = BlockSpec(  #676 (line in Coconut source)
    "Doc",  #677 (line in Coconut source)
    parserZero,  #678 (line in Coconut source)
    _render_all,  #679 (line in Coconut source)
    blockCanContain=const(True),  #680 (line in Coconut source)
    blockContinue=_always_continue)  #681 (line in Coconut source)


# Definitions of what links refer to, which are at the start of paragraphs:


@_coconut_tco  #688 (line in Coconut source)
def _render_definitions(node: BlockNode) -> BlockParser[T.Any]:  #688 (line in Coconut source)
    return _coconut_tail_call_of(_made)(lambda output: reduce(mappend, (  #689 (line in Coconut source)
        ranged(output, place, addAttributes(info.linkAttributes, referenceLinkDefinition(  #690 (line in Coconut source)
            output, name, (info.linkDestination, info.linkTitle))))  #691 (line in Coconut source)
        for (place, name), info in node.rootLabel.blockData)  #693 (line in Coconut source)
        , noContent(output)))  #694 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_definitions)  #688 (line in Coconut source)


refLinkDefSpec = BlockSpec("ReferenceLinkDefinition", parserZero, _render_definitions)  #697 (line in Coconut source)


@do  #700 (line in Coconut source)
async def linkReferenceDef(  #701 (line in Coconut source)
    attributes: Parsec[Attributes]  #702 (line in Coconut source)
    ) -> Parsec[(_coconut.typing.Tuple[(_coconut.typing.Tuple[SourceRange, str]), LinkInfo])]:  #703 (line in Coconut source)
    """
    linkReferenceDef :: Monad m => ParsecT [Tok] s m Attributes -> ParsecT [Tok] s m ((SourceRange, Text), LinkInfo)
    -- where a definition such as `[label]: /url "title"` is, its label, and what that refers to
    """  #707 (line in Coconut source)
    start = await getPosition  #708 (line in Coconut source)
    name = await pLinkLabel  #709 (line in Coconut source)
    await guard_(name.strip())  #710 (line in Coconut source)
    await symbol(":")  #711 (line in Coconut source)
    await optional(whitespace)  #712 (line in Coconut source)
    pos = await getPosition  #713 (line in Coconut source)
    target = await pLinkDestination  #714 (line in Coconut source)
    title, added = await option(([], ()), try_(_title_and_attributes(attributes)))  #715 (line in Coconut source)
    end = await getPosition  #716 (line in Coconut source)
    await lineEnd.__fmap__(const(())).__alt__(eof)  #717 (line in Coconut source)
    return pure((  #718 (line in Coconut source)
            (SourceRange(((start, end),)), name),  #720 (line in Coconut source)
            LinkInfo(unEntity(target), unEntity(title), added, Just(pos))))  #721 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(linkReferenceDef)  #700 (line in Coconut source)


@do  #726 (line in Coconut source)
async def _title_and_attributes(  #727 (line in Coconut source)
    attributes: Parsec[Attributes]  #728 (line in Coconut source)
    ) -> Parsec[(_coconut.typing.Tuple[T.List[Tok], Attributes])]:  #729 (line in Coconut source)
    title = await option([], try_(whitespace.__bind__(lambda _: pLinkTitle)))  #730 (line in Coconut source)
    await skipSpaces  #731 (line in Coconut source)
    added = await option((), attributes)  #732 (line in Coconut source)
    await skipSpaces  #733 (line in Coconut source)
    await atLineEnd  #734 (line in Coconut source)
    return pure((title, added))  #735 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_title_and_attributes)  #726 (line in Coconut source)


@do  #738 (line in Coconut source)
async def _definitions(  #739 (line in Coconut source)
    attributes: Parsec[Attributes]  #740 (line in Coconut source)
    ) -> Parsec[(_coconut.typing.Tuple[T.List[T.Any], T.List[Tok]])]:  #741 (line in Coconut source)
    first = await lookAhead(anyTok)  #742 (line in Coconut source)
    await setPosition(first.tokPos)  #743 (line in Coconut source)
    found = await many1(try_(linkReferenceDef(attributes)))  #744 (line in Coconut source)
    rest = T.cast(T.List[Tok], await getInput)  #745 (line in Coconut source)
    return pure((found, rest))  #746 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_definitions)  #738 (line in Coconut source)


@do  #749 (line in Coconut source)
async def extractReferenceLinks(  #750 (line in Coconut source)
    node: BlockNode  #751 (line in Coconut source)
    ) -> BlockParser[(_coconut.typing.Tuple[_coconut.typing.Optional[BlockNode], _coconut.typing.Optional[BlockNode]])]:  #752 (line in Coconut source)
    """
    extractReferenceLinks :: (Monad m, IsBlock il bl) =>
      BlockNode m il bl -> BlockParser m il bl (Maybe (BlockNode m il bl), Maybe (BlockNode m il bl))
    -- a paragraph without the definitions at its start, and those, if there are any
    """  #757 (line in Coconut source)
    toks = getBlockText(node)  #758 (line in Coconut source)
    if not toks or toks[0].tokContents != "[":  #759 (line in Coconut source)
        return pure((node, None))  #760 (line in Coconut source)
    st = await getState  #761 (line in Coconut source)
    _coconut_case_match_to_2 = runParser(_definitions(choice(st.attributeParsers)), st, "", toks)  #762 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #763 (line in Coconut source)
    if TYPE_CHECKING:  #763 (line in Coconut source)
        _coconut_match_set_name_found = _coconut_sentinel  #763 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #763 (line in Coconut source)
        found = _coconut_sentinel  #763 (line in Coconut source)
        rest = _coconut_sentinel  #763 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Right):  #763 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #763 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #763 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_temp_3[0]  #763 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #763 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_4[0]  #763 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_4[1]  #763 (line in Coconut source)
                _coconut_case_match_check_2 = True  #763 (line in Coconut source)
    if _coconut_case_match_check_2:  #763 (line in Coconut source)
        found = _coconut_match_set_name_found  #763 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #763 (line in Coconut source)
    if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #763 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((found, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #763 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #763 (line in Coconut source)
        await updateState(lambda st: st._replace(referenceMap=reduce(  #764 (line in Coconut source)
            lambda refs, item: insertReference(item[0][1], item[1], refs),  #765 (line in Coconut source)
            found,  #766 (line in Coconut source)
            st.referenceMap)))  #767 (line in Coconut source)
        starts = node.rootLabel.blockStartPos  #769 (line in Coconut source)
        defined = [pos for pos in starts if not rest or posLT(pos, rest[0].tokPos)]  #770 (line in Coconut source)
        return pure((  #771 (line in Coconut source)
            _with_data(  #772 (line in Coconut source)
                node,  #773 (line in Coconut source)
                blockLines=[rest,],  #774 (line in Coconut source)
                blockStartPos=starts[:len(starts) - len(defined)]  #775 (line in Coconut source)
            ) if rest else None,  #776 (line in Coconut source)
            Node(node.rootLabel._replace(  #777 (line in Coconut source)
                blockLines=[],  #778 (line in Coconut source)
                blockStartPos=defined,  #779 (line in Coconut source)
                blockData=found,  #780 (line in Coconut source)
                blockSpec=refLinkDefSpec), [])))  #781 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #784 (line in Coconut source)
        return pure((node, None))  #785 (line in Coconut source)


# Paragraphs:



if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractReferenceLinks)  #749 (line in Coconut source)


@lazy  #791 (line in Coconut source)
@do  #792 (line in Coconut source)
async def _paragraph_start() -> BlockParser[BlockStartResult]:  #793 (line in Coconut source)
    await _not_in_paragraph  #794 (line in Coconut source)
    await skipSpaces  #795 (line in Coconut source)
    pos = await getPosition  #796 (line in Coconut source)
    await notFollowedBy(lineEnd)  #797 (line in Coconut source)
    await addNodeToStack(_new_node(paraSpec, pos))  #798 (line in Coconut source)
    return pure(BlockStartMatch())  #799 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paragraph_start)  #791 (line in Coconut source)


@do  #802 (line in Coconut source)
async def _paragraph_continue(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #803 (line in Coconut source)
    await skipSpaces  #804 (line in Coconut source)
    pos = await getPosition  #805 (line in Coconut source)
    await notFollowedBy(lineEnd)  #806 (line in Coconut source)
    return pure((pos, node))  #807 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paragraph_continue)  #802 (line in Coconut source)


@do  #810 (line in Coconut source)
async def _paragraph_end(child: BlockNode, parent: BlockNode) -> BlockParser[BlockNode]:  #811 (line in Coconut source)
    text, definitions = await extractReferenceLinks(child)  #812 (line in Coconut source)
    if definitions is None:  #813 (line in Coconut source)
        return defaultFinalizer(child, parent)  #814 (line in Coconut source)
    return pure(  #815 (line in Coconut source)
        _with_children(  #816 (line in Coconut source)
            parent, [*([] if text is None else [text,]), definitions, *parent.subForest]))  #817 (line in Coconut source)


#: paraSpec :: (Monad m, IsBlock il bl) => BlockSpec m il bl

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paragraph_end)  #810 (line in Coconut source)


paraSpec = BlockSpec(  #823 (line in Coconut source)
    "Paragraph",  #824 (line in Coconut source)
    _paragraph_start,  #825 (line in Coconut source)
    _coconut_partial(_render_text, paragraph),  #826 (line in Coconut source)
    anyBlockStart,  #827 (line in Coconut source)
    blockContainsLines=True,  #828 (line in Coconut source)
    blockParagraph=True,  #829 (line in Coconut source)
    blockContinue=lambda node: lookAhead(try_(_paragraph_continue(node))),  #830 (line in Coconut source)
    blockFinalize=_paragraph_end)  #831 (line in Coconut source)

#: plainSpec :: (Monad m, IsBlock il bl) => BlockSpec m il bl
#: -- a paragraph in a tight list
plainSpec = paraSpec._replace(blockConstructor=_coconut_partial(_render_text, plain))  #836 (line in Coconut source)


# Attributes, for the next block:


@lazy  #842 (line in Coconut source)
@do  #843 (line in Coconut source)
async def _some_attributes() -> BlockParser[(_coconut.typing.Tuple[SourcePos, Attributes])]:  #844 (line in Coconut source)
    st = await getState  #845 (line in Coconut source)
    await guard_(st.attributeParsers)  #846 (line in Coconut source)
    await nonindentSpaces  #847 (line in Coconut source)
    pos = await getPosition  #848 (line in Coconut source)
    attributes = await choice(st.attributeParsers)  #849 (line in Coconut source)
    await skipSpaces  #850 (line in Coconut source)
    await atLineEnd  #851 (line in Coconut source)
    return pure((pos, attributes))  #852 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_some_attributes)  #842 (line in Coconut source)


@lazy  #855 (line in Coconut source)
@do  #856 (line in Coconut source)
async def _attributes_start() -> BlockParser[BlockStartResult]:  #857 (line in Coconut source)
    await _not_in_paragraph  #858 (line in Coconut source)
    pos, attributes = await _some_attributes  #859 (line in Coconut source)
    await addNodeToStack(_new_node(attributeSpec, pos, blockData=attributes))  #860 (line in Coconut source)
    return pure(BlockStartMatch())  #861 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attributes_start)  #855 (line in Coconut source)


@_coconut_tco  #864 (line in Coconut source)
def _attributes_continue(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #864 (line in Coconut source)
    if TYPE_CHECKING:  #865 (line in Coconut source)
        _coconut_lambda_0 = (  #866 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #865 (line in Coconut source)
            (pos, _with_data(node, blockData=node.rootLabel.blockData + more)))) for  #866 (line in Coconut source)
            [pos, more] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #865 (line in Coconut source)
    else:  #865 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #865 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #865 (line in Coconut source)
            if TYPE_CHECKING:  #865 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_sentinel  #865 (line in Coconut source)
                _coconut_match_set_name_more = _coconut_sentinel  #865 (line in Coconut source)
                pos = _coconut_sentinel  #865 (line in Coconut source)
                more = _coconut_sentinel  #865 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #866 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #865 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #865 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((pos, more))', _coconut_match_args, _coconut_match_kwargs)  #865 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_args[0]  #865 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #865 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((pos, more))', _coconut_match_args, _coconut_match_kwargs)  #865 (line in Coconut source)
            _coconut_match_set_name_pos = _coconut_match_temp_5[0]  #865 (line in Coconut source)
            _coconut_match_set_name_more = _coconut_match_temp_5[1]  #865 (line in Coconut source)
            if _coconut_match_kwargs:  #865 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((pos, more))', _coconut_match_args, _coconut_match_kwargs)  #865 (line in Coconut source)
            pos = _coconut_match_set_name_pos  #865 (line in Coconut source)
            more = _coconut_match_set_name_more  #865 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #865 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((pos, more))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #865 (line in Coconut source)
            return ((pos, _with_data(node, blockData=node.rootLabel.blockData + more)))  #866 (line in Coconut source)

    return _coconut_tail_call_of(try_(_some_attributes).__fmap__)(((lambda _coconut_lambda_arg_0: ([((  #865 (line in Coconut source)
        (pos, _with_data(node, blockData=node.rootLabel.blockData + more)))) for  #866 (line in Coconut source)
        [pos, more] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #865 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attributes_continue)  #864 (line in Coconut source)


@_coconut_tco  #870 (line in Coconut source)
def _attributes_end(node: BlockNode, parent: BlockNode) -> BlockParser[BlockNode]:  #870 (line in Coconut source)
    return _coconut_tail_call_of(_modify(nextAttributes=node.rootLabel.blockData).__bind__)(  #871 (line in Coconut source)
        lambda _: defaultFinalizer(node, parent))  #872 (line in Coconut source)


#: attributeSpec :: (Monad m, IsBlock il bl) => BlockSpec m il bl
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attributes_end)  #870 (line in Coconut source)


attributeSpec = BlockSpec(  #877 (line in Coconut source)
    "Attribute",  #878 (line in Coconut source)
    _attributes_start,  #879 (line in Coconut source)
    lambda _: _made(noContent),  #880 (line in Coconut source)
    lambda indent, _: indent <= 3,  #881 (line in Coconut source)
    blockContinue=_attributes_continue,  #882 (line in Coconut source)
    blockFinalize=_attributes_end)  #883 (line in Coconut source)


@do  #887 (line in Coconut source)
async def parseFinalAttributes(  #888 (line in Coconut source)
    needs_space: bool,  #889 (line in Coconut source)
    toks: T.List[Tok]  #890 (line in Coconut source)
    ) -> BlockParser[(_coconut.typing.Tuple[T.List[Tok], Attributes])]:  #891 (line in Coconut source)
    """
    parseFinalAttributes :: Monad m => Bool -> [Tok] -> BlockParser m il bl ([Tok], Attributes)
    -- toks without the attributes at its end, and those
    """  #895 (line in Coconut source)
    st = await getState  #896 (line in Coconut source)
    if not st.attributeParsers:  #897 (line in Coconut source)
        return pure((toks, ()))  #898 (line in Coconut source)

    @do  #900 (line in Coconut source)
    async def attributes() -> Parsec[Attributes]:  #901 (line in Coconut source)
        await (whitespace if needs_space else optional(whitespace))  #902 (line in Coconut source)
        found = await choice(st.attributeParsers)  #903 (line in Coconut source)
        await optional(whitespace)  #904 (line in Coconut source)
        await eof  #905 (line in Coconut source)
        return pure(found)  #906 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(attributes, None, lambda: {"Parsec": lambda: Parsec, "Attributes": lambda: Attributes})  #900 (line in Coconut source)


    ending = try_(attributes())  #908 (line in Coconut source)
    parser = many(notFollowedBy(ending).__bind__(lambda _: anyTok)).__bind__(  #909 (line in Coconut source)
        lambda rest: option((), ending).__fmap__(lambda found: (rest, found)))  #910 (line in Coconut source)
    return pure(  #912 (line in Coconut source)
        (either)(const((toks, ())), ident,  #914 (line in Coconut source)
        runParser(parser, st, "heading contents", toks)))  #913 (line in Coconut source)


# Headings:



if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFinalAttributes)  #887 (line in Coconut source)


@_coconut_tco  #921 (line in Coconut source)
def _heading_end(node: BlockNode, parent: BlockNode) -> BlockParser[BlockNode]:  #921 (line in Coconut source)
    if TYPE_CHECKING:  #922 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(defaultFinalizer(_with_data(  #922 (line in Coconut source)
            node,  #923 (line in Coconut source)
            blockAttributes=node.rootLabel.blockAttributes + attributes,  #924 (line in Coconut source)
            blockLines=[toks,])  #925 (line in Coconut source)
            , parent)) for  #926 (line in Coconut source)
            [toks, attributes] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #922 (line in Coconut source)
    else:  #922 (line in Coconut source)
        @_coconut_tco  #922 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #922 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #922 (line in Coconut source)
            if TYPE_CHECKING:  #922 (line in Coconut source)
                _coconut_match_set_name_toks = _coconut_sentinel  #922 (line in Coconut source)
                _coconut_match_set_name_attributes = _coconut_sentinel  #922 (line in Coconut source)
                toks = _coconut_sentinel  #922 (line in Coconut source)
                attributes = _coconut_sentinel  #922 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #922 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #922 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #922 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((toks, attributes))', _coconut_match_args, _coconut_match_kwargs)  #922 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_args[0]  #922 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2)):  #922 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((toks, attributes))', _coconut_match_args, _coconut_match_kwargs)  #922 (line in Coconut source)
            _coconut_match_set_name_toks = _coconut_match_temp_6[0]  #922 (line in Coconut source)
            _coconut_match_set_name_attributes = _coconut_match_temp_6[1]  #922 (line in Coconut source)
            if _coconut_match_kwargs:  #922 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((toks, attributes))', _coconut_match_args, _coconut_match_kwargs)  #922 (line in Coconut source)
            toks = _coconut_match_set_name_toks  #922 (line in Coconut source)
            attributes = _coconut_match_set_name_attributes  #922 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #922 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((toks, attributes))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #922 (line in Coconut source)
            return _coconut_tail_call_of(defaultFinalizer)(_with_data(  #922 (line in Coconut source)
                node,  #923 (line in Coconut source)
                blockAttributes=node.rootLabel.blockAttributes + attributes,  #924 (line in Coconut source)
                blockLines=[toks,])  #925 (line in Coconut source)
                , parent)  #926 (line in Coconut source)

    return _coconut_tail_call_of(parseFinalAttributes(True, getBlockText(node)).__bind__)(((lambda _coconut_lambda_arg_0: ([(defaultFinalizer(_with_data(  #922 (line in Coconut source)
        node,  #923 (line in Coconut source)
        blockAttributes=node.rootLabel.blockAttributes + attributes,  #924 (line in Coconut source)
        blockLines=[toks,])  #925 (line in Coconut source)
        , parent)) for  #926 (line in Coconut source)
        [toks, attributes] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))  #922 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_heading_end)  #921 (line in Coconut source)


@_coconut_tco  #929 (line in Coconut source)
def _render_heading(node: BlockNode) -> BlockParser[T.Any]:  #929 (line in Coconut source)
    return _coconut_tail_call_of(_render_text)(  #930 (line in Coconut source)
        lambda output, inlines: heading(output, node.rootLabel.blockData, inlines), node)  #931 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_heading)  #929 (line in Coconut source)


def _without_closing_hashes(toks: T.List[Tok]) -> T.List[Tok]:  #935 (line in Coconut source)
    """What a heading says, without the "#"s that can be at its end."""  #936 (line in Coconut source)
    stripped = _strip_spaces(toks)  #937 (line in Coconut source)
    before = (  #938 (line in Coconut source)
        (list)(  #944 (line in Coconut source)
        (reversed)(  #943 (line in Coconut source)
        (list)(  #942 (line in Coconut source)
        (dropwhile)(_coconut_partial(isSymbol, "#"),  #941 (line in Coconut source)
        (reversed)(stripped))))))  #940 (line in Coconut source)
    return (  #946 (line in Coconut source)
        [] if not before  #947 (line in Coconut source)
        else before if len(before) == len(stripped)  #948 (line in Coconut source)
        else before[:-1] if (isinstance)(before[-1].tokType, Spaces)  #949 (line in Coconut source)
        # (a "#" that's right after something else is only text)
        else toks)  #951 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_closing_hashes)  #935 (line in Coconut source)


@_coconut_tco  #955 (line in Coconut source)
def _strip_spaces(toks: T.List[Tok]) -> T.List[Tok]:  #955 (line in Coconut source)
    while True:  #955 (line in Coconut source)
        if not (toks and (isinstance)(toks[-1].tokType, Spaces)):  #957 (line in Coconut source)
            return toks  #957 (line in Coconut source)
        try:  #958 (line in Coconut source)
            _coconut_tre_check_0 = _strip_spaces is _coconut_recursive_func_0  #958 (line in Coconut source)
        except _coconut.NameError:  #958 (line in Coconut source)
            _coconut_tre_check_0 = False  #958 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #958 (line in Coconut source)
            (toks,) = (toks[:-1],)  #958 (line in Coconut source)
            continue  #958 (line in Coconut source)
        else:  #958 (line in Coconut source)
            return _coconut_tail_call_of(_strip_spaces)(toks[:-1])  #958 (line in Coconut source)
        return None  #955 (line in Coconut source)


_coconut_recursive_func_0 = _strip_spaces  #955 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_strip_spaces)  #955 (line in Coconut source)


@lazy  #962 (line in Coconut source)
@do  #963 (line in Coconut source)
async def _atx_start() -> BlockParser[BlockStartResult]:  #964 (line in Coconut source)
    await nonindentSpaces  #965 (line in Coconut source)
    pos = await getPosition  #966 (line in Coconut source)
    level = len(await symbols("#"))  #967 (line in Coconut source)
    await guard_(1 <= level <= 6)  #968 (line in Coconut source)
    await spaceTok.__fmap__(const(())).__alt__(atLineEnd)  #969 (line in Coconut source)
    await skipSpaces  #970 (line in Coconut source)
    raw = await takeWhileTok(lambda tok: not (isinstance)(tok.tokType, LineEnd))  #971 (line in Coconut source)
    await addNodeToStack(  #972 (line in Coconut source)
        _new_node(  #973 (line in Coconut source)
            atxHeadingSpec,  #974 (line in Coconut source)
            pos,  #975 (line in Coconut source)
            blockData=level,  #976 (line in Coconut source)
            blockLines=[_without_closing_hashes(raw),]))  #977 (line in Coconut source)
    return pure(BlockStartMatch())  #980 (line in Coconut source)


#: atxHeadingSpec :: (Monad m, IsBlock il bl) => BlockSpec m il bl
#: -- a line that starts with "#"

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_atx_start)  #962 (line in Coconut source)


atxHeadingSpec = BlockSpec(  #985 (line in Coconut source)
    "ATXHeading",  #986 (line in Coconut source)
    _atx_start,  #987 (line in Coconut source)
    _render_heading,  #988 (line in Coconut source)
    _coconut_partial(nonindentedStart, [Symbol("#"),]),  #989 (line in Coconut source)
    blockFinalize=_heading_end)  #990 (line in Coconut source)


@lazy  #994 (line in Coconut source)
@do  #995 (line in Coconut source)
async def _setext_start() -> BlockParser[BlockStartResult]:  #996 (line in Coconut source)
    before = await _tip  #997 (line in Coconut source)
    await guard_(bspec(before).blockParagraph)  #998 (line in Coconut source)
    await nonindentSpaces  #999 (line in Coconut source)
    pos = await getPosition  #1000 (line in Coconut source)
    level = (  #1001 (line in Coconut source)
        await many1(symbol("-"))  #1002 (line in Coconut source)
        .__fmap__(const(2))  #1003 (line in Coconut source)
        .__alt__(many1(symbol("=")).__fmap__(const(1))))  #1004 (line in Coconut source)
    await skipSpaces  #1006 (line in Coconut source)
    await atLineEnd  #1007 (line in Coconut source)
    text, definitions = await extractReferenceLinks(before)  #1008 (line in Coconut source)
    st = await getState  #1009 (line in Coconut source)
    outer, *rest = st.nodeStack[1:]  #1010 (line in Coconut source)
    await _modify(nodeStack=[  #1011 (line in Coconut source)
        outer if definitions is None else _with_children(  #1012 (line in Coconut source)
            outer, [definitions, *outer.subForest]),  #1013 (line in Coconut source)
        *rest])  #1015 (line in Coconut source)
    await guard_(text is not None)  #1017 (line in Coconut source)
    node = T.cast(BlockNode, text)  #1018 (line in Coconut source)
    await addNodeToStack(Node(node.rootLabel._replace(  #1019 (line in Coconut source)
        blockSpec=setextHeadingSpec,  #1020 (line in Coconut source)
        blockData=level,  #1021 (line in Coconut source)
        blockStartPos=[*node.rootLabel.blockStartPos, pos]), []))  #1022 (line in Coconut source)
    return pure(BlockStartMatch())  #1024 (line in Coconut source)


#: setextHeadingSpec :: (Monad m, IsBlock il bl) => BlockSpec m il bl
#: -- a paragraph with a line of "=" or "-" below it

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_setext_start)  #994 (line in Coconut source)


setextHeadingSpec = BlockSpec(  #1029 (line in Coconut source)
    "SetextHeading",  #1030 (line in Coconut source)
    _setext_start,  #1031 (line in Coconut source)
    _render_heading,  #1032 (line in Coconut source)
    _coconut_partial(nonindentedStart, [Symbol("-"), Symbol("=")]),  #1033 (line in Coconut source)
    blockContainsLines=True,  #1034 (line in Coconut source)
    blockFinalize=_heading_end)  #1035 (line in Coconut source)


# Quotes:


@do  #1042 (line in Coconut source)
async def _quote_marker(space: BlockParser[T.Any]) -> BlockParser[SourcePos]:  #1043 (line in Coconut source)
    await nonindentSpaces  #1044 (line in Coconut source)
    pos = await getPosition  #1045 (line in Coconut source)
    await symbol(">")  #1046 (line in Coconut source)
    await space  #1047 (line in Coconut source)
    return pure(pos)  #1048 (line in Coconut source)


#: blockQuoteSpec :: (Monad m, IsBlock il bl) => BlockSpec m il bl

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quote_marker)  #1042 (line in Coconut source)


blockQuoteSpec = BlockSpec(  #1052 (line in Coconut source)
    "BlockQuote",  #1053 (line in Coconut source)
    _quote_marker(gobbleUpToSpaces(1)).__bind__(  #1054 (line in Coconut source)
        lambda pos: addNodeToStack(_new_node(blockQuoteSpec, pos)).__fmap__(  #1055 (line in Coconut source)
            const(BlockStartMatch()))),  #1056 (line in Coconut source)
    lambda node: _render_all(node).__fmap__(blockQuote),  #1059 (line in Coconut source)
    _coconut_partial(nonindentedStart, [Symbol(">"),]),  #1060 (line in Coconut source)
    const(True),  #1061 (line in Coconut source)
    blockContinue=lambda node: try_(_quote_marker(gobbleUpToSpaces(1))).__fmap__(  #1062 (line in Coconut source)
        lambda pos: (pos, node)))  #1063 (line in Coconut source)


# Lists:


class ListData(_coconut.NamedTuple("ListData", [("listType", 'ListType'), ("listSpacing", 'ListSpacing')])):  #1071 (line in Coconut source)
    __slots__ = ()  #1071 (line in Coconut source)
    _coconut_is_data = True  #1071 (line in Coconut source)
    __match_args__ = ('listType', 'listSpacing')  #1071 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1071 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1071 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1071 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1071 (line in Coconut source)
    def __eq__(self, other):  #1071 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1071 (line in Coconut source)
    def __hash__(self):  #1071 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1071 (line in Coconut source)
    if not TYPE_CHECKING:  #1071 (line in Coconut source)
        listType: ListType  #1071 (line in Coconut source)
        listSpacing: ListSpacing  #1071 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1071 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1071 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1071 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1071 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1071 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (listType, listSpacing,) = _coconut.data_field_getters(2)  #1071 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1071 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('listType', 'listSpacing'))  #1071 (line in Coconut source)


class ListItemData(_coconut.NamedTuple("ListItemData", [("listItemType", 'ListType'), ("listItemIndent", 'int'), ("listItemBlanksInside", 'bool'), ("listItemBlanksAtEnd", 'bool')])):  #1074 (line in Coconut source)
    __slots__ = ()  #1074 (line in Coconut source)
    _coconut_is_data = True  #1074 (line in Coconut source)
    __match_args__ = ('listItemType', 'listItemIndent', 'listItemBlanksInside', 'listItemBlanksAtEnd')  #1074 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1074 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1074 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1074 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1074 (line in Coconut source)
    def __eq__(self, other):  #1074 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1074 (line in Coconut source)
    def __hash__(self):  #1074 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1074 (line in Coconut source)
    if not TYPE_CHECKING:  #1074 (line in Coconut source)
        listItemType: ListType  #1074 (line in Coconut source)
        listItemIndent: int  #1074 (line in Coconut source)
        listItemBlanksInside: bool  #1074 (line in Coconut source)
        listItemBlanksAtEnd: bool  #1074 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1074 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1074 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1074 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1074 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1074 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (listItemType, listItemIndent, listItemBlanksInside, listItemBlanksAtEnd,) = _coconut.data_field_getters(4)  #1074 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1074 (line in Coconut source)
    def __new__(cls,  #1074 (line in Coconut source)
        listItemType: ListType,  #1075 (line in Coconut source)
        listItemIndent: int,  #1076 (line in Coconut source)
        listItemBlanksInside: bool=False,  #1077 (line in Coconut source)
        listItemBlanksAtEnd: bool=False):  #1078 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (listItemType, listItemIndent, listItemBlanksInside, listItemBlanksAtEnd))  #1074 (line in Coconut source)
    if not TYPE_CHECKING:  #1074 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1]}  #1074 (line in Coconut source)
        _field_defaults = {"listItemBlanksInside": __new__.__defaults__[0], "listItemBlanksAtEnd": __new__.__defaults__[1]}  #1074 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('listItemType', 'listItemIndent', 'listItemBlanksInside', 'listItemBlanksAtEnd'))  #1074 (line in Coconut source)


#: getParentListType :: Monad m => BlockParser m il bl (Maybe ListType)
#: -- the type of the list that an item would go in
getParentListType: BlockParser[Maybe[ListType]] = _tip.__fmap__(  #1084 (line in Coconut source)
    lambda node: Just(node.rootLabel.blockData.listType) if _is_type(  #1085 (line in Coconut source)
        "List", node  #1086 (line in Coconut source)
    ) else nothing)  #1087 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1084 (line in Coconut source)


#: bulletListMarker :: Monad m => BlockParser m il bl ListType
bulletListMarker: BlockParser[ListType] = satisfyTok(lambda tok: tok.tokContents in ("-", "*", "+")).__fmap__(  #1092 (line in Coconut source)
    lambda tok: BulletList(tok.tokContents))  #1093 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1092 (line in Coconut source)


#: orderedListMarker :: Monad m => BlockParser m il bl ListType
orderedListMarker: BlockParser[ListType] = satisfyWord(  #1098 (line in Coconut source)
    lambda word: word.isascii() and word.isdigit() and len(word) < 10  #1099 (line in Coconut source)
    ).__bind__(lambda tok: (  #1100 (line in Coconut source)
    symbol(".").__fmap__(const(Period())).__alt__(  #1101 (line in Coconut source)
        symbol(")").__fmap__(const(OneParen())))  #1102 (line in Coconut source)
    .__fmap__(lambda delimiter: OrderedList(int(tok.tokContents), Decimal(), delimiter))))  #1104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1098 (line in Coconut source)


if TYPE_CHECKING:  #1108 (line in Coconut source)
    def _same_list(ours: ListType, theirs: ListType) -> bool:  #1108 (line in Coconut source)
        """Whether an item of the second type can go in a list of the first."""  #1108 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, BulletList, 'BulletList', 1)  # type: _coconut_matched_fields  #1111 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, OrderedList, 'OrderedList', 3)  # type: _coconut_matched_fields  #1112 (line in Coconut source)
        if _coconut.isinstance(ours, BulletList) and _coconut.isinstance(theirs, BulletList):  #1111 (line in Coconut source)
            _coconut_case_a_0 = _coconut.data_fields_tuple(_coconut.fields_of(BulletList)(ours))[0]  #1111 (line in Coconut source)
            _coconut_case_b_0 = _coconut.data_fields_tuple(_coconut.fields_of(BulletList)(theirs))[0]  #1111 (line in Coconut source)
            return _coconut_case_a_0 == _coconut_case_b_0  #1111 (line in Coconut source)
        if _coconut.isinstance(ours, OrderedList) and _coconut.isinstance(theirs, OrderedList):  #1112 (line in Coconut source)
            _coconut_case_a_1 = _coconut.data_fields_tuple(_coconut.fields_of(OrderedList)(ours))[1]  #1112 (line in Coconut source)
            d1 = _coconut.data_fields_tuple(_coconut.fields_of(OrderedList)(ours))[2]  #1112 (line in Coconut source)
            start = _coconut.data_fields_tuple(_coconut.fields_of(OrderedList)(theirs))[0]  #1112 (line in Coconut source)
            _coconut_case_b_1 = _coconut.data_fields_tuple(_coconut.fields_of(OrderedList)(theirs))[1]  #1112 (line in Coconut source)
            d2 = _coconut.data_fields_tuple(_coconut.fields_of(OrderedList)(theirs))[2]  #1112 (line in Coconut source)
            return d1 == d2 and (_coconut_case_a_1 == _coconut_case_b_1 or start in (1, 5, 10, 50, 100, 500, 1000) and {_coconut_case_a_1, _coconut_case_b_1} in (  #1113 (line in Coconut source)
                # (a letter can also be a Roman numeral)
                {LowerAlpha(), LowerRoman()}, {UpperAlpha(), UpperRoman()}))  #1115 (line in Coconut source)
        return False  #1117 (line in Coconut source)


else:  #1108 (line in Coconut source)
    @_coconut_match_params('2 ours, theirs', {"ours": 'ListType', "theirs": 'ListType', "return": 'bool'})  #1108 (line in Coconut source)
    def _same_list(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1108 (line in Coconut source)
        """Whether an item of the second type can go in a list of the first."""  #1108 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #1108 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1108 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1108 (line in Coconut source)
        if not _coconut_match_check_0:  #1111 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1111 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #1111 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #1111 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_7, BulletList)) and (_coconut.isinstance(_coconut_match_temp_8, BulletList)):  #1111 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, BulletList, 'BulletList', 1)  # type: _coconut_matched_fields  #1111 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, BulletList, 'BulletList', 1)  # type: _coconut_matched_fields  #1111 (line in Coconut source)
                    if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_10 is not None):  #1111 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_9[0]  #1111 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_10[0]  #1111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1111 (line in Coconut source)
                            _coconut_match_check_0 = True  #1111 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #1111 (line in Coconut source)
                        _coconut_match_check_0 = None  #1111 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_7, BulletList, 'BulletList', 1, ())  #1111 (line in Coconut source)
            if _coconut_match_check_0:  #1111 (line in Coconut source)
                a = _coconut_match_set_name_a  #1111 (line in Coconut source)
                b = _coconut_match_set_name_b  #1111 (line in Coconut source)

                return a == b  #1111 (line in Coconut source)

        if not _coconut_match_check_0:  #1112 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1112 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #1112 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #1112 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_11, OrderedList)) and (_coconut.isinstance(_coconut_match_temp_12, OrderedList)):  #1112 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_11, OrderedList, 'OrderedList', 3)  # type: _coconut_matched_fields  #1112 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, OrderedList, 'OrderedList', 3)  # type: _coconut_matched_fields  #1112 (line in Coconut source)
                    if (_coconut_match_temp_13 is not None) and (_coconut_match_temp_14 is not None):  #1112 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_13[1]  #1112 (line in Coconut source)
                        _coconut_match_set_name_d1 = _coconut_match_temp_13[2]  #1112 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_14[0]  #1112 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_14[1]  #1112 (line in Coconut source)
                        _coconut_match_set_name_d2 = _coconut_match_temp_14[2]  #1112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1112 (line in Coconut source)
                            _coconut_match_check_0 = True  #1112 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #1112 (line in Coconut source)
                        _coconut_match_check_0 = None  #1112 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_11, OrderedList, 'OrderedList', 3, ())  #1112 (line in Coconut source)
            if _coconut_match_check_0:  #1112 (line in Coconut source)
                a = _coconut_match_set_name_a  #1112 (line in Coconut source)
                d1 = _coconut_match_set_name_d1  #1112 (line in Coconut source)
                start = _coconut_match_set_name_start  #1112 (line in Coconut source)
                b = _coconut_match_set_name_b  #1112 (line in Coconut source)
                d2 = _coconut_match_set_name_d2  #1112 (line in Coconut source)

                return d1 == d2 and (a == b or start in (1, 5, 10, 50, 100, 500, 1000) and {a, b} in (  #1113 (line in Coconut source)
                    {LowerAlpha(), LowerRoman()}, {UpperAlpha(), UpperRoman()}))  #1115 (line in Coconut source)

        if not _coconut_match_check_0:  #1117 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1117 (line in Coconut source)
                if not _coconut_match_kwargs:  #1117 (line in Coconut source)
                    _coconut_match_check_0 = True  #1117 (line in Coconut source)
            if _coconut_match_check_0:  #1117 (line in Coconut source)

                return False  #1117 (line in Coconut source)



        if not _coconut_match_check_0:  #1108 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _same_list', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #1108 (line in Coconut source)




if TYPE_CHECKING:  #1120 (line in Coconut source)
    def _can_interrupt(kind: ListType) -> bool:  #1120 (line in Coconut source)
        """Whether a list of this type can come right after a paragraph's line."""  #1120 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #1120 (line in Coconut source)
            if _coconut.isinstance(kind, _coconut.unhandled_data_type(BulletList, 1)[0] or BulletList) or _coconut.isinstance(kind, _coconut.unhandled_data_type(OrderedList, 3)[0] or OrderedList):  #1120 (line in Coconut source)
                pass  #1120 (line in Coconut source)
            else:  #1120 (line in Coconut source)
                _coconut.match_must_be_total(kind)  #1120 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, BulletList, 'BulletList', 1)  # type: _coconut_matched_fields  #1123 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, OrderedList, 'OrderedList', 3)  # type: _coconut_matched_fields  #1124 (line in Coconut source)
        if _coconut.isinstance(kind, BulletList):  #1123 (line in Coconut source)
            return True  #1123 (line in Coconut source)
        if _coconut.isinstance(kind, OrderedList):  #1124 (line in Coconut source)
            start = _coconut.data_fields_tuple(_coconut.fields_of(OrderedList)(kind))[0]  #1124 (line in Coconut source)
            _coconut_case_kind_0 = _coconut.data_fields_tuple(_coconut.fields_of(OrderedList)(kind))[1]  #1124 (line in Coconut source)
            return start == 1 and _coconut_case_kind_0 == Decimal()  #1124 (line in Coconut source)


        raise _coconut.NotImplementedError  #1120 (line in Coconut source)
else:  #1120 (line in Coconut source)
    @_coconut_match_params('1 kind', {"kind": 'ListType', "return": 'bool'})  #1120 (line in Coconut source)
    def _can_interrupt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1120 (line in Coconut source)
        """Whether a list of this type can come right after a paragraph's line."""  #1120 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #1120 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1120 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1120 (line in Coconut source)
        if not _coconut_match_check_1:  #1123 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1123 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #1123 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, BulletList):  #1123 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, BulletList, 'BulletList', 1)  # type: _coconut_matched_fields  #1123 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #1123 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1123 (line in Coconut source)
                            _coconut_match_check_1 = True  #1123 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #1123 (line in Coconut source)
                        _coconut_match_check_1 = None  #1123 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_15, BulletList, 'BulletList', 1, ())  #1123 (line in Coconut source)
            if _coconut_match_check_1:  #1123 (line in Coconut source)

                return True  #1123 (line in Coconut source)

        if not _coconut_match_check_1:  #1124 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1124 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #1124 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, OrderedList):  #1124 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, OrderedList, 'OrderedList', 3)  # type: _coconut_matched_fields  #1124 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #1124 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_18[0]  #1124 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_18[1]  #1124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1124 (line in Coconut source)
                            _coconut_match_check_1 = True  #1124 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #1124 (line in Coconut source)
                        _coconut_match_check_1 = None  #1124 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_17, OrderedList, 'OrderedList', 3, ())  #1124 (line in Coconut source)
            if _coconut_match_check_1:  #1124 (line in Coconut source)
                start = _coconut_match_set_name_start  #1124 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #1124 (line in Coconut source)

                return start == 1 and kind == Decimal()  #1124 (line in Coconut source)



        if not _coconut_match_check_1:  #1120 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _can_interrupt', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #1120 (line in Coconut source)




@do  #1127 (line in Coconut source)
async def _item_marker(  #1128 (line in Coconut source)
    marker: BlockParser[ListType]  #1129 (line in Coconut source)
    ) -> BlockParser[(_coconut.typing.Tuple[SourcePos, ListItemData])]:  #1130 (line in Coconut source)
    """Where a list's item starts, its type, and how far the rest of it is indented."""  #1131 (line in Coconut source)
    start = await getPosition  #1132 (line in Coconut source)
    await gobbleUpToSpaces(3)  #1133 (line in Coconut source)
    pos = await getPosition  #1134 (line in Coconut source)
    kind = await marker  #1135 (line in Coconut source)
    end = await getPosition  #1136 (line in Coconut source)
    await lookAhead(whitespace)  #1137 (line in Coconut source)
    spaces = await choice([  #1138 (line in Coconut source)
        try_(  #1139 (line in Coconut source)
            gobbleUpToSpaces(4).__bind__(  #1140 (line in Coconut source)
                lambda n: notFollowedBy(whitespace).__fmap__(const(n)))),  #1141 (line in Coconut source)
        gobbleSpaces(1),  #1144 (line in Coconut source)
        lookAhead(lineEnd).__fmap__(const(1))])  #1145 (line in Coconut source)
    return pure(  #1147 (line in Coconut source)
        (pos, ListItemData(kind, end.sourceColumn - start.sourceColumn + spaces)))  #1148 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_item_marker)  #1127 (line in Coconut source)


@do  #1152 (line in Coconut source)
async def _add_item(  #1153 (line in Coconut source)
    lists: BlockSpec,  #1154 (line in Coconut source)
    items: BlockSpec,  #1155 (line in Coconut source)
    pos: SourcePos,  #1156 (line in Coconut source)
    item: T.Any  #1157 (line in Coconut source)
    ) -> BlockParser[Unit]:  #1158 (line in Coconut source)
    """Opens an item, in a new list if this isn't one that it can go in."""  #1159 (line in Coconut source)
    tip = await _tip  #1160 (line in Coconut source)
    if bspec(tip).blockParagraph:  #1161 (line in Coconut source)
        await guard_(_can_interrupt(item.listItemType))  #1162 (line in Coconut source)
        await notFollowedBy(blankLine)  #1163 (line in Coconut source)
    if not (  #1164 (line in Coconut source)
        _is_type(lists.blockType, tip)  #1165 (line in Coconut source)
        and _same_list(tip.rootLabel.blockData.listType, item.listItemType)):  #1166 (line in Coconut source)
        await addNodeToStack(  #1168 (line in Coconut source)
            _new_node(lists, pos, blockData=ListData(item.listItemType, TightList())))  #1169 (line in Coconut source)
    return addNodeToStack(_new_node(items, pos, blockData=item))  #1171 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_item)  #1152 (line in Coconut source)


def listItemSpec(marker: BlockParser[ListType]) -> BlockSpec:  #1174 (line in Coconut source)
    """
    listItemSpec :: (Monad m, IsBlock il bl) => BlockParser m il bl ListType -> BlockSpec m il bl
    -- the items of lists, given a parser of what they start with
    """  #1178 (line in Coconut source)

    @do  #1180 (line in Coconut source)
    async def start() -> BlockParser[BlockStartResult]:  #1181 (line in Coconut source)
        pos, item = await _item_marker(marker)  #1182 (line in Coconut source)
        await _add_item(listSpec, spec, pos, item)  #1183 (line in Coconut source)
        return pure(BlockStartMatch())  #1184 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(start, None, lambda: {"BlockParser": lambda: BlockParser, "BlockStartResult": lambda: BlockStartResult})  #1180 (line in Coconut source)


    spec = BlockSpec(  #1186 (line in Coconut source)
        "ListItem",  #1187 (line in Coconut source)
        start(),  #1188 (line in Coconut source)
        _render_all,  #1189 (line in Coconut source)
        lambda indent, _: indent <= 3,  #1190 (line in Coconut source)
        const(True),  #1191 (line in Coconut source)
        blockContinue=_item_continue,  #1192 (line in Coconut source)
        blockFinalize=_item_end)  #1193 (line in Coconut source)
    return spec  #1195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listItemSpec)  #1174 (line in Coconut source)


@do  #1198 (line in Coconut source)
async def _item_continue(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #1199 (line in Coconut source)
    pos = await getPosition  #1200 (line in Coconut source)
    # (an item that starts with a blank line can't have a second one)
    if not (node.rootLabel.blockBlanks and not node.subForest) and (  #1202 (line in Coconut source)
        await option(  #1203 (line in Coconut source)
            False,  #1204 (line in Coconut source)
            gobbleSpaces(node.rootLabel.blockData.listItemIndent).__fmap__(const(True)))):  #1205 (line in Coconut source)
        return pure((pos, node))  #1208 (line in Coconut source)
    await lookAhead(blankLine)  #1209 (line in Coconut source)
    return pure((pos, node))  #1210 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_item_continue)  #1198 (line in Coconut source)


def _runs(lines: T.List[int]) -> int:  #1213 (line in Coconut source)
    """How many groups of consecutive lines there are."""  #1214 (line in Coconut source)
    return len({n + i for i, n in enumerate(lines)})  #1215 (line in Coconut source)


# (which is the one that this is on, at the end of a document that doesn't end
#  with a newline: commonmark-0.4 would say that a blank line before that is the
#  item's last one, so the list would be tight)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_runs)  #1213 (line in Coconut source)


_last_line: BlockParser[int] = getPosition.__bind__(lambda pos: (  #1221 (line in Coconut source)
    option(1, eof.__fmap__(const(0 if pos.sourceColumn > 1 else 1))).__fmap__(  #1222 (line in Coconut source)
        _coconut_left_section(_coconut_minus, pos.sourceLine))))  #1223 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1221 (line in Coconut source)


@do  #1228 (line in Coconut source)
async def _item_end(node: BlockNode, parent: BlockNode) -> BlockParser[BlockNode]:  #1229 (line in Coconut source)
    lists = [  #1230 (line in Coconut source)
        child.rootLabel.blockBlanks  #1231 (line in Coconut source)
        for child in node.subForest  #1232 (line in Coconut source)
        if bspec(child).blockType in ("List", "TaskList")]  #1233 (line in Coconut source)
    blanks = sorted(set(flatten([node.rootLabel.blockBlanks, *lists])), reverse=True)  #1235 (line in Coconut source)
    last = await _last_line  #1236 (line in Coconut source)
    at_end = bool(blanks) and blanks[0] >= last  #1237 (line in Coconut source)
    groups = _runs(blanks)  #1238 (line in Coconut source)
    item = node.rootLabel.blockData._replace(  #1239 (line in Coconut source)
        listItemBlanksInside=groups > 1 or groups == 1 and not at_end,  #1240 (line in Coconut source)
        listItemBlanksAtEnd=at_end)  #1241 (line in Coconut source)
    return defaultFinalizer(_with_data(node, blockData=item), parent)  #1243 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_item_end)  #1228 (line in Coconut source)


@_coconut_tco  #1246 (line in Coconut source)
def tightened(node: BlockNode) -> BlockNode:  #1246 (line in Coconut source)
    """A block whose paragraphs are plain text."""  #1247 (line in Coconut source)
    return _coconut_tail_call_of(_with_children)(node, [  #1248 (line in Coconut source)
        _with_data(child, blockSpec=plainSpec) if _is_type("Paragraph", child) else child  #1249 (line in Coconut source)
        for child in node.subForest])  #1250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tightened)  #1246 (line in Coconut source)


@do  #1254 (line in Coconut source)
async def _list_end(node: BlockNode, parent: BlockNode) -> BlockParser[BlockNode]:  #1255 (line in Coconut source)
    items = [child.rootLabel.blockData for child in node.subForest]  #1256 (line in Coconut source)
    loose = any(map(((lambda _coconut_obj: _coconut_obj.listItemBlanksInside) if TYPE_CHECKING else _coconut.operator.attrgetter("listItemBlanksInside")), items)) or any(  #1257 (line in Coconut source)
        map(((lambda _coconut_obj: _coconut_obj.listItemBlanksAtEnd) if TYPE_CHECKING else _coconut.operator.attrgetter("listItemBlanksAtEnd")), items[1:]))  #1258 (line in Coconut source)
    last = await _last_line  #1260 (line in Coconut source)
    blanks = node.rootLabel.blockBlanks  #1261 (line in Coconut source)
    ended = bool(items) and items[0].listItemBlanksAtEnd and blanks[:1] != [last,]  #1262 (line in Coconut source)
    return defaultFinalizer(_with_children(  #1263 (line in Coconut source)
        _with_data(  #1264 (line in Coconut source)
            node,  #1265 (line in Coconut source)
            blockData=node.rootLabel.blockData._replace(  #1266 (line in Coconut source)
                listSpacing=LooseList() if loose else TightList()),  #1267 (line in Coconut source)
            blockBlanks=[last, *blanks] if ended else blanks),  #1269 (line in Coconut source)
        list(node.subForest) if loose else list(map(tightened, node.subForest)))  #1271 (line in Coconut source)
        , parent)  #1272 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list_end)  #1254 (line in Coconut source)


@do  #1275 (line in Coconut source)
async def _render_list(node: BlockNode) -> BlockParser[T.Any]:  #1276 (line in Coconut source)
    output = await getBlockOutput  #1277 (line in Coconut source)
    items = await renderChildren(node)  #1278 (line in Coconut source)
    found = node.rootLabel.blockData  #1279 (line in Coconut source)
    return pure(list_(output, found.listType, found.listSpacing, items))  #1280 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_list)  #1275 (line in Coconut source)


listSpec = BlockSpec(  #1283 (line in Coconut source)
    "List",  #1284 (line in Coconut source)
    parserZero,  #1285 (line in Coconut source)
    _render_list,  #1286 (line in Coconut source)
    blockCanContain=lambda spec: spec.blockType == "ListItem",  #1287 (line in Coconut source)
    blockContinue=_always_continue,  #1288 (line in Coconut source)
    blockFinalize=_list_end)  #1289 (line in Coconut source)


# Lines:


@lazy  #1296 (line in Coconut source)
@do  #1297 (line in Coconut source)
async def _break_start() -> BlockParser[BlockStartResult]:  #1298 (line in Coconut source)
    await nonindentSpaces  #1299 (line in Coconut source)
    pos = await getPosition  #1300 (line in Coconut source)
    first = await satisfyTok(lambda tok: tok.tokContents in ("-", "_", "*"))  #1301 (line in Coconut source)
    rest = await takeWhileTok(  #1302 (line in Coconut source)
        lambda tok: (isinstance)(tok.tokType, Spaces) or tok.tokContents == first.tokContents)  #1303 (line in Coconut source)
    await guard_(sum((not (isinstance)(tok.tokType, Spaces) for tok in rest)) >= 2)  #1305 (line in Coconut source)
    return option(None, atLineEnd.__fmap__(const(True))).__bind__(lambda ended: (  #1306 (line in Coconut source)
        getPosition.__fmap__(BlockStartNoMatchBefore) if ended is None  #1307 (line in Coconut source)
        else addNodeToStack(_new_node(thematicBreakSpec, pos)).__fmap__(  #1308 (line in Coconut source)
            const(BlockStartMatch()))))  #1309 (line in Coconut source)


#: thematicBreakSpec :: (Monad m, IsBlock il bl) => BlockSpec m il bl

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_break_start)  #1296 (line in Coconut source)


thematicBreakSpec = BlockSpec(  #1315 (line in Coconut source)
    "ThematicBreak",  #1316 (line in Coconut source)
    _break_start,  #1317 (line in Coconut source)
    lambda _: _made(thematicBreak),  #1318 (line in Coconut source)
    _coconut_partial(nonindentedStart, [Symbol("-"), Symbol("_"), Symbol("*")]))  #1319 (line in Coconut source)


# Code:


@lazy  #1326 (line in Coconut source)
@do  #1327 (line in Coconut source)
async def _indented_start() -> BlockParser[BlockStartResult]:  #1328 (line in Coconut source)
    await _not_in_paragraph  #1329 (line in Coconut source)
    st = await getState  #1330 (line in Coconut source)
    await guard_(not st.maybeLazy)  #1331 (line in Coconut source)
    await gobbleSpaces(4)  #1332 (line in Coconut source)
    pos = await getPosition  #1333 (line in Coconut source)
    await notFollowedBy(blankLine)  #1334 (line in Coconut source)
    await addNodeToStack(_new_node(indentedCodeSpec, pos))  #1335 (line in Coconut source)
    return pure(BlockStartMatch())  #1336 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indented_start)  #1326 (line in Coconut source)


@_coconut_tco  #1339 (line in Coconut source)
def _indented_continue(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #1339 (line in Coconut source)
    return _coconut_tail_call_of(gobbleSpaces(4).__fmap__(const(())).__alt__(  #1340 (line in Coconut source)
        try_(skipSpaces.__bind__(lambda _: lookAhead(lineEnd)).__fmap__(const(())))  #1341 (line in Coconut source)
        ).__bind__)(lambda _: getPosition.__fmap__(lambda pos: (pos, node)))  #1342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indented_continue)  #1339 (line in Coconut source)


def _is_blank(toks: T.List[Tok]) -> bool:  #1345 (line in Coconut source)
    return all(  #1345 (line in Coconut source)
        ((isinstance)(tok.tokType, (Spaces, LineEnd)) for tok in toks))  #1346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_blank)  #1345 (line in Coconut source)


@_coconut_tco  #1350 (line in Coconut source)
def _indented_end(node: BlockNode, parent: BlockNode) -> BlockParser[BlockNode]:  #1350 (line in Coconut source)
    _coconut_where_blanks_0 = (  #1356 (line in Coconut source)
        (len)(  #1360 (line in Coconut source)
        (list)(  #1359 (line in Coconut source)
        (takewhile)(_is_blank,  #1358 (line in Coconut source)
        node.rootLabel.blockLines))))  #1357 (line in Coconut source)


    #: indentedCodeSpec :: (Monad m, IsBlock il bl) => BlockSpec m il bl
    return _coconut_tail_call_of(defaultFinalizer)(_with_data(  #1351 (line in Coconut source)
        node,  #1352 (line in Coconut source)
        blockLines=node.rootLabel.blockLines[_coconut_where_blanks_0:],  #1353 (line in Coconut source)
        blockStartPos=node.rootLabel.blockStartPos[_coconut_where_blanks_0:])  #1354 (line in Coconut source)
        , parent)  #1355 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indented_end)  #1350 (line in Coconut source)


indentedCodeSpec = BlockSpec(  #1365 (line in Coconut source)
    "IndentedCode",  #1366 (line in Coconut source)
    _indented_start,  #1367 (line in Coconut source)
    lambda node: _made(lambda output: codeBlock(output, "", untokenize(getBlockText(node)))),  #1368 (line in Coconut source)
    lambda indent, _: indent >= 4,  #1369 (line in Coconut source)
    blockContainsLines=True,  #1370 (line in Coconut source)
    blockContinue=_indented_continue,  #1371 (line in Coconut source)
    blockFinalize=_indented_end)  #1372 (line in Coconut source)


class FencedData(_coconut.NamedTuple("FencedData", [("fence", 'str'), ("fenceLength", 'int'), ("fenceIndent", 'int'), ("fenceInfo", 'str'), ("fenceAttributes", 'Attributes')])):  #1376 (line in Coconut source)
    __slots__ = ()  #1376 (line in Coconut source)
    _coconut_is_data = True  #1376 (line in Coconut source)
    __match_args__ = ('fence', 'fenceLength', 'fenceIndent', 'fenceInfo', 'fenceAttributes')  #1376 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1376 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1376 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1376 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1376 (line in Coconut source)
    def __eq__(self, other):  #1376 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1376 (line in Coconut source)
    def __hash__(self):  #1376 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1376 (line in Coconut source)
    if not TYPE_CHECKING:  #1376 (line in Coconut source)
        fence: str  #1376 (line in Coconut source)
        fenceLength: int  #1376 (line in Coconut source)
        fenceIndent: int  #1376 (line in Coconut source)
        fenceInfo: str  #1376 (line in Coconut source)
        fenceAttributes: Attributes  #1376 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1376 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1376 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1376 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1376 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1376 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fence, fenceLength, fenceIndent, fenceInfo, fenceAttributes,) = _coconut.data_field_getters(5)  #1376 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1376 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fence', 'fenceLength', 'fenceIndent', 'fenceInfo', 'fenceAttributes'))  #1376 (line in Coconut source)


@lazy  #1385 (line in Coconut source)
@do  #1386 (line in Coconut source)
async def _fenced_start() -> BlockParser[BlockStartResult]:  #1387 (line in Coconut source)
    before = await getPosition  #1388 (line in Coconut source)
    await nonindentSpaces  #1389 (line in Coconut source)
    pos = await getPosition  #1390 (line in Coconut source)
    ticks = await many1(symbol("`")).__alt__(many1(symbol("~")))  #1391 (line in Coconut source)
    await guard_(len(ticks) >= 3)  #1392 (line in Coconut source)
    fence = ticks[0].tokContents  #1393 (line in Coconut source)
    await skipSpaces  #1394 (line in Coconut source)
    info = await many(pEscapedSymbol.__alt__(satisfyTok(  #1395 (line in Coconut source)
        lambda tok: not (isinstance)(tok.tokType, LineEnd) and (  #1396 (line in Coconut source)
            fence != "`" or tok.tokContents != "`"))))  #1397 (line in Coconut source)
    await atLineEnd  #1400 (line in Coconut source)
    toks, attributes = await parseFinalAttributes(  #1401 (line in Coconut source)
        False, tokenize("info string", unEntity(info).strip()))  #1402 (line in Coconut source)
    found = FencedData(  #1404 (line in Coconut source)
        fence,  #1405 (line in Coconut source)
        len(ticks),  #1406 (line in Coconut source)
        pos.sourceColumn - before.sourceColumn,  #1407 (line in Coconut source)
        untokenize(toks),  #1408 (line in Coconut source)
        attributes)  #1409 (line in Coconut source)
    await addNodeToStack(_new_node(fencedCodeSpec, pos, blockData=found))  #1411 (line in Coconut source)
    return pure(BlockStartMatch())  #1412 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fenced_start)  #1385 (line in Coconut source)


@do  #1415 (line in Coconut source)
async def _fence_end(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #1416 (line in Coconut source)
    await nonindentSpaces  #1417 (line in Coconut source)
    pos = await getPosition  #1418 (line in Coconut source)
    ticks = await symbols(node.rootLabel.blockData.fence)  #1419 (line in Coconut source)
    await guard_(len(ticks) >= node.rootLabel.blockData.fenceLength)  #1420 (line in Coconut source)
    await skipSpaces  #1421 (line in Coconut source)
    await atLineEnd  #1422 (line in Coconut source)
    await endOfBlock  #1423 (line in Coconut source)
    return pure((pos, node))  #1424 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fence_end)  #1415 (line in Coconut source)


@do  #1427 (line in Coconut source)
async def _fenced_line(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #1428 (line in Coconut source)
    pos = await getPosition  #1429 (line in Coconut source)
    await gobbleUpToSpaces(node.rootLabel.blockData.fenceIndent)  #1430 (line in Coconut source)
    return pure((pos, node))  #1431 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fenced_line)  #1427 (line in Coconut source)


@_coconut_tco  #1434 (line in Coconut source)
def _render_fenced(node: BlockNode) -> BlockParser[T.Any]:  #1434 (line in Coconut source)
    _coconut_where_found_0: FencedData = node.rootLabel.blockData  #1438 (line in Coconut source)


    #: fencedCodeSpec :: (Monad m, IsBlock il bl) => BlockSpec m il bl
    return _coconut_tail_call_of(_made)(lambda output: addAttributes(_coconut_where_found_0.fenceAttributes, codeBlock(  #1435 (line in Coconut source)
        output, _coconut_where_found_0.fenceInfo, untokenize(getBlockText(node)[1:]))))  #1436 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_fenced)  #1434 (line in Coconut source)


fencedCodeSpec = BlockSpec(  #1442 (line in Coconut source)
    "FencedCode",  #1443 (line in Coconut source)
    _fenced_start,  #1444 (line in Coconut source)
    _render_fenced,  #1445 (line in Coconut source)
    _coconut_partial(nonindentedStart, [Symbol("`"), Symbol("~")]),  #1446 (line in Coconut source)
    blockContainsLines=True,  #1447 (line in Coconut source)
    blockContinue=lambda node: try_(_fence_end(node)).__alt__(_fenced_line(node)))  #1448 (line in Coconut source)


# HTML, whose blocks CommonMark has seven kinds of, that start and end differently:


_verbatim = ("script", "pre", "style", "textarea")  #1455 (line in Coconut source)

_block_tags = frozenset("""
    address article aside base basefont blockquote body caption center col colgroup dd details dialog dir div dl dt
    fieldset figcaption figure footer form frame frameset h1 h2 h3 h4 h5 h6 head header hr html iframe legend li link
    main menu menuitem nav noframes ol optgroup option p param search section summary table tbody td tfoot th thead
    title tr track ul
""".split())  #1462 (line in Coconut source)


def _symbols_of(text: str) -> BlockParser[T.Any]:  #1465 (line in Coconut source)
    return reduce(  #1465 (line in Coconut source)
        lambda p, q: p.__bind__(lambda _: q), map(symbol, text))  #1466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_symbols_of)  #1465 (line in Coconut source)


_after_name: BlockParser[T.Any] = choice([spaceTok, symbol(">"), lookAhead(lineEnd)])  #1470 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1470 (line in Coconut source)


@lazy  #1473 (line in Coconut source)
@do  #1474 (line in Coconut source)
async def _whole_tag() -> BlockParser[T.Any]:  #1475 (line in Coconut source)
    toks = await htmlOpenTag.__alt__(htmlClosingTag)  #1476 (line in Coconut source)
    await guard_(not any(((isinstance)(tok.tokType, LineEnd) for tok in toks)))  #1477 (line in Coconut source)
    await skipSpaces  #1478 (line in Coconut source)
    return lookAhead(lineEnd)  #1479 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_whole_tag)  #1473 (line in Coconut source)


_html_starts: T.List[BlockParser[T.Any]] = list(map(try_, [  #1482 (line in Coconut source)
    satisfyWord(_coconut_partial(isOneOfCI, _verbatim)).__bind__(lambda _: _after_name),  #1483 (line in Coconut source)
    _symbols_of("!--"),  #1484 (line in Coconut source)
    symbol("?"),  #1485 (line in Coconut source)
    symbol("!").__bind__(  #1486 (line in Coconut source)
        lambda _: satisfyWord(lambda word: word[0].isascii() and word[0].isalpha())),  #1487 (line in Coconut source)
    _symbols_of("![").__bind__(lambda _: satisfyWord((_coconut_complex_partial(_coconut.operator.eq, {1: "CDATA"}, 2, ())))).__bind__(  #1489 (line in Coconut source)
        lambda _: symbol("[")),  #1490 (line in Coconut source)
    optional(symbol("/")).__bind__(lambda _: satisfyWord(_coconut_partial(isOneOfCI, _block_tags))).__bind__(  #1492 (line in Coconut source)
        lambda _: _after_name.__alt__(_symbols_of("/>"))),  #1493 (line in Coconut source)
    _whole_tag]))  #1495 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1482 (line in Coconut source)


@_coconut_tco  #1499 (line in Coconut source)
def _skip_to(ending: BlockParser[T.Any]) -> BlockParser[Unit]:  #1499 (line in Coconut source)
    return _coconut_tail_call_of(try_)(  #1500 (line in Coconut source)
        skipManyTill(  #1501 (line in Coconut source)
            satisfyTok(lambda tok: not (isinstance)(tok.tokType, LineEnd)), try_(ending)))  #1502 (line in Coconut source)


# (the last two kinds go on until a blank line)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_skip_to)  #1499 (line in Coconut source)


_html_ends: T.List[BlockParser[Unit]] = list(map(_skip_to, [  #1508 (line in Coconut source)
    _symbols_of("</").__bind__(lambda _: satisfyWord(_coconut_partial(isOneOfCI, _verbatim))).__bind__(  #1509 (line in Coconut source)
        lambda _: symbol(">")),  #1510 (line in Coconut source)
    _symbols_of("-->"),  #1512 (line in Coconut source)
    _symbols_of("?>"),  #1513 (line in Coconut source)
    symbol(">"),  #1514 (line in Coconut source)
    _symbols_of("]]>")]))  #1515 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1508 (line in Coconut source)


@lazy  #1519 (line in Coconut source)
@do  #1520 (line in Coconut source)
async def _html_line() -> BlockParser[int]:  #1521 (line in Coconut source)
    """The first line of a block of HTML, and what kind it is, or 0 if it also ends there."""  #1522 (line in Coconut source)
    await nonindentSpaces  #1523 (line in Coconut source)
    await symbol("<")  #1524 (line in Coconut source)
    kind = await lookAhead(  #1525 (line in Coconut source)
        choice([p.__fmap__(const(n)) for n, p in enumerate(_html_starts, 1)]))  #1526 (line in Coconut source)
    finished = await option(  #1528 (line in Coconut source)
        False, _html_ends[kind - 1].__fmap__(const(True)) if kind <= 5 else parserZero)  #1529 (line in Coconut source)
    if kind == 7:  #1531 (line in Coconut source)
        await _not_in_paragraph  #1532 (line in Coconut source)
    await takeWhileTok(lambda tok: not (isinstance)(tok.tokType, LineEnd))  #1533 (line in Coconut source)
    return pure(0 if finished else kind)  #1534 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_html_line)  #1519 (line in Coconut source)


@lazy  #1537 (line in Coconut source)
@do  #1538 (line in Coconut source)
async def _html_start() -> BlockParser[BlockStartResult]:  #1539 (line in Coconut source)
    pos = await getPosition  #1540 (line in Coconut source)
    kind, toks = await withRaw(_html_line)  #1541 (line in Coconut source)
    await addNodeToStack(_new_node(rawHtmlSpec, pos, blockData=kind, blockLines=[toks,]))  #1542 (line in Coconut source)
    return pure(BlockStartMatch())  #1543 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_html_start)  #1537 (line in Coconut source)


@do  #1546 (line in Coconut source)
async def _html_continue(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #1547 (line in Coconut source)
    pos = await getPosition  #1548 (line in Coconut source)
    kind = node.rootLabel.blockData  #1549 (line in Coconut source)
    await guard_(kind)  #1550 (line in Coconut source)
    if kind >= 6:  #1551 (line in Coconut source)
        await notFollowedBy(blankLine)  #1552 (line in Coconut source)
        return pure((pos, node))  #1553 (line in Coconut source)
    if not await option(False, lookAhead(_html_ends[kind - 1]).__fmap__(const(True))):  #1554 (line in Coconut source)
        return pure((pos, node))  #1555 (line in Coconut source)
    await endOfBlock  #1556 (line in Coconut source)
    toks = await takeWhileTok(lambda tok: not (isinstance)(tok.tokType, LineEnd))  #1557 (line in Coconut source)
    ending = await option([], lookAhead(lineEnd).__fmap__(lambda tok: [tok,]))  #1558 (line in Coconut source)
    return pure((  #1559 (line in Coconut source)
            pos,  #1561 (line in Coconut source)
            _with_data(  #1562 (line in Coconut source)
                node, blockData=0, blockLines=[toks + ending, *node.rootLabel.blockLines])))  #1563 (line in Coconut source)


#: rawHtmlSpec :: (Monad m, IsBlock il bl) => BlockSpec m il bl

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_html_continue)  #1546 (line in Coconut source)


rawHtmlSpec = BlockSpec(  #1570 (line in Coconut source)
    "RawHTML",  #1571 (line in Coconut source)
    _html_start,  #1572 (line in Coconut source)
    lambda node: _made(  #1573 (line in Coconut source)
        lambda output: rawBlock(output, Format("html"), untokenize(getBlockText(node)))),  #1574 (line in Coconut source)
    _coconut_partial(nonindentedStart, [Symbol("<"),]),  #1576 (line in Coconut source)
    blockContainsLines=True,  #1577 (line in Coconut source)
    blockContinue=lambda node: try_(_html_continue(node)))  #1578 (line in Coconut source)

#: defaultBlockSpecs :: (Monad m, IsBlock il bl) => [BlockSpec m il bl]
defaultBlockSpecs: T.List[BlockSpec] = [  #1582 (line in Coconut source)
    indentedCodeSpec,  #1583 (line in Coconut source)
    fencedCodeSpec,  #1584 (line in Coconut source)
    blockQuoteSpec,  #1585 (line in Coconut source)
    atxHeadingSpec,  #1586 (line in Coconut source)
    setextHeadingSpec,  #1587 (line in Coconut source)
    thematicBreakSpec,  #1588 (line in Coconut source)
    listItemSpec(bulletListMarker.__alt__(orderedListMarker)),  #1589 (line in Coconut source)
    rawHtmlSpec,  #1590 (line in Coconut source)
    attributeSpec]  #1591 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1582 (line in Coconut source)


__all__ = [  #1595 (line in Coconut source)
    "BlockStartResult",  #1596 (line in Coconut source)
    "anyBlockStart",  #1597 (line in Coconut source)
    "noBlockStart",  #1598 (line in Coconut source)
    "nonindentedStart",  #1599 (line in Coconut source)
    "defaultFinalizer",  #1600 (line in Coconut source)
    "BlockSpec",  #1601 (line in Coconut source)
    "BlockData",  #1602 (line in Coconut source)
    "defBlockData",  #1603 (line in Coconut source)
    "BPState",  #1604 (line in Coconut source)
    "getBlockOutput",  #1605 (line in Coconut source)
    "bspec",  #1606 (line in Coconut source)
    "mkBlockParser",  #1607 (line in Coconut source)
    "collapseNodeStack",  #1608 (line in Coconut source)
    "endOfBlock",  #1609 (line in Coconut source)
    "addNodeToStack",  #1610 (line in Coconut source)
    "interruptsParagraph",  #1611 (line in Coconut source)
    "getBlockText",  #1612 (line in Coconut source)
    "removeIndent",  #1613 (line in Coconut source)
    "runInlineParser",  #1614 (line in Coconut source)
    "renderChildren",  #1615 (line in Coconut source)
    "docSpec",  #1616 (line in Coconut source)
    "refLinkDefSpec",  #1617 (line in Coconut source)
    "linkReferenceDef",  #1618 (line in Coconut source)
    "extractReferenceLinks",  #1619 (line in Coconut source)
    "paraSpec",  #1620 (line in Coconut source)
    "plainSpec",  #1621 (line in Coconut source)
    "attributeSpec",  #1622 (line in Coconut source)
    "parseFinalAttributes",  #1623 (line in Coconut source)
    "atxHeadingSpec",  #1624 (line in Coconut source)
    "setextHeadingSpec",  #1625 (line in Coconut source)
    "blockQuoteSpec",  #1626 (line in Coconut source)
    "ListData",  #1627 (line in Coconut source)
    "ListItemData",  #1628 (line in Coconut source)
    "getParentListType",  #1629 (line in Coconut source)
    "bulletListMarker",  #1630 (line in Coconut source)
    "orderedListMarker",  #1631 (line in Coconut source)
    "listItemSpec",  #1632 (line in Coconut source)
    "tightened",  #1633 (line in Coconut source)
    "listSpec",  #1634 (line in Coconut source)
    "thematicBreakSpec",  #1635 (line in Coconut source)
    "indentedCodeSpec",  #1636 (line in Coconut source)
    "FencedData",  #1637 (line in Coconut source)
    "fencedCodeSpec",  #1638 (line in Coconut source)
    "rawHtmlSpec",  #1639 (line in Coconut source)
    "defaultBlockSpecs",  #1640 (line in Coconut source)
    "BlockParser",  #1641 (line in Coconut source)
    "BlockNode",  #1642 (line in Coconut source)
    "BlockStartMatch",  #1643 (line in Coconut source)
    "BlockStartNoMatchBefore"]  #1644 (line in Coconut source)
