#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x52c8abf9

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Text/CSS/Parse.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.CSS.Parse (from the css-text package): a parser of CSS, which is only
taken apart into selectors, and the names and values of properties.

    parseBlocks("foo{a:b;c:d}") == Right([("foo", [("a", "b"), ("c", "d")])])
    parseNestedBlocks("@media print {* {color: red} }") == Right(
        [NestedBlock("@media print", [LeafBlock(("*", [("color", "red")]))])]
    )
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.do_notation import do  #12 (line in Coconut source)
from prelude.base.operators import _coconut_op_U2a_U3e  #13 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a  #13 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #13 (line in Coconut source)
from prelude.base.operators import _coconut_op_U24_U3e  #13 (line in Coconut source)
from prelude.base.types import Either  #14 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.Data.Attoparsec.Text import anyChar  #15 (line in Coconut source)
from prelude.Data.Attoparsec.Text import char  #15 (line in Coconut source)
from prelude.Data.Attoparsec.Text import many_  #15 (line in Coconut source)
from prelude.Data.Attoparsec.Text import manyTill_  #15 (line in Coconut source)
from prelude.Data.Attoparsec.Text import option  #15 (line in Coconut source)
from prelude.Data.Attoparsec.Text import Parser  #15 (line in Coconut source)
from prelude.Data.Attoparsec.Text import parseOnly  #15 (line in Coconut source)
from prelude.Data.Attoparsec.Text import sepBy_  #15 (line in Coconut source)
from prelude.Data.Attoparsec.Text import skipMany  #15 (line in Coconut source)
from prelude.Data.Attoparsec.Text import skipMany1  #15 (line in Coconut source)
from prelude.Data.Attoparsec.Text import space  #15 (line in Coconut source)
from prelude.Data.Attoparsec.Text import string  #15 (line in Coconut source)
from prelude.Data.Attoparsec.Text import takeTill  #15 (line in Coconut source)
from prelude.Data.Attoparsec.Text import takeWhile1  #15 (line in Coconut source)

#: a selector, and its properties
if TYPE_CHECKING:  #33 (line in Coconut source)
    CssBlock = _coconut.TypeAliasType("CssBlock", '(_coconut.typing.Tuple[str, _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]])')  # type: _coconut.typing.TypeAlias  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    CssBlock = _coconut_type_alias('CssBlock', '(_coconut.typing.Tuple[str, _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]])', _coconut.globals())  #33 (line in Coconut source)



class _coconut_union_AnyNestedBlock(_coconut.union_base):  #36 (line in Coconut source)
    """
    data NestedBlock = NestedBlock Text [NestedBlock] | LeafBlock CssBlock
    -- NestedBlock has other blocks in it, as a media query does
    """  #40 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    if TYPE_CHECKING:  #36 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NestedBlock], _coconut.typing.Type[LeafBlock]], ...]]'  #36 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AnyNestedBlock]]'  #36 (line in Coconut source)
    else:  #36 (line in Coconut source)
        _coconut_union_variants = ('NestedBlock', 'LeafBlock')  #36 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_AnyNestedBlock = _coconut.class_named(_coconut_py_str('AnyNestedBlock'))(_coconut_union_AnyNestedBlock)  #36 (line in Coconut source)
class NestedBlock(_coconut_union_AnyNestedBlock, _coconut.NamedTuple("NestedBlock", [("selector", 'str'), ("blocks", '_coconut.typing.Sequence[AnyNestedBlock]')]), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('selector', 'blocks')  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        selector: str  #41 (line in Coconut source)
        blocks: _coconut.typing.Sequence[AnyNestedBlock]  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (selector, blocks,) = _coconut.data_field_getters(2)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('selector', 'blocks'))  #41 (line in Coconut source)
class LeafBlock(_coconut_union_AnyNestedBlock, _coconut.NamedTuple("LeafBlock", [("block", 'CssBlock')]), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('block',)  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        block: CssBlock  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (block,) = _coconut.data_field_getters(1)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('block',))  #42 (line in Coconut source)


if TYPE_CHECKING:  #36 (line in Coconut source)
    AnyNestedBlock: _coconut.typing.TypeAlias = NestedBlock | LeafBlock  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    _coconut_union_AnyNestedBlock.__union_variants__ = (NestedBlock, LeafBlock)  #36 (line in Coconut source)
    _coconut_union_AnyNestedBlock.__union__ = _coconut_union_AnyNestedBlock  #36 (line in Coconut source)
    AnyNestedBlock = _coconut_union_AnyNestedBlock  #36 (line in Coconut source)

_skip_space: Parser[Unit] = skipMany(  #45 (line in Coconut source)
    (_coconut_op_U3c_U7c_U3e)(((_coconut_op_U24_U3e)((_coconut_op_U2a_U3e)(string("/*"), manyTill_(anyChar, string("*/"))), ())), skipMany1(space)))  #46 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)

#: without a }, or the blocks after a media query would be taken for its own
_selector: Parser[str] = takeTill(_coconut_complex_partial(_coconut_in, {1: "{}"}, 2, ()))  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)

_value: Parser[str] = takeTill(_coconut_complex_partial(_coconut_in, {1: ";}"}, 2, ())).__fmap__(((lambda _coconut_obj: _coconut_obj.strip()) if TYPE_CHECKING else _coconut.operator.methodcaller("strip")))  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)


@do  #55 (line in Coconut source)
@_coconut_lazy_annotated  #56 (line in Coconut source)
async def _attr() -> Parser[(_coconut.typing.Tuple[str, str])]:  #56 (line in Coconut source)
    await _skip_space  #57 (line in Coconut source)
    name = await ((_coconut_op_U3c_U2a)(takeWhile1(lambda c: c not in ":{}"), char(":")))  #58 (line in Coconut source)
    value = await _value  #59 (line in Coconut source)
    return pure((name.strip(), value))  #60 (line in Coconut source)



@do  #63 (line in Coconut source)
@_coconut_lazy_annotated  #64 (line in Coconut source)
async def _block() -> Parser[CssBlock]:  #64 (line in Coconut source)
    await _skip_space  #65 (line in Coconut source)
    selector = await ((_coconut_op_U3c_U2a)(_selector, char("{")))  #66 (line in Coconut source)
    attrs = await ((_coconut_op_U3c_U2a)((_coconut_op_U3c_U2a)(attrsParser, _skip_space), char("}")))  #67 (line in Coconut source)
    return pure((selector.strip(), attrs))  #68 (line in Coconut source)



@do  #71 (line in Coconut source)
@_coconut_lazy_annotated  #72 (line in Coconut source)
async def _nested_block() -> Parser[AnyNestedBlock]:  #72 (line in Coconut source)
    await _skip_space  #73 (line in Coconut source)
    selector = (await ((_coconut_op_U3c_U2a)(_selector, char("{")))).strip()  #74 (line in Coconut source)
    block = await (  #75 (line in Coconut source)
        (_coconut_op_U3c_U7c_U3e)(((_coconut_op_U3c_U2a)((_coconut_op_U3c_U2a)(attrsParser, _skip_space), char("}"))).__fmap__(  #76 (line in Coconut source)
            lambda attrs: LeafBlock((selector, attrs))), ((_coconut_op_U3c_U2a)((_coconut_op_U3c_U2a)(  #77 (line in Coconut source)
        many_(blockParser), _skip_space), char("}"))).__fmap__(  #79 (line in Coconut source)
            lambda blocks: NestedBlock(selector, [LeafBlock(block) for block in blocks]))))  #80 (line in Coconut source)
    return pure(block)  #83 (line in Coconut source)


#: attrParser :: Parser (Text, Text)
#: -- a property, without the semicolon after it

attrParser: Parser[(_coconut.typing.Tuple[str, str])] = _attr()  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)

#: attrsParser :: Parser [(Text, Text)]
attrsParser: Parser[_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]] = ((_coconut_op_U3c_U2a)(  #91 (line in Coconut source)
    sepBy_(attrParser, (_coconut_op_U2a_U3e)(char(";"), _skip_space)),  #92 (line in Coconut source)
    option("", (_coconut_op_U3c_U2a)(string(";"), _skip_space))))  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)

#: blockParser :: Parser (Text, [(Text, Text)])
blockParser: Parser[CssBlock] = _block()  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)

#: blocksParser :: Parser [(Text, [(Text, Text)])]
blocksParser: Parser[_coconut.typing.Sequence[CssBlock]] = many_(blockParser)  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def parseNestedBlocks(s: str) -> Either[str, _coconut.typing.Sequence[AnyNestedBlock]]:  #103 (line in Coconut source)
    """
    parseNestedBlocks :: Text -> Either String [NestedBlock]
    -- CSS with media queries, whose blocks can't have more blocks in them
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(parseOnly)(many_(_nested_block()), s)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseNestedBlocks)  #103 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def parseBlocks(s: str) -> Either[str, _coconut.typing.Sequence[CssBlock]]:  #111 (line in Coconut source)
    """
    parseBlocks :: Text -> Either String [CssBlock]
    -- only goes on until the first media query
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(parseOnly)(blocksParser, s)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBlocks)  #111 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def parseBlock(s: str) -> Either[str, CssBlock]:  #119 (line in Coconut source)
    """
    parseBlock :: Text -> Either String CssBlock
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(parseOnly)(blockParser, s)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBlock)  #119 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def parseAttrs(s: str) -> Either[str, _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]]:  #126 (line in Coconut source)
    """
    parseAttrs :: Text -> Either String [(Text, Text)]
    -- what's in a style attribute
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(parseOnly)(attrsParser, s)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseAttrs)  #126 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def parseAttr(s: str) -> Either[str, (_coconut.typing.Tuple[str, str])]:  #134 (line in Coconut source)
    """
    parseAttr :: Text -> Either String (Text, Text)
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(parseOnly)(attrParser, s)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseAttr)  #134 (line in Coconut source)


__all__ = [  #141 (line in Coconut source)
    "CssBlock",  #142 (line in Coconut source)
    "AnyNestedBlock",  #143 (line in Coconut source)
    "NestedBlock",  #144 (line in Coconut source)
    "LeafBlock",  #145 (line in Coconut source)
    "parseNestedBlocks",  #146 (line in Coconut source)
    "parseBlocks",  #147 (line in Coconut source)
    "parseBlock",  #148 (line in Coconut source)
    "attrParser",  #149 (line in Coconut source)
    "attrsParser",  #150 (line in Coconut source)
    "blockParser",  #151 (line in Coconut source)
    "blocksParser",  #152 (line in Coconut source)
    "parseAttr",  #153 (line in Coconut source)
    "parseAttrs"]  #154 (line in Coconut source)
