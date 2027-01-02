#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4dd1d2fb

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Text/Internal/Lucius.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Internal.Lucius (the shakespeare package): the parser of Lucius, and what
makes templates from it, where mixins' attributes either come after the rest of
a block's, as in Text.Lucius, or stay where they are, as in Text.Lucius.Ordered.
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.operators import _coconut_op_U2a_U3e  #11 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a  #11 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #11 (line in Coconut source)
from prelude.base.operators import _coconut_op_U24_U3e  #11 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3e_U3e_U3e_U3d  #11 (line in Coconut source)
from prelude.base.deriving import Bounded  #18 (line in Coconut source)
from prelude.base.deriving import deriving  #18 (line in Coconut source)
from prelude.base.deriving import Enum  #18 (line in Coconut source)
from prelude.base.deriving import Ord  #18 (line in Coconut source)
from prelude.base.deriving import Read  #18 (line in Coconut source)
from prelude.base.types import Either  #19 (line in Coconut source)
from prelude.base.types import ErrorCall  #19 (line in Coconut source)
from prelude.base.types import Left  #19 (line in Coconut source)
from prelude.base.types import Right  #19 (line in Coconut source)
from prelude.base.types import Unit  #19 (line in Coconut source)
from prelude.base.types import either  #19 (line in Coconut source)
from prelude.base.types import error  #19 (line in Coconut source)
from prelude.Text.IndentToBrace import i2b  #20 (line in Coconut source)
from prelude.Text.Internal.Css import AttrUnresolved  #21 (line in Coconut source)
from prelude.Text.Internal.Css import BlockUnresolved  #21 (line in Coconut source)
from prelude.Text.Internal.Css import Content  #21 (line in Coconut source)
from prelude.Text.Internal.Css import ContentMixin  #21 (line in Coconut source)
from prelude.Text.Internal.Css import ContentRaw  #21 (line in Coconut source)
from prelude.Text.Internal.Css import Contents  #21 (line in Coconut source)
from prelude.Text.Internal.Css import ContentUrl  #21 (line in Coconut source)
from prelude.Text.Internal.Css import ContentUrlParam  #21 (line in Coconut source)
from prelude.Text.Internal.Css import ContentVar  #21 (line in Coconut source)
from prelude.Text.Internal.Css import CssNoWhitespace  #21 (line in Coconut source)
from prelude.Text.Internal.Css import CssUrl  #21 (line in Coconut source)
from prelude.Text.Internal.Css import CssWhitespace  #21 (line in Coconut source)
from prelude.Text.Internal.Css import Mixin  #21 (line in Coconut source)
from prelude.Text.Internal.Css import TopAtBlock  #21 (line in Coconut source)
from prelude.Text.Internal.Css import TopAtDecl  #21 (line in Coconut source)
from prelude.Text.Internal.Css import TopBlock  #21 (line in Coconut source)
from prelude.Text.Internal.Css import TopLevelResolved  #21 (line in Coconut source)
from prelude.Text.Internal.Css import TopLevelUnresolved  #21 (line in Coconut source)
from prelude.Text.Internal.Css import TopVar  #21 (line in Coconut source)
from prelude.Text.Internal.Css import no_urls  #21 (line in Coconut source)
from prelude.Text.Internal.Css import renderCss  #21 (line in Coconut source)
from prelude.Text.Internal.Css import run_mixin  #21 (line in Coconut source)
from prelude.Text.Internal.Css import run_top_levels  #21 (line in Coconut source)
from prelude.Text.Internal.Css import used_identifiers  #21 (line in Coconut source)
from prelude.Text.Parsec import Parsec  #47 (line in Coconut source)
from prelude.Text.Parsec import ParseError  #47 (line in Coconut source)
from prelude.Text.Parsec import anyChar  #47 (line in Coconut source)
from prelude.Text.Parsec import char  #47 (line in Coconut source)
from prelude.Text.Parsec import choice  #47 (line in Coconut source)
from prelude.Text.Parsec import lazy  #47 (line in Coconut source)
from prelude.Text.Parsec import lookAhead  #47 (line in Coconut source)
from prelude.Text.Parsec import many  #47 (line in Coconut source)
from prelude.Text.Parsec import many1  #47 (line in Coconut source)
from prelude.Text.Parsec import manyTill  #47 (line in Coconut source)
from prelude.Text.Parsec import noneOf  #47 (line in Coconut source)
from prelude.Text.Parsec import oneOf  #47 (line in Coconut source)
from prelude.Text.Parsec import option  #47 (line in Coconut source)
from prelude.Text.Parsec import parse  #47 (line in Coconut source)
from prelude.Text.Parsec import parserFail  #47 (line in Coconut source)
from prelude.Text.Parsec import satisfy  #47 (line in Coconut source)
from prelude.Text.Parsec import skipMany  #47 (line in Coconut source)
from prelude.Text.Parsec import string  #47 (line in Coconut source)
from prelude.Text.Parsec import try_  #47 (line in Coconut source)
from prelude.Text.Shakespeare import VarType  #68 (line in Coconut source)
from prelude.Text.Shakespeare.Base import Deref  #69 (line in Coconut source)
from prelude.Text.Shakespeare.Base import Scope  #69 (line in Coconut source)
from prelude.Text.Shakespeare.Base import make_scope  #69 (line in Coconut source)
from prelude.Text.Shakespeare.Base import parseAt  #69 (line in Coconut source)
from prelude.Text.Shakespeare.Base import parseCaret  #69 (line in Coconut source)
from prelude.Text.Shakespeare.Base import parseHash  #69 (line in Coconut source)
from prelude.Text.Shakespeare.Base import read_template  #69 (line in Coconut source)


@deriving(Ord, Read, Enum, Bounded)  #80 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Order'))  #81 (line in Coconut source)
class _coconut_union_Order(_coconut.union_base):  #81 (line in Coconut source)
    """
    data Order = Ordered | Unordered
    -- whether mixins' attributes stay where they are among a block's
    """  #85 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    if TYPE_CHECKING:  #81 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Ordered], _coconut.typing.Type[Unordered]], ...]]'  #81 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Order]]'  #81 (line in Coconut source)
    else:  #81 (line in Coconut source)
        _coconut_union_variants = ('Ordered', 'Unordered')  #81 (line in Coconut source)
class Ordered(_coconut_union_Order, _coconut.collections.namedtuple("Ordered", ()), _coconut.union_variant):  #86 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ()  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)

class Unordered(_coconut_union_Order, _coconut.collections.namedtuple("Unordered", ()), _coconut.union_variant):  #87 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ()  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)



# The parser:


if TYPE_CHECKING:  #81 (line in Coconut source)
    Order: _coconut.typing.TypeAlias = Ordered | Unordered  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    _coconut_union_Order.__union_variants__ = (Ordered, Unordered)  #81 (line in Coconut source)
    _coconut_union_Order.__union__ = _coconut_union_Order  #81 (line in Coconut source)
    Order = _coconut_union_Order  #81 (line in Coconut source)

@lazy  #93 (line in Coconut source)
@_coconut_tco  #94 (line in Coconut source)
@_coconut_lazy_annotated  #94 (line in Coconut source)
def _comment() -> Parsec[Unit]:  #94 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U24_U3e))((_coconut_op_U2a_U3e)(try_(string("/*")), manyTill(anyChar, try_(string("*/")))), ())  #95 (line in Coconut source)



_space: Parsec[Unit] = (_coconut_op_U3c_U7c_U3e)(((_coconut_op_U24_U3e)(oneOf(" \t\n\r"), ())), _comment)  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)
_spaces: Parsec[Unit] = (_coconut_op_U24_U3e)(many(_space), ())  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def _keyword(s: str) -> Parsec[str]:  #102 (line in Coconut source)
    """stringCI :: String -> Parser (), which can be backed out of"""  #103 (line in Coconut source)
    return _coconut_tail_call_of(try_)(reduce((_coconut_op_U2a_U3e), [oneOf(c.lower() + c.upper()) for c in s]))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keyword)  #102 (line in Coconut source)


@do  #107 (line in Coconut source)
@_coconut_lazy_annotated  #108 (line in Coconut source)
async def _escape() -> Parsec[Content]:  #108 (line in Coconut source)
    await char("\\")  #109 (line in Coconut source)
    digits = await _at_most(6, satisfy(lambda c: c in "0123456789abcdefABCDEF"))  #110 (line in Coconut source)
    if not digits:  #111 (line in Coconut source)
        await parserFail("a character's code")  #112 (line in Coconut source)
    if len(digits) < 6:  #113 (line in Coconut source)
        await ((_coconut_op_U3c_U7c_U3e)((_coconut_op_U24_U3e)(try_(string("\r\n")), ""), satisfy(((lambda _coconut_obj: _coconut_obj.isspace()) if TYPE_CHECKING else _coconut.operator.methodcaller("isspace")))))  #114 (line in Coconut source)
    return pure(ContentRaw(chr(int(digits, 16))))  #115 (line in Coconut source)



@do  #118 (line in Coconut source)
@_coconut_lazy_annotated  #119 (line in Coconut source)
async def _at_most(n: int, c: Parsec[str]) -> Parsec[str]:  #119 (line in Coconut source)
    first = await option("", c) if n else ""  #120 (line in Coconut source)
    rest = (await _at_most(n - 1, c)) if first else ""  #121 (line in Coconut source)
    return pure(first + rest)  #122 (line in Coconut source)



@_coconut_tco  #125 (line in Coconut source)
def _contents(ends: str) -> Parsec[Contents]:  #125 (line in Coconut source)
    """
    parseContents :: String -> Parser Contents
    -- text with things to put in it, until one of the characters in ends
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(many1(  #130 (line in Coconut source)
        choice([  #131 (line in Coconut source)
                many1(noneOf(ends + "#@/\\")).__fmap__(_coconut_base_compose("".join, (ContentRaw, 0, False))),  #133 (line in Coconut source)
                parseHash.__fmap__(_coconut_partial(either, ContentRaw, ContentVar)),  #134 (line in Coconut source)
                parseAt.__fmap__(_coconut_partial(either, ContentRaw, _url)), (_coconut_op_U24_U3e)(  #135 (line in Coconut source)
                _comment, ContentRaw("")),  #136 (line in Coconut source)
                try_(_escape()),  #137 (line in Coconut source)
                noneOf(ends).__fmap__(ContentRaw)])  #138 (line in Coconut source)
        ).__fmap__)(_compressed)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_contents)  #125 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def _url(found: (_coconut.typing.Tuple[Deref, bool])) -> Content:  #144 (line in Coconut source)
    if found[1]:  #145 (line in Coconut source)
        return _coconut_tail_call_of(ContentUrlParam)(found[0])  #145 (line in Coconut source)
    return _coconut_tail_call_of(ContentUrl)(found[0])  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_url)  #144 (line in Coconut source)


def _compressed(contents: Contents) -> Contents:  #148 (line in Coconut source)
    """Text that's next to each other, joined."""  #149 (line in Coconut source)
    return reduce(_joined, contents, [])  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compressed)  #148 (line in Coconut source)


if TYPE_CHECKING:  #153 (line in Coconut source)
    def _joined(done: Contents, content: Content) -> Contents:  #153 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, ContentRaw, 'ContentRaw', 1)  # type: _coconut_matched_fields  #155 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((done,)))  #155 (line in Coconut source)
        _coconut_case_item_0 = done  #155 (line in Coconut source)
        if _coconut.isinstance(content, ContentRaw) and _coconut.bool():  #155 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #155 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 1  #155 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0[-1]  # pyright: ignore[reportGeneralTypeIssues]  #155 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, ContentRaw)  #155 (line in Coconut source)
            s = _coconut.data_fields_tuple(_coconut.fields_of(ContentRaw)(_coconut_case_item_1))[0]  #155 (line in Coconut source)
            before = _coconut.list(_coconut_case_item_0)[0:-1]  #155 (line in Coconut source)
            t = _coconut.data_fields_tuple(_coconut.fields_of(ContentRaw)(content))[0]  #155 (line in Coconut source)
            return [*before, ContentRaw(s + t)]  #155 (line in Coconut source)
        return [*done, content]  #156 (line in Coconut source)


else:  #153 (line in Coconut source)
    @_coconut_match_params('0 done, content', {"done": 'Contents', "content": 'Content', "return": 'Contents'})  #153 (line in Coconut source)
    def _joined(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #153 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #153 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #153 (line in Coconut source)

        _coconut_match_iterators_0 = _coconut_match_iterators()  #153 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #153 (line in Coconut source)
        if not _coconut_match_check_0:  #155 (line in Coconut source)
            if _coconut_match_args_len == 2:  #155 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)):  #155 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[0]), _coconut_match_args[0])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #155 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #155 (line in Coconut source)
                    if (_coconut.len(_coconut_match_temp_0) >= 1) and (_coconut.isinstance(_coconut_match_temp_1, ContentRaw if TYPE_CHECKING or _coconut_type(ContentRaw) is _coconut_type else _coconut_checkable(ContentRaw))):  #155 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0[-1]  #155 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, ContentRaw, 'ContentRaw', 1)  # type: _coconut_matched_fields  #155 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_2, ContentRaw if TYPE_CHECKING or _coconut_type(ContentRaw) is _coconut_type else _coconut_checkable(ContentRaw))) and (_coconut_match_temp_3 is not None):  #155 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_2, ContentRaw, 'ContentRaw', 1)  # type: _coconut_matched_fields  #155 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_temp_0[:-1]  #155 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_3[0]  #155 (line in Coconut source)
                            if _coconut_match_temp_4 is not None:  #155 (line in Coconut source)
                                _coconut_match_set_name_s = _coconut_match_temp_4[0]  #155 (line in Coconut source)
                                _coconut_match_set_name_before = _coconut_match_temp_5  #155 (line in Coconut source)
                                if not _coconut_match_kwargs:  #155 (line in Coconut source)
                                    _coconut_match_check_0 = True  #155 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #155 (line in Coconut source)
                                _coconut_match_check_0 = None  #155 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_2, ContentRaw, 'ContentRaw', 1, ())  #155 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #155 (line in Coconut source)
                            _coconut_match_check_0 = None  #155 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_1, ContentRaw, 'ContentRaw', 1, ())  #155 (line in Coconut source)
            if _coconut_match_check_0:  #155 (line in Coconut source)
                s = _coconut_match_set_name_s  #155 (line in Coconut source)
                before = _coconut_match_set_name_before  #155 (line in Coconut source)
                t = _coconut_match_set_name_t  #155 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #155 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #155 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #155 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([*before, ContentRaw(s)], ContentRaw(t))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #155 (line in Coconut source)

                return [*before, ContentRaw(s + t)]  #155 (line in Coconut source)

        if not _coconut_match_check_0:  #156 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("done" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("content" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("done")  #156 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("content")  #156 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_6  #156 (line in Coconut source)
                _coconut_match_set_name_content = _coconut_match_temp_7  #156 (line in Coconut source)
                if not _coconut_match_kwargs:  #156 (line in Coconut source)
                    _coconut_match_check_0 = True  #156 (line in Coconut source)
            if _coconut_match_check_0:  #156 (line in Coconut source)
                done = _coconut_match_set_name_done  #156 (line in Coconut source)
                content = _coconut_match_set_name_content  #156 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #156 (line in Coconut source)
                    done, = _coconut_match_iterators_0.finish((0,), done)  #156 (line in Coconut source)

                return [*done, content]  #156 (line in Coconut source)



        if not _coconut_match_check_0:  #153 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _joined', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #153 (line in Coconut source)




def _trimmed(contents: Contents) -> Contents:  #159 (line in Coconut source)
    return [c  #160 (line in Coconut source)
        for c in (  #161 (line in Coconut source)
            _stripped(c, i == 0, i == len(contents) - 1) for i, c in enumerate(contents))  #162 (line in Coconut source)
        if c != ContentRaw("")]  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_trimmed)  #159 (line in Coconut source)


if TYPE_CHECKING:  #168 (line in Coconut source)
    @_coconut_tco  #168 (line in Coconut source)
    def _stripped(content: Content, first: bool, last: bool) -> Content:  #168 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, ContentRaw, 'ContentRaw', 1)  # type: _coconut_matched_fields  #170 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, ContentRaw, 'ContentRaw', 1)  # type: _coconut_matched_fields  #171 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, ContentRaw, 'ContentRaw', 1)  # type: _coconut_matched_fields  #172 (line in Coconut source)
        if _coconut.isinstance(content, ContentRaw) and _coconut.isinstance(first, _coconut.bool) and first is True and _coconut.isinstance(last, _coconut.bool) and last is True:  #170 (line in Coconut source)
            _coconut_case_s_0 = _coconut.data_fields_tuple(_coconut.fields_of(ContentRaw)(content))[0]  #170 (line in Coconut source)
            return ContentRaw(_coconut_case_s_0.strip())  #170 (line in Coconut source)
        if _coconut.isinstance(content, ContentRaw) and _coconut.isinstance(first, _coconut.bool) and first is True and _coconut.isinstance(last, _coconut.bool) and last is False:  #171 (line in Coconut source)
            _coconut_case_s_1 = _coconut.data_fields_tuple(_coconut.fields_of(ContentRaw)(content))[0]  #171 (line in Coconut source)
            return ContentRaw(_coconut_case_s_1.lstrip())  #171 (line in Coconut source)
        if _coconut.isinstance(content, ContentRaw) and _coconut.isinstance(first, _coconut.bool) and first is False and _coconut.isinstance(last, _coconut.bool) and last is True:  #172 (line in Coconut source)
            _coconut_case_s_2 = _coconut.data_fields_tuple(_coconut.fields_of(ContentRaw)(content))[0]  #172 (line in Coconut source)
            return ContentRaw(_coconut_case_s_2.rstrip())  #172 (line in Coconut source)
        return content  #173 (line in Coconut source)


else:  #168 (line in Coconut source)
    @_coconut_tco  #168 (line in Coconut source)
    @_coconut_match_params('3 content, first, last', {"content": 'Content', "first": 'bool', "last": 'bool', "return": 'Content'})  #168 (line in Coconut source)
    def _stripped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #168 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #168 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #168 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #168 (line in Coconut source)
        if not TYPE_CHECKING:  #168 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_sentinel  #168 (line in Coconut source)
        if not _coconut_match_check_1:  #170 (line in Coconut source)
            if _coconut_match_args_len == 3:  #170 (line in Coconut source)
                if (_coconut_match_args[1] is True) and (_coconut_match_args[2] is True):  #170 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #170 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_9, ContentRaw if TYPE_CHECKING or _coconut_type(ContentRaw) is _coconut_type else _coconut_checkable(ContentRaw)):  #170 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_9, ContentRaw, 'ContentRaw', 1)  # type: _coconut_matched_fields  #170 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #170 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_8[0]  #170 (line in Coconut source)
                            if not _coconut_match_kwargs:  #170 (line in Coconut source)
                                _coconut_match_check_1 = True  #170 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #170 (line in Coconut source)
                            _coconut_match_check_1 = None  #170 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_9, ContentRaw, 'ContentRaw', 1, ())  #170 (line in Coconut source)
            if _coconut_match_check_1:  #170 (line in Coconut source)
                s = _coconut_match_set_name_s  #170 (line in Coconut source)

                return _coconut_tail_call_of(ContentRaw)(s.strip())  #170 (line in Coconut source)

        if not _coconut_match_check_1:  #171 (line in Coconut source)
            if _coconut_match_args_len == 3:  #171 (line in Coconut source)
                if (_coconut_match_args[1] is True) and (_coconut_match_args[2] is False):  #171 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #171 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_8 is _coconut_match_temp_10 or _coconut.isinstance(_coconut_match_temp_10, ContentRaw if TYPE_CHECKING or _coconut_type(ContentRaw) is _coconut_type else _coconut_checkable(ContentRaw))):  #171 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, ContentRaw, 'ContentRaw', 1) if TYPE_CHECKING or _coconut_match_temp_8 is not _coconut_match_temp_10 else _coconut_match_temp_10  # type: _coconut_matched_fields  #171 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #171 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_11[0]  #171 (line in Coconut source)
                            if not _coconut_match_kwargs:  #171 (line in Coconut source)
                                _coconut_match_check_1 = True  #171 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #171 (line in Coconut source)
                            _coconut_match_check_1 = None  #171 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_10, ContentRaw, 'ContentRaw', 1, ())  #171 (line in Coconut source)
            if _coconut_match_check_1:  #171 (line in Coconut source)
                s = _coconut_match_set_name_s  #171 (line in Coconut source)

                return _coconut_tail_call_of(ContentRaw)(s.lstrip())  #171 (line in Coconut source)

        if not _coconut_match_check_1:  #172 (line in Coconut source)
            if _coconut_match_args_len == 3:  #172 (line in Coconut source)
                if (_coconut_match_args[1] is False) and (_coconut_match_args[2] is True):  #172 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #172 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_8 is _coconut_match_temp_12 or _coconut.isinstance(_coconut_match_temp_12, ContentRaw if TYPE_CHECKING or _coconut_type(ContentRaw) is _coconut_type else _coconut_checkable(ContentRaw))):  #172 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, ContentRaw, 'ContentRaw', 1) if TYPE_CHECKING or _coconut_match_temp_8 is not _coconut_match_temp_12 else _coconut_match_temp_12  # type: _coconut_matched_fields  #172 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #172 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_13[0]  #172 (line in Coconut source)
                            if not _coconut_match_kwargs:  #172 (line in Coconut source)
                                _coconut_match_check_1 = True  #172 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #172 (line in Coconut source)
                            _coconut_match_check_1 = None  #172 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_12, ContentRaw, 'ContentRaw', 1, ())  #172 (line in Coconut source)
            if _coconut_match_check_1:  #172 (line in Coconut source)
                s = _coconut_match_set_name_s  #172 (line in Coconut source)

                return _coconut_tail_call_of(ContentRaw)(s.rstrip())  #172 (line in Coconut source)

        if not _coconut_match_check_1:  #173 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("content" not in _coconut_match_kwargs):  #173 (line in Coconut source)
                _coconut_match_set_name_content = _coconut_match_args[0]  #173 (line in Coconut source)
                if not _coconut_match_kwargs:  #173 (line in Coconut source)
                    _coconut_match_check_1 = True  #173 (line in Coconut source)
            if _coconut_match_check_1:  #173 (line in Coconut source)
                content = _coconut_match_set_name_content  #173 (line in Coconut source)

                return content  #173 (line in Coconut source)



        if not _coconut_match_check_1:  #168 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _stripped', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #168 (line in Coconut source)




@do  #176 (line in Coconut source)
@_coconut_lazy_annotated  #177 (line in Coconut source)
async def _selector() -> Parsec[_coconut.typing.Sequence[Contents]]:  #177 (line in Coconut source)
    first = await _contents("{,")  #178 (line in Coconut source)
    rest = await option([], (_coconut_op_U2a_U3e)(char(","), _selector()))  #179 (line in Coconut source)
    return pure([_trimmed(first), *rest])  #180 (line in Coconut source)



@lazy  #183 (line in Coconut source)
@do  #184 (line in Coconut source)
@_coconut_lazy_annotated  #185 (line in Coconut source)
async def _is_block() -> Parsec[bool]:  #185 (line in Coconut source)
    """Whether what's next is a block, rather than an attribute."""  #186 (line in Coconut source)
    await skipMany(noneOf("#@{};"))  #187 (line in Coconut source)
    return (  #188 (line in Coconut source)
        (_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(((_coconut_op_U2a_U3e)(((_coconut_op_U3c_U7c_U3e)((_coconut_op_U24_U3e)(parseHash, ()), ((_coconut_op_U24_U3e)(parseAt, ())))), _is_block)), ((_coconut_op_U24_U3e)(  #189 (line in Coconut source)
        char("{"), True))), ((_coconut_op_U24_U3e)(  #190 (line in Coconut source)
        oneOf(";}"), False))), ((_coconut_op_U2a_U3e)(  #191 (line in Coconut source)
        anyChar, _is_block))))  #192 (line in Coconut source)



@do  #196 (line in Coconut source)
@_coconut_lazy_annotated  #197 (line in Coconut source)
async def _mixin() -> Parsec[ContentMixin]:  #197 (line in Coconut source)
    await _spaces  #198 (line in Coconut source)
    found = await parseCaret  #199 (line in Coconut source)
    _coconut_case_match_to_0 = found  #200 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #201 (line in Coconut source)
    if TYPE_CHECKING:  #201 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #201 (line in Coconut source)
        _coconut_match_set_name_deref = _coconut.unmatched  #201 (line in Coconut source)
        deref = _coconut.unmatched  #201 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #201 (line in Coconut source)
        _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #201 (line in Coconut source)
        if _coconut_match_temp_14 is not None:  #201 (line in Coconut source)
            _coconut_match_set_name_deref = _coconut_match_temp_14[0]  #201 (line in Coconut source)
            _coconut_case_match_check_0 = True  #201 (line in Coconut source)
    if _coconut_case_match_check_0:  #201 (line in Coconut source)
        deref = _coconut_match_set_name_deref  #201 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #201 (line in Coconut source)
        await _spaces  #202 (line in Coconut source)
        await option(";", char(";"))  #203 (line in Coconut source)
        await _spaces  #204 (line in Coconut source)
        return pure(ContentMixin(deref))  #205 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #206 (line in Coconut source)
        if TYPE_CHECKING:  #206 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #206 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #206 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #206 (line in Coconut source)
            if _coconut_match_temp_15 is not None:  #206 (line in Coconut source)
                _coconut_case_match_check_0 = True  #206 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #206 (line in Coconut source)
            return parserFail("a mixin")  #207 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #200 (line in Coconut source)
        if TYPE_CHECKING:  #200 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #200 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #200 (line in Coconut source)
                _coconut.match_already_handled()  #200 (line in Coconut source)
            else:  #200 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #200 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #200 (line in Coconut source)
            assert not _coconut.isinstance(found, (_coconut.unhandled_data_type(Right, 1)[0] or Right, _coconut.unhandled_data_type(Left, 1)[0] or Left))  #200 (line in Coconut source)


@do  #210 (line in Coconut source)
@_coconut_lazy_annotated  #211 (line in Coconut source)
async def _attribute() -> Parsec[AttrUnresolved]:  #211 (line in Coconut source)
    key = await _contents(":")  #212 (line in Coconut source)
    await char(":")  #213 (line in Coconut source)
    await _spaces  #214 (line in Coconut source)
    value = await _contents(";}")  #215 (line in Coconut source)
    await option(";", char(";"))  #216 (line in Coconut source)
    await _spaces  #217 (line in Coconut source)
    return pure(AttrUnresolved(key, value))  #218 (line in Coconut source)



@_coconut_tco  #221 (line in Coconut source)
def _inside(order: Order) -> Parsec[T.Any]:  #221 (line in Coconut source)
    """An attribute, a mixin, or a block in another."""  #222 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3e_U3e_U3e_U3d))(lookAhead(_is_block),  #223 (line in Coconut source)
        (lambda is_block: (_coconut_op_U3c_U7c_U3e)(  #224 (line in Coconut source)
        try_(_mixin()), ((_coconut_op_U3c_U2a)(_block(order), _spaces) if is_block else _attribute()))))  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inside)  #221 (line in Coconut source)


@do  #229 (line in Coconut source)
@_coconut_lazy_annotated  #230 (line in Coconut source)
async def _block(order: Order) -> Parsec[BlockUnresolved]:  #230 (line in Coconut source)
    """parseBlock :: Order -> Parser (Block 'Unresolved)"""  #231 (line in Coconut source)
    selector = await _selector()  #232 (line in Coconut source)
    await char("{")  #233 (line in Coconut source)
    await _spaces  #234 (line in Coconut source)
    items = await manyTill(_inside(order), char("}"))  #235 (line in Coconut source)
    await _spaces  #236 (line in Coconut source)
    attrs = [item for item in items if not (isinstance)(item, BlockUnresolved)]  #237 (line in Coconut source)
    blocks = [item for item in items if (isinstance)(item, BlockUnresolved)]  #238 (line in Coconut source)
    return pure(  #239 (line in Coconut source)
        BlockUnresolved(  #240 (line in Coconut source)
            selector,  #241 (line in Coconut source)
            attrs  #242 (line in Coconut source)
            if order == Ordered()  #243 (line in Coconut source)
            else sorted(attrs, key=(_coconut_complex_partial(isinstance, {1: ContentMixin}, 2, ()))),  #244 (line in Coconut source)
            [_nested(block) for block in blocks]))  #245 (line in Coconut source)



if TYPE_CHECKING:  #250 (line in Coconut source)
    def _nested(block: BlockUnresolved) -> (_coconut.typing.Tuple[bool, BlockUnresolved]):  #250 (line in Coconut source)
        """detectAmp :: Block 'Unresolved -> (Bool, Block 'Unresolved)"""  #250 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, BlockUnresolved, 'BlockUnresolved', 3)  # type: _coconut_matched_fields  #253 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, ContentRaw, 'ContentRaw', 1)  # type: _coconut_matched_fields  #253 (line in Coconut source)
        if _coconut.isinstance(block, BlockUnresolved) and _coconut.bool():  #253 (line in Coconut source)
            s = _coconut_sentinel  #253 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(BlockUnresolved)(block))[0]  #253 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #253 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) >= 1  #253 (line in Coconut source)
            _coconut_case_item_3 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #253 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #253 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) >= 1  #253 (line in Coconut source)
            _coconut_case_item_4 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #253 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, ContentRaw)  #253 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(ContentRaw)(_coconut_case_item_4))[0]  #253 (line in Coconut source)
            rest = _coconut.list(_coconut_case_item_3)[1:]  #253 (line in Coconut source)
            others = _coconut.list(_coconut_case_item_2)[1:]  #253 (line in Coconut source)
            attrs = _coconut.data_fields_tuple(_coconut.fields_of(BlockUnresolved)(block))[1]  #253 (line in Coconut source)
            blocks = _coconut.data_fields_tuple(_coconut.fields_of(BlockUnresolved)(block))[2]  #253 (line in Coconut source)
            return (False, BlockUnresolved([[ContentRaw(s), *rest], *others], attrs, blocks))  #254 (line in Coconut source)
        return (True, block)  #255 (line in Coconut source)


else:  #250 (line in Coconut source)
    @_coconut_match_params('0 block', {"block": 'BlockUnresolved', "return": '(_coconut.typing.Tuple[bool, BlockUnresolved])'})  #250 (line in Coconut source)
    def _nested(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #250 (line in Coconut source)
        """detectAmp :: Block 'Unresolved -> (Bool, Block 'Unresolved)"""  #250 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #250 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #250 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #250 (line in Coconut source)
        if not _coconut_match_check_2:  #253 (line in Coconut source)
            if _coconut_match_args_len == 1:  #253 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #253 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, BlockUnresolved if TYPE_CHECKING or _coconut_type(BlockUnresolved) is _coconut_type else _coconut_checkable(BlockUnresolved)):  #253 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, BlockUnresolved, 'BlockUnresolved', 3)  # type: _coconut_matched_fields  #253 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #253 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17[0]  #253 (line in Coconut source)
                        _coconut_match_set_name_attrs = _coconut_match_temp_17[1]  #253 (line in Coconut source)
                        _coconut_match_set_name_blocks = _coconut_match_temp_17[2]  #253 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_18) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_18, "ndim", 1) != 0)):  #253 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut.list(_coconut_match_temp_18) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_18) is not _coconut.list else _coconut_match_temp_18  #253 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_19) >= 1:  #253 (line in Coconut source)
                                _coconut_match_temp_20 = _coconut_match_temp_19[0]  #253 (line in Coconut source)
                                if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_20) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0)):  #253 (line in Coconut source)
                                    _coconut_match_temp_21 = _coconut.list(_coconut_match_temp_20) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_20) is not _coconut.list else _coconut_match_temp_20  #253 (line in Coconut source)
                                    _coconut_match_temp_22 = _coconut_match_temp_19[1:]  #253 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_21) >= 1:  #253 (line in Coconut source)
                                        _coconut_match_temp_23 = _coconut_match_temp_21[0]  #253 (line in Coconut source)
                                        _coconut_match_set_name_others = _coconut_match_temp_22  #253 (line in Coconut source)
                                        if _coconut.isinstance(_coconut_match_temp_23, ContentRaw if TYPE_CHECKING or _coconut_type(ContentRaw) is _coconut_type else _coconut_checkable(ContentRaw)):  #253 (line in Coconut source)
                                            _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, ContentRaw, 'ContentRaw', 1)  # type: _coconut_matched_fields  #253 (line in Coconut source)
                                            _coconut_match_temp_25 = _coconut_match_temp_21[1:]  #253 (line in Coconut source)
                                            if _coconut_match_temp_24 is not None:  #253 (line in Coconut source)
                                                _coconut_match_temp_26 = _coconut_match_temp_24[0]  #253 (line in Coconut source)
                                                _coconut_match_set_name_rest = _coconut_match_temp_25  #253 (line in Coconut source)
                                                if (_coconut.isinstance(_coconut_match_temp_26, _coconut.str)) and (_coconut.len(_coconut_match_temp_26) >= 1) and (_coconut_match_temp_26.startswith("&")):  #253 (line in Coconut source)
                                                    _coconut_match_temp_27 = _coconut_match_temp_26[1:]  #253 (line in Coconut source)
                                                    _coconut_match_set_name_s = _coconut_match_temp_27  #253 (line in Coconut source)
                                                    if not _coconut_match_kwargs:  #253 (line in Coconut source)
                                                        _coconut_match_check_2 = True  #253 (line in Coconut source)
                                            elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #253 (line in Coconut source)
                                                _coconut_match_check_2 = None  #253 (line in Coconut source)
                                                _coconut_match_left_out_2 = (_coconut_match_temp_23, ContentRaw, 'ContentRaw', 1, ())  #253 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #253 (line in Coconut source)
                        _coconut_match_check_2 = None  #253 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_16, BlockUnresolved, 'BlockUnresolved', 3, ())  #253 (line in Coconut source)
            if _coconut_match_check_2:  #253 (line in Coconut source)
                s = _coconut_match_set_name_s  #253 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #253 (line in Coconut source)
                others = _coconut_match_set_name_others  #253 (line in Coconut source)
                attrs = _coconut_match_set_name_attrs  #253 (line in Coconut source)
                blocks = _coconut_match_set_name_blocks  #253 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types))):  #253 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(BlockUnresolved([[ContentRaw("&" + s), *rest], *others], attrs, blocks))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #253 (line in Coconut source)

                return (False, BlockUnresolved([[ContentRaw(s), *rest], *others], attrs, blocks))  #254 (line in Coconut source)

        if not _coconut_match_check_2:  #255 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("block" in _coconut_match_kwargs)):  #255 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("block")  #255 (line in Coconut source)
                _coconut_match_set_name_block = _coconut_match_temp_28  #255 (line in Coconut source)
                if not _coconut_match_kwargs:  #255 (line in Coconut source)
                    _coconut_match_check_2 = True  #255 (line in Coconut source)
            if _coconut_match_check_2:  #255 (line in Coconut source)
                block = _coconut_match_set_name_block  #255 (line in Coconut source)

                return (True, block)  #255 (line in Coconut source)



        if not _coconut_match_check_2:  #250 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _nested', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #250 (line in Coconut source)




@_coconut_tco  #258 (line in Coconut source)
def _blocks(order: Order) -> Parsec[_coconut.typing.Sequence[BlockUnresolved]]:  #258 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2a_U3e))(_spaces, manyTill(_block(order), char("}")))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_blocks)  #258 (line in Coconut source)


@do  #262 (line in Coconut source)
@_coconut_lazy_annotated  #263 (line in Coconut source)
async def _at_block(name: str, order: Order) -> Parsec[TopLevelUnresolved]:  #263 (line in Coconut source)
    await _keyword(f"@{name} ")  #264 (line in Coconut source)
    selector = await _contents("{")  #265 (line in Coconut source)
    await char("{")  #266 (line in Coconut source)
    blocks = await _blocks(order)  #267 (line in Coconut source)
    return pure(TopAtBlock(name, selector, blocks))  #268 (line in Coconut source)



@do  #271 (line in Coconut source)
@_coconut_lazy_annotated  #272 (line in Coconut source)
async def _declaration(name: str) -> Parsec[TopLevelUnresolved]:  #272 (line in Coconut source)
    await _keyword(f"@{name} ")  #273 (line in Coconut source)
    text = await _contents(";")  #274 (line in Coconut source)
    await char(";")  #275 (line in Coconut source)
    return pure(TopAtDecl(name, text))  #276 (line in Coconut source)



@do  #279 (line in Coconut source)
@_coconut_lazy_annotated  #280 (line in Coconut source)
async def _keyframes_start() -> Parsec[(_coconut.typing.Tuple[str, Contents])]:  #280 (line in Coconut source)
    await char("@")  #281 (line in Coconut source)
    name = "".join(await many1(noneOf(" \t")))  #282 (line in Coconut source)
    await many1(oneOf(" \t"))  #283 (line in Coconut source)
    if not name.endswith("keyframes"):  #284 (line in Coconut source)
        await parserFail("only accepting keyframes")  #285 (line in Coconut source)
    selector = await _contents("{")  #286 (line in Coconut source)
    await char("{")  #287 (line in Coconut source)
    return pure((name, selector))  #288 (line in Coconut source)



@do  #291 (line in Coconut source)
@_coconut_lazy_annotated  #292 (line in Coconut source)
async def _keyframes(order: Order) -> Parsec[TopLevelUnresolved]:  #292 (line in Coconut source)
    name, selector = await try_(_keyframes_start())  #293 (line in Coconut source)
    blocks = await _blocks(order)  #294 (line in Coconut source)
    return pure(TopAtBlock(name, selector, blocks))  #295 (line in Coconut source)



@do  #298 (line in Coconut source)
@_coconut_lazy_annotated  #299 (line in Coconut source)
async def _variable() -> Parsec[TopLevelUnresolved]:  #299 (line in Coconut source)
    await char("@")  #300 (line in Coconut source)
    block = await option("", (_coconut_op_U3c_U7c_U3e)(try_(string("page ")), try_(string("font-face "))))  #301 (line in Coconut source)
    if block:  #302 (line in Coconut source)
        await parserFail("page is not a variable")  #303 (line in Coconut source)
    name = "".join(await many1(noneOf(":")))  #304 (line in Coconut source)
    await char(":")  #305 (line in Coconut source)
    value = "".join(await many1(noneOf(";")))  #306 (line in Coconut source)
    await char(";")  #307 (line in Coconut source)
    return pure(TopVar(name.strip(), value.strip()))  #308 (line in Coconut source)



@_coconut_tco  #311 (line in Coconut source)
def parseTopLevels(order: Order) -> Parsec[_coconut.typing.Sequence[TopLevelUnresolved]]:  #311 (line in Coconut source)
    """
    parseTopLevels :: Order -> Parser [TopLevel 'Unresolved]
    """  #314 (line in Coconut source)
    _coconut_where_ignored_0 = many((_coconut_op_U3c_U7c_U3e)(_space, ((_coconut_op_U24_U3e)((_coconut_op_U3c_U7c_U3e)(try_(string("<!--")), try_(string("-->"))), ()))))  #316 (line in Coconut source)
    _coconut_where_item_0 = choice([  #317 (line in Coconut source)
            _declaration("charset"),  #319 (line in Coconut source)
            _at_block("media", order),  #320 (line in Coconut source)
            _declaration("import"),  #321 (line in Coconut source)
            _at_block("supports", order),  #322 (line in Coconut source)
            _keyframes(order),  #323 (line in Coconut source)
            try_(_variable()),  #324 (line in Coconut source)
            _block(order).__fmap__(TopBlock)])  #325 (line in Coconut source)


    # Templates:


    return _coconut_tail_call_of((_coconut_op_U2a_U3e))(_coconut_where_ignored_0, many((_coconut_op_U3c_U2a)(_coconut_where_item_0, _coconut_where_ignored_0)))  #315 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTopLevels)  #311 (line in Coconut source)


@memoize(maxsize=256)  #333 (line in Coconut source)
@_coconut_tco  #334 (line in Coconut source)
@_coconut_lazy_annotated  #334 (line in Coconut source)
def _parsed(order: Order, s: str) -> Either[ParseError, _coconut.typing.Sequence[TopLevelUnresolved]]:  #334 (line in Coconut source)
    return _coconut_tail_call_of(parse)(parseTopLevels(order), s, s)  #335 (line in Coconut source)



@_coconut_tco  #338 (line in Coconut source)
def _top_levels(order: Order, s: str) -> _coconut.typing.Sequence[TopLevelUnresolved]:  #338 (line in Coconut source)
    _coconut_case_match_to_1 = _parsed(order, s)  #339 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #340 (line in Coconut source)
    if TYPE_CHECKING:  #340 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #340 (line in Coconut source)
        _coconut_match_set_name_items = _coconut.unmatched  #340 (line in Coconut source)
        items = _coconut.unmatched  #340 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #340 (line in Coconut source)
        _coconut_match_temp_29 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #340 (line in Coconut source)
        if _coconut_match_temp_29 is not None:  #340 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_match_temp_29[0]  #340 (line in Coconut source)
            _coconut_case_match_check_1 = True  #340 (line in Coconut source)
    if _coconut_case_match_check_1:  #340 (line in Coconut source)
        items = _coconut_match_set_name_items  #340 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #340 (line in Coconut source)
        return items  #340 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #341 (line in Coconut source)
        if TYPE_CHECKING:  #341 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #341 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #341 (line in Coconut source)
            err = _coconut.unmatched  #341 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #341 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #341 (line in Coconut source)
            if _coconut_match_temp_30 is not None:  #341 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_30[0]  #341 (line in Coconut source)
                _coconut_case_match_check_1 = True  #341 (line in Coconut source)
        if _coconut_case_match_check_1:  #341 (line in Coconut source)
            err = _coconut_match_set_name_err  #341 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #341 (line in Coconut source)
            return _coconut_tail_call_of(error)(str(err))  #341 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #339 (line in Coconut source)
        if TYPE_CHECKING:  #339 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #339 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #339 (line in Coconut source)
                _coconut.match_already_handled()  #339 (line in Coconut source)
            else:  #339 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #339 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #339 (line in Coconut source)

    raise _coconut_MatchError('match _parsed(order, s):', _coconut_case_match_to_1)  #339 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_top_levels)  #338 (line in Coconut source)


def css_from_string(  #344 (line in Coconut source)
    order: Order,  #345 (line in Coconut source)
    s: str,  #346 (line in Coconut source)
    scopes: T.Tuple[Scope, ...],  #347 (line in Coconut source)
    names: Scope  #348 (line in Coconut source)
    ) -> CssUrl[T.Any]:  #349 (line in Coconut source)
    """luciusFromString :: Order -> String -> Q Exp"""  #350 (line in Coconut source)
    _coconut_where_items_0 = _top_levels(order, s)  #352 (line in Coconut source)
    _coconut_where_scope_0 = make_scope(scopes, names)  #353 (line in Coconut source)


    return lambda render: CssNoWhitespace(run_top_levels(render, _coconut_where_scope_0, _coconut_where_items_0))  #351 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(css_from_string)  #344 (line in Coconut source)


def css_reloading(  #356 (line in Coconut source)
    order: Order,  #357 (line in Coconut source)
    convert: _coconut.typing.Callable[[str], str],  #358 (line in Coconut source)
    path: str,  #359 (line in Coconut source)
    scopes: T.Tuple[Scope, ...],  #360 (line in Coconut source)
    names: Scope  #361 (line in Coconut source)
    ) -> CssUrl[T.Any]:  #362 (line in Coconut source)
    """cssFileDebug, which reads the file each time, and keeps the whitespace"""  #363 (line in Coconut source)
    _coconut_where_scope_1 = make_scope(scopes, names)  #367 (line in Coconut source)


    return lambda render: CssWhitespace(  #364 (line in Coconut source)
        run_top_levels(render, _coconut_where_scope_1, _top_levels(order, convert(read_template(path)))))  #365 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(css_reloading)  #356 (line in Coconut source)


@memoize(maxsize=256)  #370 (line in Coconut source)
@_coconut_tco  #371 (line in Coconut source)
@_coconut_lazy_annotated  #371 (line in Coconut source)
def _parsed_mixin(order: Order, s: str) -> Either[ParseError, BlockUnresolved]:  #371 (line in Coconut source)
    return _coconut_tail_call_of(parse)(_block(order), s, "mixin{" + s + "}")  #372 (line in Coconut source)



@_coconut_tco  #375 (line in Coconut source)
def mixin_from_string(  #375 (line in Coconut source)
    order: Order,  #376 (line in Coconut source)
    s: str,  #377 (line in Coconut source)
    scopes: T.Tuple[Scope, ...],  #378 (line in Coconut source)
    names: Scope  #379 (line in Coconut source)
    ) -> Mixin:  #380 (line in Coconut source)
    """luciusMixinFromString :: Order -> String -> Q Exp"""  #381 (line in Coconut source)
    _coconut_case_match_to_2 = _parsed_mixin(order, s)  #382 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #383 (line in Coconut source)
    if TYPE_CHECKING:  #383 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #383 (line in Coconut source)
        _coconut_match_set_name_block = _coconut.unmatched  #383 (line in Coconut source)
        block = _coconut.unmatched  #383 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #383 (line in Coconut source)
        _coconut_match_temp_31 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #383 (line in Coconut source)
        if _coconut_match_temp_31 is not None:  #383 (line in Coconut source)
            _coconut_match_set_name_block = _coconut_match_temp_31[0]  #383 (line in Coconut source)
            _coconut_case_match_check_2 = True  #383 (line in Coconut source)
    if _coconut_case_match_check_2:  #383 (line in Coconut source)
        block = _coconut_match_set_name_block  #383 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #383 (line in Coconut source)
        return _coconut_tail_call_of(run_mixin)(make_scope(scopes, names), block)  #383 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #384 (line in Coconut source)
        if TYPE_CHECKING:  #384 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #384 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #384 (line in Coconut source)
            err = _coconut.unmatched  #384 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #384 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #384 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #384 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_32[0]  #384 (line in Coconut source)
                _coconut_case_match_check_2 = True  #384 (line in Coconut source)
        if _coconut_case_match_check_2:  #384 (line in Coconut source)
            err = _coconut_match_set_name_err  #384 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #384 (line in Coconut source)
            return _coconut_tail_call_of(error)(str(err))  #384 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #382 (line in Coconut source)
        if TYPE_CHECKING:  #382 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #382 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #382 (line in Coconut source)
                _coconut.match_already_handled()  #382 (line in Coconut source)
            else:  #382 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #382 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #382 (line in Coconut source)

    raise _coconut_MatchError('match _parsed_mixin(order, s):', _coconut_case_match_to_2)  #382 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mixin_from_string)  #375 (line in Coconut source)


@_coconut_tco  #387 (line in Coconut source)
def css_used(order: Order, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Deref, VarType])]:  #387 (line in Coconut source)
    return _coconut_tail_call_of(used_identifiers)(_top_levels(order, s))  #388 (line in Coconut source)


# Templates that only get their names when they're rendered:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(css_used)  #387 (line in Coconut source)


class _coconut_union_RTValue(_coconut.union_base):  #394 (line in Coconut source)
    """
    data RTValue = RTVRaw Text | RTVMixin Mixin
    """  #397 (line in Coconut source)
    __slots__ = ()  #394 (line in Coconut source)
    if TYPE_CHECKING:  #394 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[RTVRaw], _coconut.typing.Type[RTVMixin]], ...]]'  #394 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RTValue]]'  #394 (line in Coconut source)
    else:  #394 (line in Coconut source)
        _coconut_union_variants = ('RTVRaw', 'RTVMixin')  #394 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RTValue = _coconut.class_named(_coconut_py_str('RTValue'))(_coconut_union_RTValue)  #394 (line in Coconut source)
class RTVRaw(_coconut_union_RTValue, _coconut.NamedTuple("RTVRaw", [("text", 'str')]), _coconut.union_variant):  #398 (line in Coconut source)
    __slots__ = ()  #398 (line in Coconut source)
    _coconut_is_data = True  #398 (line in Coconut source)
    __match_args__ = ('text',)  #398 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #398 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #398 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #398 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #398 (line in Coconut source)
    def __eq__(self, other):  #398 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #398 (line in Coconut source)
    def __hash__(self):  #398 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #398 (line in Coconut source)
    if not TYPE_CHECKING:  #398 (line in Coconut source)
        text: str  #398 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #398 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #398 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #398 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #398 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #398 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #398 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #398 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #398 (line in Coconut source)
class RTVMixin(_coconut_union_RTValue, _coconut.NamedTuple("RTVMixin", [("mixin", 'Mixin')]), _coconut.union_variant):  #399 (line in Coconut source)
    __slots__ = ()  #399 (line in Coconut source)
    _coconut_is_data = True  #399 (line in Coconut source)
    __match_args__ = ('mixin',)  #399 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #399 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #399 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #399 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #399 (line in Coconut source)
    def __eq__(self, other):  #399 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #399 (line in Coconut source)
    def __hash__(self):  #399 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #399 (line in Coconut source)
    if not TYPE_CHECKING:  #399 (line in Coconut source)
        mixin: Mixin  #399 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #399 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #399 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #399 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #399 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #399 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mixin,) = _coconut.data_field_getters(1)  #399 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #399 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mixin',))  #399 (line in Coconut source)


if TYPE_CHECKING:  #394 (line in Coconut source)
    RTValue: _coconut.typing.TypeAlias = RTVRaw | RTVMixin  #394 (line in Coconut source)
else:  #394 (line in Coconut source)
    _coconut_union_RTValue.__union_variants__ = (RTVRaw, RTVMixin)  #394 (line in Coconut source)
    _coconut_union_RTValue.__union__ = _coconut_union_RTValue  #394 (line in Coconut source)
    RTValue = _coconut_union_RTValue  #394 (line in Coconut source)

if TYPE_CHECKING:  #402 (line in Coconut source)
    RTNames = _coconut.TypeAliasType("RTNames", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, RTValue])]')  # type: _coconut.typing.TypeAlias  #402 (line in Coconut source)
else:  #402 (line in Coconut source)
    RTNames = _coconut_type_alias('RTNames', '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, RTValue])]', _coconut.globals())  #402 (line in Coconut source)



@_coconut_tco  #405 (line in Coconut source)
def css_runtime(  #405 (line in Coconut source)
    order: Order,  #406 (line in Coconut source)
    s: str  #407 (line in Coconut source)
    ) -> Either[str, _coconut.typing.Callable[[RTNames], Either[str, _coconut.typing.Sequence[TopLevelResolved]]]]:  #408 (line in Coconut source)
    """luciusRTInternal"""  #409 (line in Coconut source)
    _coconut_case_match_to_3 = _parsed(order, s)  #410 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #411 (line in Coconut source)
    if TYPE_CHECKING:  #411 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #411 (line in Coconut source)
        _coconut_match_set_name_items = _coconut.unmatched  #411 (line in Coconut source)
        items = _coconut.unmatched  #411 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #411 (line in Coconut source)
        _coconut_match_temp_33 = _coconut_match_fields(_coconut_case_match_to_3, Right, 'Right', 1)  # type: _coconut_matched_fields  #411 (line in Coconut source)
        if _coconut_match_temp_33 is not None:  #411 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_match_temp_33[0]  #411 (line in Coconut source)
            _coconut_case_match_check_3 = True  #411 (line in Coconut source)
    if _coconut_case_match_check_3:  #411 (line in Coconut source)
        items = _coconut_match_set_name_items  #411 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #411 (line in Coconut source)
        return _coconut_tail_call_of(Right)(lambda names: _run_with(names, items))  #411 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #412 (line in Coconut source)
        if TYPE_CHECKING:  #412 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #412 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #412 (line in Coconut source)
            err = _coconut.unmatched  #412 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #412 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_match_fields(_coconut_case_match_to_3, Left, 'Left', 1)  # type: _coconut_matched_fields  #412 (line in Coconut source)
            if _coconut_match_temp_34 is not None:  #412 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_34[0]  #412 (line in Coconut source)
                _coconut_case_match_check_3 = True  #412 (line in Coconut source)
        if _coconut_case_match_check_3:  #412 (line in Coconut source)
            err = _coconut_match_set_name_err  #412 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #412 (line in Coconut source)
            return _coconut_tail_call_of(Left)(str(err))  #412 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #410 (line in Coconut source)
        if TYPE_CHECKING:  #410 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #410 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #410 (line in Coconut source)
                _coconut.match_already_handled()  #410 (line in Coconut source)
            else:  #410 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #410 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #410 (line in Coconut source)

    raise _coconut_MatchError('match _parsed(order, s):', _coconut_case_match_to_3)  #410 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(css_runtime)  #405 (line in Coconut source)


@_coconut_tco  #415 (line in Coconut source)
def _run_with(  #415 (line in Coconut source)
    names: RTNames,  #416 (line in Coconut source)
    items: _coconut.typing.Sequence[TopLevelUnresolved]  #417 (line in Coconut source)
    ) -> Either[str, _coconut.typing.Sequence[TopLevelResolved]]:  #418 (line in Coconut source)
    try:  #419 (line in Coconut source)
        return Right(  #420 (line in Coconut source)
            run_top_levels(no_urls, {name: value[0] for name, value in names}, items))  #421 (line in Coconut source)
    except ErrorCall as err:  #423 (line in Coconut source)
        return _coconut_tail_call_of(Left)(str(err))  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_with)  #415 (line in Coconut source)


@_coconut_tco  #427 (line in Coconut source)
def css_runtime_rendered(  #427 (line in Coconut source)
    order: Order,  #428 (line in Coconut source)
    s: str,  #429 (line in Coconut source)
    minify: bool,  #430 (line in Coconut source)
    names: RTNames  #431 (line in Coconut source)
    ) -> Either[str, str]:  #432 (line in Coconut source)
    """luciusRTMixinWithOrder"""  #433 (line in Coconut source)
    return _coconut_tail_call_of(css_runtime(order, s)  #434 (line in Coconut source)
        .__bind__(lambda run: run(names))  #436 (line in Coconut source)
        .__fmap__(CssNoWhitespace if minify else CssWhitespace)  #437 (line in Coconut source)
        .__fmap__)(renderCss)  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(css_runtime_rendered)  #427 (line in Coconut source)


@_coconut_tco  #442 (line in Coconut source)
def i2b_mixin(s: str) -> str:  #442 (line in Coconut source)
    """i2bMixin :: String -> String"""  #443 (line in Coconut source)
    return _coconut_tail_call_of(i2b("mixin\n" + "".join([f"    {line}\n" for line in s.splitlines()]))  #444 (line in Coconut source)
        .strip()  #446 (line in Coconut source)
        .removeprefix("mixin {")  #447 (line in Coconut source)
        .removesuffix)("}")  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(i2b_mixin)  #442 (line in Coconut source)


__all__ = [  #452 (line in Coconut source)
    "Order",  #453 (line in Coconut source)
    "Ordered",  #454 (line in Coconut source)
    "Unordered",  #455 (line in Coconut source)
    "parseTopLevels",  #456 (line in Coconut source)
    "RTValue",  #457 (line in Coconut source)
    "RTVRaw",  #458 (line in Coconut source)
    "RTVMixin"]  #459 (line in Coconut source)
