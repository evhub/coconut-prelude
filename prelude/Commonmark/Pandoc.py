#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x39c77588

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Commonmark/Pandoc.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Commonmark.Pandoc: Markdown to Pandoc's documents (the commonmark-pandoc
package). Parse to Cm, rather than Html:
    from prelude import Left, Right
    from prelude.Commonmark import commonmark
    from prelude.Commonmark.Pandoc import Cm
    from prelude.Text.Pandoc.Builder import doc, encodePandoc
    match commonmark(Cm, "a.md", "Hi *there*"):
        case Right(found):
            print(encodePandoc(doc(found.unCm)))
        case Left(err):
            print(err)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.base.classes import mappend  #17 (line in Coconut source)
from prelude.base.classes import mempty  #17 (line in Coconut source)
from prelude.base.types import maybe  #18 (line in Coconut source)
from prelude.Commonmark.Entity import lookupEntity  #19 (line in Coconut source)
from prelude.Commonmark.Extensions.Alerts import alertName  #20 (line in Coconut source)
from prelude.Commonmark.Extensions.Alerts import AlertType  #20 (line in Coconut source)
from prelude.Commonmark.Extensions.PipeTable import CenterAlignedCol  #21 (line in Coconut source)
from prelude.Commonmark.Extensions.PipeTable import ColAlignment  #21 (line in Coconut source)
from prelude.Commonmark.Extensions.PipeTable import DefaultAlignedCol  #21 (line in Coconut source)
from prelude.Commonmark.Extensions.PipeTable import LeftAlignedCol  #21 (line in Coconut source)
from prelude.Commonmark.Extensions.PipeTable import RightAlignedCol  #21 (line in Coconut source)
from prelude.Commonmark.Types import Attribute  #28 (line in Coconut source)
from prelude.Commonmark.Types import Attributes  #28 (line in Coconut source)
from prelude.Commonmark.Types import ListSpacing  #28 (line in Coconut source)
from prelude.Commonmark.Types import ListType  #28 (line in Coconut source)
from prelude.Commonmark.Types import prettyRange  #28 (line in Coconut source)
from prelude.Commonmark.Types import SourceRange  #28 (line in Coconut source)
from prelude.Commonmark.Types import TightList  #28 (line in Coconut source)
import prelude.Commonmark.Types as _C  #37 (line in Coconut source)
import prelude.Text.Pandoc.Builder as _B  #38 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Text.Pandoc.Builder")  # NOQA (this makes all of it)  #39 (line in Coconut source)
from prelude.Text.Pandoc.Builder import *  # NOQA (this makes all of it)  #39 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (this makes all of it)  #39 (line in Coconut source)
from prelude.Text.Pandoc.Walk import query  #40 (line in Coconut source)
from prelude.Text.Pandoc.Walk import walk  #40 (line in Coconut source)


_list_styles: T.Dict[T.Any, ListNumberStyle] = {  #43 (line in Coconut source)
    _C.Decimal(): Decimal(),  #44 (line in Coconut source)
    _C.UpperAlpha(): UpperAlpha(),  #45 (line in Coconut source)
    _C.LowerAlpha(): LowerAlpha(),  #46 (line in Coconut source)
    _C.UpperRoman(): UpperRoman(),  #47 (line in Coconut source)
    _C.LowerRoman(): LowerRoman()}  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)

_list_delimiters: T.Dict[T.Any, ListNumberDelim] = {  #51 (line in Coconut source)
    _C.Period(): Period(), _C.OneParen(): OneParen(), _C.TwoParens(): TwoParens()}  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)

_alignments: T.Dict[ColAlignment, Alignment] = {  #55 (line in Coconut source)
    LeftAlignedCol(): AlignLeft(),  #56 (line in Coconut source)
    CenterAlignedCol(): AlignCenter(),  #57 (line in Coconut source)
    RightAlignedCol(): AlignRight(),  #58 (line in Coconut source)
    DefaultAlignedCol(): AlignDefault()}  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)


class Cm():  #63 (line in Coconut source)
    """
    newtype Cm b a = Cm { unCm :: a }
    -- the Inlines or Blocks of (part of) a document. Parsing to RangedCm
    --  instead also gives where each thing is in the source, as attributes
    --  (Haskell has Cm () a and Cm SourceRange a)
    """  #69 (line in Coconut source)

    def __init__(self, unCm: T.Any) -> None:  #71 (line in Coconut source)
        self.unCm: T.Any = unCm  # NOQA (this is where it's defined)  #72 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #74 (line in Coconut source)
        return (type(self) is type(other) and self.unCm == other.unCm)  #75 (line in Coconut source)


    @_coconut_tco  #78 (line in Coconut source)
    def __hash__(self) -> int:  #78 (line in Coconut source)
        return _coconut_tail_call_of(hash)(repr(self))  #78 (line in Coconut source)


    def __repr__(self) -> str:  #80 (line in Coconut source)
        return f"{type(self).__name__}({self.unCm!r})"  #80 (line in Coconut source)


    @_coconut_tco  #82 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #82 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(func(self.unCm))  #82 (line in Coconut source)


    @_coconut_tco  #84 (line in Coconut source)
    def __mappend__(self, other: Cm) -> T.Any:  #84 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(mappend(self.unCm, other.unCm))  #85 (line in Coconut source)


    @classmethod  #87 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    def __mempty__(cls) -> T.Any:  #88 (line in Coconut source)
        return _coconut_tail_call_of(cls)(mempty)  #88 (line in Coconut source)


    @_coconut_tco  #90 (line in Coconut source)
    def __toPlainText__(self) -> str:  #90 (line in Coconut source)
        return _coconut_tail_call_of(_plain_text)(toList(self.unCm))  #90 (line in Coconut source)


    @_coconut_tco  #92 (line in Coconut source)
    def __addAttributes__(self, attributes: Attributes) -> T.Any:  #92 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(_coconut_partial(_add_attributes, attributes))  #93 (line in Coconut source)

    # IsInline:


    @classmethod  #97 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    def __lineBreak__(cls) -> T.Any:  #98 (line in Coconut source)
        return _coconut_tail_call_of(cls)(_B.linebreak)  #98 (line in Coconut source)


    @classmethod  #100 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    def __softBreak__(cls) -> T.Any:  #101 (line in Coconut source)
        return _coconut_tail_call_of(cls)(_B.softbreak)  #101 (line in Coconut source)


    @classmethod  #103 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    def __inlineText__(cls, text: str) -> T.Any:  #104 (line in Coconut source)
        return _coconut_tail_call_of(cls)(_B.text(text))  #104 (line in Coconut source)


    @classmethod  #106 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    def __escapedChar__(cls, char: str) -> T.Any:  #107 (line in Coconut source)
        return _coconut_tail_call_of(cls)(_B.str_(char))  #107 (line in Coconut source)


    @classmethod  #109 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    def __entity__(cls, text: str) -> T.Any:  #110 (line in Coconut source)
        return _coconut_tail_call_of(cls)(_B.text(maybe(text, ident, lookupEntity(text[1:]))))  #111 (line in Coconut source)


    @classmethod  #113 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    def __code__(cls, text: str) -> T.Any:  #114 (line in Coconut source)
        return _coconut_tail_call_of(cls)(_B.code(text))  #114 (line in Coconut source)


    @classmethod  #116 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    def __rawInline__(cls, form: _C.Format, text: str) -> T.Any:  #117 (line in Coconut source)
        return _coconut_tail_call_of(cls)(_B.rawInline(form.name, text))  #118 (line in Coconut source)


    @_coconut_tco  #120 (line in Coconut source)
    def __emph__(self) -> T.Any:  #120 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(_B.emph)  #120 (line in Coconut source)


    @_coconut_tco  #122 (line in Coconut source)
    def __strong__(self) -> T.Any:  #122 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(_B.strong)  #122 (line in Coconut source)


    @_coconut_tco  #124 (line in Coconut source)
    def __link__(self, target: str, title: str) -> T.Any:  #124 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(_coconut_partial(_B.link, target, title))  #125 (line in Coconut source)


    @_coconut_tco  #127 (line in Coconut source)
    def __image__(self, source: str, title: str) -> T.Any:  #127 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(_coconut_partial(_B.image, source, title))  #128 (line in Coconut source)

    # IsBlock:


    @classmethod  #132 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    def __paragraph__(cls, inlines: Cm) -> T.Any:  #133 (line in Coconut source)
        return _coconut_tail_call_of(cls)(_B.para(inlines.unCm))  #133 (line in Coconut source)


    @classmethod  #135 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    def __plain__(cls, inlines: Cm) -> T.Any:  #136 (line in Coconut source)
        return _coconut_tail_call_of(cls)(_B.plain(inlines.unCm))  #136 (line in Coconut source)


    @classmethod  #138 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    def __thematicBreak__(cls) -> T.Any:  #139 (line in Coconut source)
        return _coconut_tail_call_of(cls)(_B.horizontalRule)  #139 (line in Coconut source)


    @_coconut_tco  #141 (line in Coconut source)
    def __blockQuote__(self) -> T.Any:  #141 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(_B.blockQuote)  #141 (line in Coconut source)


    @classmethod  #143 (line in Coconut source)
    @_coconut_tco  #144 (line in Coconut source)
    def __codeBlock__(cls, info: str, text: str) -> T.Any:  #144 (line in Coconut source)
        _coconut_where_lang_0 = info.split()[:1] if info[:1].strip() else []  #146 (line in Coconut source)

        return _coconut_tail_call_of(cls)(_B.codeBlockWith(("", _coconut_where_lang_0, []), text.removesuffix("\n")))  #145 (line in Coconut source)


    @classmethod  #148 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    def __heading__(cls, level: int, inlines: Cm) -> T.Any:  #149 (line in Coconut source)
        return _coconut_tail_call_of(cls)(_B.header(level, inlines.unCm))  #150 (line in Coconut source)


    @classmethod  #152 (line in Coconut source)
    @_coconut_tco  #153 (line in Coconut source)
    def __rawBlock__(cls, form: _C.Format, text: str) -> T.Any:  #153 (line in Coconut source)
        return _coconut_tail_call_of(cls)(_B.rawBlock(form.name, text))  #154 (line in Coconut source)


    @classmethod  #156 (line in Coconut source)
    @_coconut_tco  #157 (line in Coconut source)
    def __referenceLinkDefinition__(cls, _name: str, _target: (_coconut.typing.Tuple[str, str])) -> T.Any:  #157 (line in Coconut source)
        return _coconut_tail_call_of(cls)(mempty)  #158 (line in Coconut source)


    @classmethod  #160 (line in Coconut source)
    @_coconut_tco  #161 (line in Coconut source)
    def __listOf__(  #161 (line in Coconut source)
        cls,  #162 (line in Coconut source)
        listType: ListType,  #163 (line in Coconut source)
        spacing: ListSpacing,  #164 (line in Coconut source)
        items: T.List[Cm]  #165 (line in Coconut source)
        ) -> T.Any:  #166 (line in Coconut source)
        return _coconut_tail_call_of(cls)(_list_of(listType, [_spaced(spacing, item.unCm) for item in items]))  #167 (line in Coconut source)

    # Extensions:


    @classmethod  #171 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    def __inlineMath__(cls, text: str) -> T.Any:  #172 (line in Coconut source)
        return _coconut_tail_call_of(cls)(_B.math(text))  #172 (line in Coconut source)


    @classmethod  #174 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    def __displayMath__(cls, text: str) -> T.Any:  #175 (line in Coconut source)
        return _coconut_tail_call_of(cls)(_B.displayMath(text))  #175 (line in Coconut source)


    @_coconut_tco  #177 (line in Coconut source)
    def __singleQuoted__(self) -> T.Any:  #177 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(_B.singleQuoted)  #177 (line in Coconut source)


    @_coconut_tco  #179 (line in Coconut source)
    def __doubleQuoted__(self) -> T.Any:  #179 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(_B.doubleQuoted)  #179 (line in Coconut source)


    @classmethod  #181 (line in Coconut source)
    @_coconut_tco  #182 (line in Coconut source)
    def __emoji__(cls, name: str, text: str) -> T.Any:  #182 (line in Coconut source)
        return _coconut_tail_call_of(cls)(_B.spanWith(("", ["emoji",], [("data-emoji", name),]), text))  #183 (line in Coconut source)


    @_coconut_tco  #185 (line in Coconut source)
    def __wikilink__(self, url: str) -> T.Any:  #185 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(_coconut_partial(_B.linkWith, ("", ["wikilink",], []), url, ""))  #186 (line in Coconut source)


    @classmethod  #188 (line in Coconut source)
    @_coconut_tco  #189 (line in Coconut source)
    def __pipeTable__(  #189 (line in Coconut source)
        cls,  #190 (line in Coconut source)
        alignments: T.List[ColAlignment],  #191 (line in Coconut source)
        headers: T.List[Cm],  #192 (line in Coconut source)
        rows: T.List[T.List[Cm]]  #193 (line in Coconut source)
        ) -> T.Any:  #194 (line in Coconut source)
        return _coconut_tail_call_of(cls)(_B.table(  #195 (line in Coconut source)
            _B.emptyCaption,  #196 (line in Coconut source)
            [(_alignments[al], ColWidthDefault()) for al in alignments],  #197 (line in Coconut source)
            TableHead(nullAttr, [_row(headers),] if headers else []),  #198 (line in Coconut source)
            [TableBody(nullAttr, RowHeadColumns(0), [], list(map(_row, rows))),],  #199 (line in Coconut source)
            TableFoot(nullAttr, [])))  #200 (line in Coconut source)


    @classmethod  #203 (line in Coconut source)
    @_coconut_tco  #204 (line in Coconut source)
    def __definitionList__(  #204 (line in Coconut source)
        cls,  #205 (line in Coconut source)
        _spacing: ListSpacing,  #206 (line in Coconut source)
        items: T.List[(_coconut.typing.Tuple[Cm, T.List[Cm]])]  #207 (line in Coconut source)
        ) -> T.Any:  #208 (line in Coconut source)
        return _coconut_tail_call_of(cls)(_B.definitionList([  #209 (line in Coconut source)
            (term.unCm, [x.unCm for x in meanings]) for term, meanings in items]))  #210 (line in Coconut source)


    @_coconut_tco  #213 (line in Coconut source)
    def __alert__(self, kind: AlertType) -> T.Any:  #213 (line in Coconut source)
        _coconut_where_name_0 = alertName(kind)  #218 (line in Coconut source)

        return _coconut_tail_call_of(self.__fmap__)(lambda contents: _B.divWith(  #214 (line in Coconut source)
            ("", [_coconut_where_name_0.lower(),], []),  #215 (line in Coconut source)
            _B.divWith(("", ["title",], []), _B.para(_B.str_(_coconut_where_name_0))) + contents))  #216 (line in Coconut source)


    @classmethod  #220 (line in Coconut source)
    @_coconut_tco  #221 (line in Coconut source)
    def __taskList__(  #221 (line in Coconut source)
        cls,  #222 (line in Coconut source)
        _list_type: ListType,  #223 (line in Coconut source)
        spacing: ListSpacing,  #224 (line in Coconut source)
        items: T.List[(_coconut.typing.Tuple[bool, Cm])]  #225 (line in Coconut source)
        ) -> T.Any:  #226 (line in Coconut source)
        return _coconut_tail_call_of(cls)(_B.bulletList([  #227 (line in Coconut source)
            Blocks(  #228 (line in Coconut source)
                _checked(  #229 (line in Coconut source)
                    Str("☒" if checked else "☐"), toList(_spaced(spacing, item.unCm))))  #230 (line in Coconut source)
            for checked, item in items]))  #233 (line in Coconut source)


    @_coconut_tco  #236 (line in Coconut source)
    def __div___(self) -> T.Any:  #236 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(_coconut_partial(_B.divWith, nullAttr))  #236 (line in Coconut source)


    @_coconut_tco  #238 (line in Coconut source)
    def __strikethrough__(self) -> T.Any:  #238 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(_B.strikeout)  #238 (line in Coconut source)


    @_coconut_tco  #240 (line in Coconut source)
    def __superscript__(self) -> T.Any:  #240 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(_B.superscript)  #240 (line in Coconut source)


    @_coconut_tco  #242 (line in Coconut source)
    def __subscript__(self) -> T.Any:  #242 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(_B.subscript)  #242 (line in Coconut source)


    @_coconut_tco  #244 (line in Coconut source)
    def __spanWith__(self, attributes: Attributes) -> T.Any:  #244 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(_coconut_partial(_B.spanWith, _added(attributes, nullAttr)))  #245 (line in Coconut source)

    # (what a footnote says is where it's referred to, in a document of Pandoc's)


    @_coconut_tco  #249 (line in Coconut source)
    def __footnote__(self, _number: int, _name: str) -> T.Any:  #249 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(mempty)  #249 (line in Coconut source)


    @classmethod  #251 (line in Coconut source)
    @_coconut_tco  #252 (line in Coconut source)
    def __footnoteList__(cls, _notes: T.List[Cm]) -> T.Any:  #252 (line in Coconut source)
        return _coconut_tail_call_of(cls)(mempty)  #252 (line in Coconut source)


    @_coconut_tco  #254 (line in Coconut source)
    def __footnoteRef__(self, _number: str, _name: str) -> T.Any:  #254 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(_coconut_base_compose(_coconut_partial(walk, Inline, _without_note), (_B.note, 0, False)))  #255 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #255 (line in Coconut source)

class RangedCm(Cm):  #258 (line in Coconut source)
    """
    type RangedCm = Cm SourceRange
    -- to parse to: a document with where each thing is in the source, in
    --  "data-pos" attributes
    """  #263 (line in Coconut source)

    @staticmethod  #265 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    def __ranged__(positions: SourceRange, x: RangedCm) -> RangedCm:  #266 (line in Coconut source)
        return _coconut_tail_call_of(x.__addAttributes__)((("data-pos", prettyRange(positions)),))  #267 (line in Coconut source)


    # Lists and tables:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #267 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #267 (line in Coconut source)

if TYPE_CHECKING:  #273 (line in Coconut source)
    @_coconut_tco  #273 (line in Coconut source)
    def _as_plain(block: Block) -> Block:  #273 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Para, 'Para', 1)  # type: _coconut_matched_fields  #275 (line in Coconut source)
        if _coconut.isinstance(block, Para):  #275 (line in Coconut source)
            xs = _coconut.data_fields_tuple(_coconut.fields_of(Para)(block))[0]  #275 (line in Coconut source)
            return Plain(xs)  #275 (line in Coconut source)
        x = block  #276 (line in Coconut source)
        return x  #276 (line in Coconut source)


else:  #273 (line in Coconut source)
    @_coconut_tco  #273 (line in Coconut source)
    @_coconut_match_params('1 block', {"block": 'Block', "return": 'Block'})  #273 (line in Coconut source)
    def _as_plain(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #273 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #273 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #273 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #273 (line in Coconut source)
        if not _coconut_match_check_0:  #275 (line in Coconut source)
            if _coconut_match_args_len == 1:  #275 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #275 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Para if TYPE_CHECKING or _coconut_type(Para) is _coconut_type else _coconut_checkable(Para)):  #275 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Para, 'Para', 1)  # type: _coconut_matched_fields  #275 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #275 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_1[0]  #275 (line in Coconut source)
                        if not _coconut_match_kwargs:  #275 (line in Coconut source)
                            _coconut_match_check_0 = True  #275 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #275 (line in Coconut source)
                        _coconut_match_check_0 = None  #275 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Para, 'Para', 1, ())  #275 (line in Coconut source)
            if _coconut_match_check_0:  #275 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #275 (line in Coconut source)

                return _coconut_tail_call_of(Plain)(xs)  #275 (line in Coconut source)

        if not _coconut_match_check_0:  #276 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #276 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #276 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #276 (line in Coconut source)
                if not _coconut_match_kwargs:  #276 (line in Coconut source)
                    _coconut_match_check_0 = True  #276 (line in Coconut source)
            if _coconut_match_check_0:  #276 (line in Coconut source)
                x = _coconut_match_set_name_x  #276 (line in Coconut source)

                return x  #276 (line in Coconut source)



        if not _coconut_match_check_0:  #273 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_plain', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #273 (line in Coconut source)




@_coconut_tco  #279 (line in Coconut source)
def _spaced(spacing: ListSpacing, item: T.Any) -> Blocks:  #279 (line in Coconut source)
    """An item of a list, whose paragraphs are only plain text in a tight list."""  #280 (line in Coconut source)
    return _coconut_tail_call_of(Blocks)(list(  #281 (line in Coconut source)
        map(_as_plain, toList(item)) if spacing == TightList() else toList(item)))  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_spaced)  #279 (line in Coconut source)


if TYPE_CHECKING:  #286 (line in Coconut source)
    @_coconut_tco  #286 (line in Coconut source)
    def _list_of(listType: ListType, items: T.List[Blocks]) -> Blocks:  #286 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #286 (line in Coconut source)
            if _coconut.isinstance(listType, _coconut.unhandled_data_type(_C.BulletList, 1)[0] or _C.BulletList) or _coconut.isinstance(listType, _coconut.unhandled_data_type(_C.OrderedList, 3)[0] or _C.OrderedList):  #286 (line in Coconut source)
                pass  #286 (line in Coconut source)
            else:  #286 (line in Coconut source)
                _coconut.match_must_be_total(listType)  #286 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, _C.BulletList, '_C.BulletList', 1)  # type: _coconut_matched_fields  #288 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, _C.OrderedList, '_C.OrderedList', 3)  # type: _coconut_matched_fields  #289 (line in Coconut source)
        if _coconut.isinstance(listType, _C.BulletList):  #288 (line in Coconut source)
            return _B.bulletList(items)  #288 (line in Coconut source)
        if _coconut.isinstance(listType, _C.OrderedList):  #289 (line in Coconut source)
            start = _coconut.data_fields_tuple(_coconut.fields_of(_C.OrderedList)(listType))[0]  #289 (line in Coconut source)
            enumerator = _coconut.data_fields_tuple(_coconut.fields_of(_C.OrderedList)(listType))[1]  #289 (line in Coconut source)
            delimiter = _coconut.data_fields_tuple(_coconut.fields_of(_C.OrderedList)(listType))[2]  #289 (line in Coconut source)
            return _B.orderedListWith(  #289 (line in Coconut source)
                (start, _list_styles[enumerator], _list_delimiters[delimiter]), items)  #290 (line in Coconut source)


        raise _coconut.NotImplementedError  #286 (line in Coconut source)
else:  #286 (line in Coconut source)
    @_coconut_tco  #286 (line in Coconut source)
    @_coconut_match_params('1 listType, items', {"listType": 'ListType', "items": 'T.List[Blocks]', "return": 'Blocks'})  #286 (line in Coconut source)
    def _list_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #286 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #286 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #286 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #286 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #286 (line in Coconut source)
        if not _coconut_match_check_1:  #288 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #288 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #288 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #288 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #288 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_3, _C.BulletList):  #288 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_3, _C.BulletList, '_C.BulletList', 1)  # type: _coconut_matched_fields  #288 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_match_temp_4  #288 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #288 (line in Coconut source)
                        if not _coconut_match_kwargs:  #288 (line in Coconut source)
                            _coconut_match_check_1 = True  #288 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #288 (line in Coconut source)
                        _coconut_match_check_1 = None  #288 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_3, _C.BulletList, '_C.BulletList', 1, ())  #288 (line in Coconut source)
            if _coconut_match_check_1:  #288 (line in Coconut source)
                items = _coconut_match_set_name_items  #288 (line in Coconut source)

                return _coconut_tail_call_of(_B.bulletList)(items)  #288 (line in Coconut source)

        if not _coconut_match_check_1:  #289 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #289 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #289 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #289 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #289 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_6, _C.OrderedList):  #289 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, _C.OrderedList, '_C.OrderedList', 3)  # type: _coconut_matched_fields  #289 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_match_temp_7  #289 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #289 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_8[0]  #289 (line in Coconut source)
                        _coconut_match_set_name_enumerator = _coconut_match_temp_8[1]  #289 (line in Coconut source)
                        _coconut_match_set_name_delimiter = _coconut_match_temp_8[2]  #289 (line in Coconut source)
                        if not _coconut_match_kwargs:  #289 (line in Coconut source)
                            _coconut_match_check_1 = True  #289 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #289 (line in Coconut source)
                        _coconut_match_check_1 = None  #289 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, _C.OrderedList, '_C.OrderedList', 3, ())  #289 (line in Coconut source)
            if _coconut_match_check_1:  #289 (line in Coconut source)
                start = _coconut_match_set_name_start  #289 (line in Coconut source)
                enumerator = _coconut_match_set_name_enumerator  #289 (line in Coconut source)
                delimiter = _coconut_match_set_name_delimiter  #289 (line in Coconut source)
                items = _coconut_match_set_name_items  #289 (line in Coconut source)

                return _coconut_tail_call_of(_B.orderedListWith)(  #289 (line in Coconut source)
                    (start, _list_styles[enumerator], _list_delimiters[delimiter]), items)  #290 (line in Coconut source)



        if not _coconut_match_check_1:  #286 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _list_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #286 (line in Coconut source)




@_coconut_tco  #294 (line in Coconut source)
def _row(cells: T.List[Cm]) -> Row:  #294 (line in Coconut source)
    return _coconut_tail_call_of(Row)(nullAttr, [_B.simpleCell(_B.plain(x.unCm)) for x in cells])  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_row)  #294 (line in Coconut source)


if TYPE_CHECKING:  #298 (line in Coconut source)
    def _checked(box: Inline, blocks: _coconut.typing.Sequence[Block]) -> _coconut.typing.Sequence[Block]:  #298 (line in Coconut source)
        """An item of a list of tasks, with its box at the beginning of its text."""  #298 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Plain, 'Plain', 1)  # type: _coconut_matched_fields  #301 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Para, 'Para', 1)  # type: _coconut_matched_fields  #302 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Div, 'Div', 2)  # type: _coconut_matched_fields  #303 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Plain, 'Plain', 1)  # type: _coconut_matched_fields  #303 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Para, 'Para', 1)  # type: _coconut_matched_fields  #303 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((blocks,)))  #301 (line in Coconut source)
        if _coconut.isinstance(blocks, _coconut.abc.Sequence) and not _coconut.isinstance(blocks, (_coconut.str, _coconut.bytes)) and _coconut.len(blocks) >= 1 and _coconut.bool():  #301 (line in Coconut source)
            _coconut_case_item_0 = blocks[0]  # pyright: ignore[reportGeneralTypeIssues]  #301 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Plain)  #301 (line in Coconut source)
            _coconut_case_xs_0 = _coconut.data_fields_tuple(_coconut.fields_of(Plain)(_coconut_case_item_0))[0]  #301 (line in Coconut source)
            _coconut_case_rest_0 = _coconut.list(blocks)[1:]  #301 (line in Coconut source)
            return [Plain([box, Space(), *_coconut_case_xs_0]), *_coconut_case_rest_0]  #301 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((blocks,)))  #302 (line in Coconut source)
        if _coconut.isinstance(blocks, _coconut.abc.Sequence) and not _coconut.isinstance(blocks, (_coconut.str, _coconut.bytes)) and _coconut.len(blocks) >= 1 and _coconut.bool():  #302 (line in Coconut source)
            _coconut_case_item_1 = blocks[0]  # pyright: ignore[reportGeneralTypeIssues]  #302 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Para)  #302 (line in Coconut source)
            _coconut_case_xs_1 = _coconut.data_fields_tuple(_coconut.fields_of(Para)(_coconut_case_item_1))[0]  #302 (line in Coconut source)
            _coconut_case_rest_1 = _coconut.list(blocks)[1:]  #302 (line in Coconut source)
            return [Para([box, Space(), *_coconut_case_xs_1]), *_coconut_case_rest_1]  #302 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((blocks,)))  #303 (line in Coconut source)
        _coconut_case_item_2 = blocks  #303 (line in Coconut source)
        if _coconut.bool():  #303 (line in Coconut source)
            _coconut_case_xs_2 = _coconut_sentinel  #303 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #303 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) >= 1  #303 (line in Coconut source)
            _coconut_case_item_3 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #303 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Div)  #303 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(Div)(_coconut_case_item_3))[1]  #303 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #303 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) >= 1  #303 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #303 (line in Coconut source)
            assert (_coconut.isinstance(_coconut_case_item_5, Plain) or _coconut.isinstance(_coconut_case_item_5, Para))  #303 (line in Coconut source)
            attr = _coconut.data_fields_tuple(_coconut.fields_of(Div)(_coconut_case_item_3))[0]  #303 (line in Coconut source)
            _coconut_case_rest_2 = _coconut.list(_coconut_case_item_2)[1:]  #303 (line in Coconut source)
            if _is_wrapper(attr):  #303 (line in Coconut source)
                return [Div(attr, _checked(box, _coconut_case_xs_2)), *_coconut_case_rest_2]  #304 (line in Coconut source)
        return [Plain([box,]), *blocks]  #305 (line in Coconut source)


# Attributes:


else:  #298 (line in Coconut source)
    @_coconut_match_params('0 box, blocks', {"box": 'Inline', "blocks": '_coconut.typing.Sequence[Block]', "return": '_coconut.typing.Sequence[Block]'})  #298 (line in Coconut source)
    def _checked(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #298 (line in Coconut source)
        """An item of a list of tasks, with its box at the beginning of its text."""  #298 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #298 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #298 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #298 (line in Coconut source)
        if not _coconut_match_check_2:  #301 (line in Coconut source)
            if not TYPE_CHECKING:  #301 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #301 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #301 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("box" not in _coconut_match_kwargs):  #301 (line in Coconut source)
                    _coconut_match_set_name_box = _coconut_match_args[0]  #301 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1]  #301 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) >= 1):  #301 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[0]  #301 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_10, Plain if TYPE_CHECKING or _coconut_type(Plain) is _coconut_type else _coconut_checkable(Plain)):  #301 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Plain, 'Plain', 1)  # type: _coconut_matched_fields  #301 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut.list(_coconut_match_temp_9)[1:]  #301 (line in Coconut source)
                            if _coconut_match_temp_11 is not None:  #301 (line in Coconut source)
                                _coconut_match_set_name_xs = _coconut_match_temp_11[0]  #301 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_12  #301 (line in Coconut source)
                                if not _coconut_match_kwargs:  #301 (line in Coconut source)
                                    _coconut_match_check_2 = True  #301 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #301 (line in Coconut source)
                                _coconut_match_check_2 = None  #301 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_10, Plain, 'Plain', 1, ())  #301 (line in Coconut source)
                if _coconut_match_check_2:  #301 (line in Coconut source)
                    box = _coconut_match_set_name_box  #301 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #301 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #301 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #301 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(box, [Plain(xs)] + rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #301 (line in Coconut source)

                    return [Plain([box, Space(), *xs]), *rest]  #301 (line in Coconut source)

        if not _coconut_match_check_2:  #302 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #302 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("box" not in _coconut_match_kwargs):  #302 (line in Coconut source)
                    _coconut_match_set_name_box = _coconut_match_args[0]  #302 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1]  #302 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) >= 1):  #302 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13[0]  #302 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_14, Para if TYPE_CHECKING or _coconut_type(Para) is _coconut_type else _coconut_checkable(Para)):  #302 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Para, 'Para', 1)  # type: _coconut_matched_fields  #302 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut.list(_coconut_match_temp_13)[1:]  #302 (line in Coconut source)
                            if _coconut_match_temp_15 is not None:  #302 (line in Coconut source)
                                _coconut_match_set_name_xs = _coconut_match_temp_15[0]  #302 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_16  #302 (line in Coconut source)
                                if not _coconut_match_kwargs:  #302 (line in Coconut source)
                                    _coconut_match_check_2 = True  #302 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #302 (line in Coconut source)
                                _coconut_match_check_2 = None  #302 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_14, Para, 'Para', 1, ())  #302 (line in Coconut source)
                if _coconut_match_check_2:  #302 (line in Coconut source)
                    box = _coconut_match_set_name_box  #302 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #302 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #302 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #302 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(box, [Para(xs)] + rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #302 (line in Coconut source)

                    return [Para([box, Space(), *xs]), *rest]  #302 (line in Coconut source)

        if not _coconut_match_check_2:  #303 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #303 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("box" not in _coconut_match_kwargs):  #303 (line in Coconut source)
                    _coconut_match_set_name_box = _coconut_match_args[0]  #303 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1]  #303 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) >= 1):  #303 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17[0]  #303 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_18, Div if TYPE_CHECKING or _coconut_type(Div) is _coconut_type else _coconut_checkable(Div)):  #303 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Div, 'Div', 2)  # type: _coconut_matched_fields  #303 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut.list(_coconut_match_temp_17)[1:]  #303 (line in Coconut source)
                            if _coconut_match_temp_19 is not None:  #303 (line in Coconut source)
                                _coconut_match_set_name_attr = _coconut_match_temp_19[0]  #303 (line in Coconut source)
                                _coconut_match_set_name_xs = _coconut_match_temp_19[1]  #303 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut_match_temp_19[1]  #303 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_20  #303 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) >= 1):  #303 (line in Coconut source)
                                    _coconut_match_temp_22 = _coconut_match_temp_21[0]  #303 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #303 (line in Coconut source)
                                        _coconut_match_check_2 = True  #303 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #303 (line in Coconut source)
                                _coconut_match_check_2 = None  #303 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_18, Div, 'Div', 2, ())  #303 (line in Coconut source)
                if _coconut_match_check_2:  #303 (line in Coconut source)
                    _coconut_match_check_2 = False  #303 (line in Coconut source)
                    if not _coconut_match_check_2:  #303 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_22, Plain if TYPE_CHECKING or _coconut_type(Plain) is _coconut_type else _coconut_checkable(Plain)):  #303 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Plain, 'Plain', 1)  # type: _coconut_matched_fields  #303 (line in Coconut source)
                            if _coconut_match_temp_23 is not None:  #303 (line in Coconut source)
                                _coconut_match_check_2 = True  #303 (line in Coconut source)

                    if not _coconut_match_check_2:  #303 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_temp_22  #303 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_24, Para if TYPE_CHECKING or _coconut_type(Para) is _coconut_type else _coconut_checkable(Para)):  #303 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Para, 'Para', 1)  # type: _coconut_matched_fields  #303 (line in Coconut source)
                            if _coconut_match_temp_25 is not None:  #303 (line in Coconut source)
                                _coconut_match_check_2 = True  #303 (line in Coconut source)

                if _coconut_match_check_2:  #303 (line in Coconut source)
                    box = _coconut_match_set_name_box  #303 (line in Coconut source)
                    attr = _coconut_match_set_name_attr  #303 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #303 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #303 (line in Coconut source)
                    if _is_wrapper(attr):  #303 (line in Coconut source)
                        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #303 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(box, [Div(attr, [Plain(_) | Para(_)] + _ as xs)] + rest if _is_wrapper(attr))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #303 (line in Coconut source)

                        return [Div(attr, _checked(box, xs)), *rest]  #304 (line in Coconut source)
                    else:  #303 (line in Coconut source)
                        _coconut_match_check_2 = False  #303 (line in Coconut source)

        if not _coconut_match_check_2:  #305 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("box" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("blocks" in _coconut_match_kwargs)):  #305 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("box")  #305 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("blocks")  #305 (line in Coconut source)
                _coconut_match_set_name_box = _coconut_match_temp_26  #305 (line in Coconut source)
                _coconut_match_set_name_blocks = _coconut_match_temp_27  #305 (line in Coconut source)
                if not _coconut_match_kwargs:  #305 (line in Coconut source)
                    _coconut_match_check_2 = True  #305 (line in Coconut source)
            if _coconut_match_check_2:  #305 (line in Coconut source)
                box = _coconut_match_set_name_box  #305 (line in Coconut source)
                blocks = _coconut_match_set_name_blocks  #305 (line in Coconut source)

                return [Plain([box,]), *blocks]  #305 (line in Coconut source)






        if not _coconut_match_check_2:  #298 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _checked', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #298 (line in Coconut source)




def _is_wrapper(attr: Attr) -> bool:  #311 (line in Coconut source)
    return ("wrapper", "1") in attr[2]  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_wrapper)  #311 (line in Coconut source)


if TYPE_CHECKING:  #314 (line in Coconut source)
    def _with_attribute(attr: Attr, attribute: Attribute) -> Attr:  #314 (line in Coconut source)
        """An Attr with another attribute, unless it has it already (a class is added)."""  #314 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #314 (line in Coconut source)
            if _coconut.isinstance(attr, _coconut.tuple) and _coconut.len(attr) == 3:  #314 (line in Coconut source)
                if _coconut.isinstance(attribute, _coconut.tuple) and _coconut.len(attribute) == 2:  #314 (line in Coconut source)
                    pass  #314 (line in Coconut source)
                else:  #314 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(attribute, attribute if not _coconut.isinstance(attribute, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #314 (line in Coconut source)
            else:  #314 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(attr, attr if not _coconut.isinstance(attr, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #314 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((attr,)))  #317 (line in Coconut source)
        _coconut_case_item_6 = attr  #317 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((attribute,)))  #317 (line in Coconut source)
        _coconut_case_item_7 = attribute  #317 (line in Coconut source)
        if _coconut.bool():  #317 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_6, (_coconut.str, _coconut.bytes))  #317 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 3  #317 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_7, (_coconut.str, _coconut.bytes))  #317 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #317 (line in Coconut source)
            _coconut_case_item_8 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #317 (line in Coconut source)
            assert _coconut_case_item_8 == "id"  #317 (line in Coconut source)
            _coconut_case_classes_0 = _coconut_case_item_6[1]  # pyright: ignore[reportGeneralTypeIssues]  #317 (line in Coconut source)
            _coconut_case_others_0 = _coconut_case_item_6[2]  # pyright: ignore[reportGeneralTypeIssues]  #317 (line in Coconut source)
            _coconut_case_name_0 = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #317 (line in Coconut source)
            return (_coconut_case_name_0, _coconut_case_classes_0, _coconut_case_others_0)  #317 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((attr,)))  #318 (line in Coconut source)
        _coconut_case_item_9 = attr  #318 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((attribute,)))  #318 (line in Coconut source)
        _coconut_case_item_10 = attribute  #318 (line in Coconut source)
        if _coconut.bool():  #318 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_9, (_coconut.str, _coconut.bytes))  #318 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_9) == 3  #318 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_10, (_coconut.str, _coconut.bytes))  #318 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_10) == 2  #318 (line in Coconut source)
            _coconut_case_item_11 = _coconut_case_item_10[0]  # pyright: ignore[reportGeneralTypeIssues]  #318 (line in Coconut source)
            assert _coconut_case_item_11 == "class"  #318 (line in Coconut source)
            _coconut_case_name_1 = _coconut_case_item_9[0]  # pyright: ignore[reportGeneralTypeIssues]  #318 (line in Coconut source)
            _coconut_case_classes_1 = _coconut_case_item_9[1]  # pyright: ignore[reportGeneralTypeIssues]  #318 (line in Coconut source)
            _coconut_case_others_1 = _coconut_case_item_9[2]  # pyright: ignore[reportGeneralTypeIssues]  #318 (line in Coconut source)
            added = _coconut_case_item_10[1]  # pyright: ignore[reportGeneralTypeIssues]  #318 (line in Coconut source)
            return (_coconut_case_name_1, _coconut_case_classes_1 if added in _coconut_case_classes_1 else [*added.split(), *_coconut_case_classes_1], _coconut_case_others_1)  #319 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((attr,)))  #321 (line in Coconut source)
        _coconut_case_item_12 = attr  #321 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((attribute,)))  #321 (line in Coconut source)
        _coconut_case_item_13 = attribute  #321 (line in Coconut source)
        if _coconut.bool():  #321 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_12, (_coconut.str, _coconut.bytes))  #321 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_12) == 3  #321 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_13, (_coconut.str, _coconut.bytes))  #321 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_13) == 2  #321 (line in Coconut source)
            _coconut_case_name_2 = _coconut_case_item_12[0]  # pyright: ignore[reportGeneralTypeIssues]  #321 (line in Coconut source)
            _coconut_case_classes_2 = _coconut_case_item_12[1]  # pyright: ignore[reportGeneralTypeIssues]  #321 (line in Coconut source)
            _coconut_case_others_2 = _coconut_case_item_12[2]  # pyright: ignore[reportGeneralTypeIssues]  #321 (line in Coconut source)
            key = _coconut_case_item_13[0]  # pyright: ignore[reportGeneralTypeIssues]  #321 (line in Coconut source)
            val = _coconut_case_item_13[1]  # pyright: ignore[reportGeneralTypeIssues]  #321 (line in Coconut source)
            return (_coconut_case_name_2, _coconut_case_classes_2, _coconut_case_others_2 if any((k == key for k, _ in _coconut_case_others_2)) else [(key, val), *_coconut_case_others_2])  #324 (line in Coconut source)


        raise _coconut.NotImplementedError  #314 (line in Coconut source)
else:  #314 (line in Coconut source)
    @_coconut_match_params('2 attr, attribute', {"attr": 'Attr', "attribute": 'Attribute', "return": 'Attr'})  #314 (line in Coconut source)
    def _with_attribute(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #314 (line in Coconut source)
        """An Attr with another attribute, unless it has it already (a class is added)."""  #314 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #314 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #314 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #314 (line in Coconut source)
        if not _coconut_match_check_3:  #317 (line in Coconut source)
            if not TYPE_CHECKING:  #317 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #317 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_case_fact_1 == 3 else -1  #317 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #317 (line in Coconut source)
                if _coconut_match_args_len == 2:  #317 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0]  #317 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[1]  #317 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_28, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_28) == 3) and ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_29, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_29) == 2) and (_coconut_match_temp_29[0] == "id"):  #317 (line in Coconut source)
                        _coconut_match_set_name_classes = _coconut_match_temp_28[1]  #317 (line in Coconut source)
                        _coconut_match_set_name_others = _coconut_match_temp_28[2]  #317 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_29[1]  #317 (line in Coconut source)
                        if not _coconut_match_kwargs:  #317 (line in Coconut source)
                            _coconut_match_check_3 = True  #317 (line in Coconut source)
                if _coconut_match_check_3:  #317 (line in Coconut source)
                    classes = _coconut_match_set_name_classes  #317 (line in Coconut source)
                    others = _coconut_match_set_name_others  #317 (line in Coconut source)
                    name = _coconut_match_set_name_name  #317 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #317 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_, classes, others), ("id", name))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #317 (line in Coconut source)

                    return (name, classes, others)  #317 (line in Coconut source)

        if not _coconut_match_check_3:  #318 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #318 (line in Coconut source)
                if _coconut_match_args_len == 2:  #318 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #318 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[1]  #318 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list) or _coconut.isinstance(_coconut_match_temp_30, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_30, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_30) == 3) and ((_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_31, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_31) == 2) and (_coconut_match_temp_31[0] == "class"):  #318 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_30[0]  #318 (line in Coconut source)
                        _coconut_match_set_name_classes = _coconut_match_temp_30[1]  #318 (line in Coconut source)
                        _coconut_match_set_name_others = _coconut_match_temp_30[2]  #318 (line in Coconut source)
                        _coconut_match_set_name_added = _coconut_match_temp_31[1]  #318 (line in Coconut source)
                        if not _coconut_match_kwargs:  #318 (line in Coconut source)
                            _coconut_match_check_3 = True  #318 (line in Coconut source)
                if _coconut_match_check_3:  #318 (line in Coconut source)
                    name = _coconut_match_set_name_name  #318 (line in Coconut source)
                    classes = _coconut_match_set_name_classes  #318 (line in Coconut source)
                    others = _coconut_match_set_name_others  #318 (line in Coconut source)
                    added = _coconut_match_set_name_added  #318 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_30, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)):  #318 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((name, classes, others), ("class", added))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #318 (line in Coconut source)

                    return (name, classes if added in classes else [*added.split(), *classes], others)  #319 (line in Coconut source)

        if not _coconut_match_check_3:  #321 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #321 (line in Coconut source)
                if _coconut_match_args_len == 2:  #321 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0]  #321 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[1]  #321 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_32, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_32) == 3) and ((_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_33, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_33) == 2):  #321 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_32[0]  #321 (line in Coconut source)
                        _coconut_match_set_name_classes = _coconut_match_temp_32[1]  #321 (line in Coconut source)
                        _coconut_match_set_name_others = _coconut_match_temp_32[2]  #321 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_33[0]  #321 (line in Coconut source)
                        _coconut_match_set_name_val = _coconut_match_temp_33[1]  #321 (line in Coconut source)
                        if not _coconut_match_kwargs:  #321 (line in Coconut source)
                            _coconut_match_check_3 = True  #321 (line in Coconut source)
                if _coconut_match_check_3:  #321 (line in Coconut source)
                    name = _coconut_match_set_name_name  #321 (line in Coconut source)
                    classes = _coconut_match_set_name_classes  #321 (line in Coconut source)
                    others = _coconut_match_set_name_others  #321 (line in Coconut source)
                    key = _coconut_match_set_name_key  #321 (line in Coconut source)
                    val = _coconut_match_set_name_val  #321 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)):  #321 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((name, classes, others), (key, val))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #321 (line in Coconut source)

                    return (name,  #322 (line in Coconut source)
                        classes,  #323 (line in Coconut source)
                        others if any((k == key for k, _ in others)) else [(key, val), *others])  #324 (line in Coconut source)



        if _coconut_match_check_3 is False:  #314 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_attribute', _coconut_match_args, _coconut_match_kwargs)  #314 (line in Coconut source)




if TYPE_CHECKING:  #328 (line in Coconut source)
    @_coconut_tco  #328 (line in Coconut source)
    def _added(attributes: Attributes, attr: Attr) -> Attr:  #328 (line in Coconut source)
        """An Attr with more attributes."""  #328 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((attributes,)))  #332 (line in Coconut source)
        _coconut_case_item_14 = attributes  #332 (line in Coconut source)
        if _coconut.bool():  #332 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_14, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_14, (_coconut.str, _coconut.bytes))  #332 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_14) == 1  #332 (line in Coconut source)
            _coconut_case_item_15 = _coconut_case_item_14[0]  # pyright: ignore[reportGeneralTypeIssues]  #332 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_15, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_15, (_coconut.str, _coconut.bytes))  #332 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_15) == 2  #332 (line in Coconut source)
            _coconut_case_item_16 = _coconut_case_item_15[0]  # pyright: ignore[reportGeneralTypeIssues]  #332 (line in Coconut source)
            assert _coconut_case_item_16 == "data-pos"  #332 (line in Coconut source)
            if _is_wrapper(attr):  #332 (line in Coconut source)
                return attr  #332 (line in Coconut source)
        return reduce(_with_attribute, reversed(attributes), attr)  #333 (line in Coconut source)


else:  #328 (line in Coconut source)
    @_coconut_tco  #328 (line in Coconut source)
    @_coconut_match_params('0 attributes, attr', {"attributes": 'Attributes', "attr": 'Attr', "return": 'Attr'})  #328 (line in Coconut source)
    def _added(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #328 (line in Coconut source)
        """An Attr with more attributes."""  #328 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #328 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #328 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #328 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #328 (line in Coconut source)
        # (what's around something is at the same place)
        if not _coconut_match_check_4:  #332 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #332 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("attr" in _coconut_match_kwargs)):  #332 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #332 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("attr")  #332 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_34, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_34) == 1):  #332 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_temp_34[0]  #332 (line in Coconut source)
                    _coconut_match_set_name_attr = _coconut_match_temp_35  #332 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list) or _coconut.isinstance(_coconut_match_temp_36, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_36, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_36) == 2) and (_coconut_match_temp_36[0] == "data-pos"):  #332 (line in Coconut source)
                        if not _coconut_match_kwargs:  #332 (line in Coconut source)
                            _coconut_match_check_4 = True  #332 (line in Coconut source)
            if _coconut_match_check_4:  #332 (line in Coconut source)
                attr = _coconut_match_set_name_attr  #332 (line in Coconut source)
                if _is_wrapper(attr):  #332 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_36, _coconut.str_like_types)):  #332 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((("data-pos", _),), attr if _is_wrapper(attr))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #332 (line in Coconut source)

                    return attr  #332 (line in Coconut source)
                else:  #332 (line in Coconut source)
                    _coconut_match_check_4 = False  #332 (line in Coconut source)

        if not _coconut_match_check_4:  #333 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #333 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("attributes" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("attr" in _coconut_match_kwargs)):  #333 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("attributes")  #333 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("attr")  #333 (line in Coconut source)
                _coconut_match_set_name_attributes = _coconut_match_temp_37  #333 (line in Coconut source)
                _coconut_match_set_name_attr = _coconut_match_temp_38  #333 (line in Coconut source)
                if not _coconut_match_kwargs:  #333 (line in Coconut source)
                    _coconut_match_check_4 = True  #333 (line in Coconut source)
            if _coconut_match_check_4:  #333 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #333 (line in Coconut source)
                attr = _coconut_match_set_name_attr  #333 (line in Coconut source)

                return _coconut_tail_call_of(reduce)(_with_attribute, reversed(attributes), attr)  #333 (line in Coconut source)



        if _coconut_match_check_4 is False:  #328 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _added', _coconut_match_args, _coconut_match_kwargs)  #328 (line in Coconut source)




_wrapper: Attribute = ("wrapper", "1")  #336 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #336 (line in Coconut source)


if TYPE_CHECKING:  #339 (line in Coconut source)
    @_coconut_tco  #339 (line in Coconut source)
    def _add_to(attributes: Attributes, kinds: T.Any, wrap: _coconut.typing.Callable[[Attr, T.List[T.Any]], T.Any], x: T.Any) -> T.Any:  #339 (line in Coconut source)
        """Add attributes to something, or to what wrap puts around it if it can't have any."""  #339 (line in Coconut source)

        if _coconut.bool():  #347 (line in Coconut source)
            _coconut_case_x_0 = x  #347 (line in Coconut source)
            return _coconut_case_x_0._replace(attr=_added(attributes, _coconut_case_x_0.attr))  #348 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #349 (line in Coconut source)
        return wrap(_added((_wrapper, *attributes), nullAttr), [_coconut_case_x_1,])  #349 (line in Coconut source)


else:  #339 (line in Coconut source)
    @_coconut_tco  #339 (line in Coconut source)
    @_coconut_match_params('0 attributes, kinds, wrap, x', {"attributes": 'Attributes', "kinds": 'T.Any', "wrap": '_coconut.typing.Callable[[Attr, T.List[T.Any]], T.Any]', "x": 'T.Any', "return": 'T.Any'})  #339 (line in Coconut source)
    def _add_to(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #339 (line in Coconut source)
        """Add attributes to something, or to what wrap puts around it if it can't have any."""  #339 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #339 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #339 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #339 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #339 (line in Coconut source)
        if not _coconut_match_check_5:  #347 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #347 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("attributes" not in _coconut_match_kwargs) and ("kinds" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #347 (line in Coconut source)
                _coconut_match_set_name_attributes = _coconut_match_args[0]  #347 (line in Coconut source)
                _coconut_match_set_name_kinds = _coconut_match_args[1]  #347 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #347 (line in Coconut source)
                kinds = _coconut_match_set_name_kinds  #347 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_39, kinds):  #347 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_39  #347 (line in Coconut source)
                    if not _coconut_match_kwargs:  #347 (line in Coconut source)
                        _coconut_match_check_5 = True  #347 (line in Coconut source)
            if _coconut_match_check_5:  #347 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #347 (line in Coconut source)
                kinds = _coconut_match_set_name_kinds  #347 (line in Coconut source)
                x = _coconut_match_set_name_x  #347 (line in Coconut source)

                return _coconut_tail_call_of(x._replace)(attr=_added(attributes, x.attr))  #348 (line in Coconut source)

        if not _coconut_match_check_5:  #349 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #349 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("attributes" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("wrap" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #349 (line in Coconut source)
                _coconut_match_set_name_attributes = _coconut_match_args[0]  #349 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("wrap")  #349 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #349 (line in Coconut source)
                _coconut_match_set_name_wrap = _coconut_match_temp_40  #349 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_41  #349 (line in Coconut source)
                if not _coconut_match_kwargs:  #349 (line in Coconut source)
                    _coconut_match_check_5 = True  #349 (line in Coconut source)
            if _coconut_match_check_5:  #349 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #349 (line in Coconut source)
                wrap = _coconut_match_set_name_wrap  #349 (line in Coconut source)
                x = _coconut_match_set_name_x  #349 (line in Coconut source)

                return _coconut_tail_call_of(wrap)(_added((_wrapper, *attributes), nullAttr), [x,])  #349 (line in Coconut source)



        if _coconut_match_check_5 is False:  #339 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _add_to', _coconut_match_args, _coconut_match_kwargs)  #339 (line in Coconut source)




if TYPE_CHECKING:  #352 (line in Coconut source)
    @_coconut_tco  #352 (line in Coconut source)
    def _add_attributes(attributes: Attributes, x: T.Any) -> T.Any:  #352 (line in Coconut source)

        _coconut_case_fields_8 = _coconut_match_fields(None, Blocks, 'Blocks', 1)  # type: _coconut_matched_fields  #354 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Inlines, 'Inlines', 1)  # type: _coconut_matched_fields  #357 (line in Coconut source)
        if _coconut.isinstance(x, Blocks):  #355 (line in Coconut source)
            _coconut_case_xs_3 = _coconut.data_fields_tuple(_coconut.fields_of(Blocks)(  #354 (line in Coconut source)
                x))[0]  #355 (line in Coconut source)
            return Blocks(  #354 (line in Coconut source)
                [_add_to(attributes, (Header, CodeBlock, Table, Div), Div, x) for x in _coconut_case_xs_3])  #355 (line in Coconut source)
        if _coconut.isinstance(x, Inlines):  #358 (line in Coconut source)
            _coconut_case_xs_4 = _coconut.data_fields_tuple(_coconut.fields_of(Inlines)(  #357 (line in Coconut source)
                x))[0]  #358 (line in Coconut source)
            return Inlines(  #357 (line in Coconut source)
                [_add_to(attributes, (Link, Image, Span, Code), Span, x) for x in _coconut_case_xs_4])  #358 (line in Coconut source)
        return x  #360 (line in Coconut source)


# Plain text:


else:  #352 (line in Coconut source)
    @_coconut_tco  #352 (line in Coconut source)
    @_coconut_match_params('0 attributes, x', {"attributes": 'Attributes', "x": 'T.Any', "return": 'T.Any'})  #352 (line in Coconut source)
    def _add_attributes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #352 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #352 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #352 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #352 (line in Coconut source)
        if not _coconut_match_check_6:  #354 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("attributes" not in _coconut_match_kwargs):  #354 (line in Coconut source)
                _coconut_match_set_name_attributes = _coconut_match_args[0]  #354 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1]  #354 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, Blocks if TYPE_CHECKING or _coconut_type(Blocks) is _coconut_type else _coconut_checkable(Blocks)):  #354 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_42, Blocks, 'Blocks', 1)  # type: _coconut_matched_fields  #354 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #354 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_43[0]  #354 (line in Coconut source)
                        if not _coconut_match_kwargs:  #354 (line in Coconut source)
                            _coconut_match_check_6 = True  #354 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_43 is None:  #354 (line in Coconut source)
                        _coconut_match_check_6 = None  #354 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_42, Blocks, 'Blocks', 1, ())  #354 (line in Coconut source)
            if _coconut_match_check_6:  #354 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #354 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #354 (line in Coconut source)

                return _coconut_tail_call_of(Blocks)(  #354 (line in Coconut source)
                    [_add_to(attributes, (Header, CodeBlock, Table, Div), Div, x) for x in xs])  #355 (line in Coconut source)

        if not _coconut_match_check_6:  #357 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("attributes" not in _coconut_match_kwargs):  #357 (line in Coconut source)
                _coconut_match_set_name_attributes = _coconut_match_args[0]  #357 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1]  #357 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, Inlines if TYPE_CHECKING or _coconut_type(Inlines) is _coconut_type else _coconut_checkable(Inlines)):  #357 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, Inlines, 'Inlines', 1)  # type: _coconut_matched_fields  #357 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #357 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_45[0]  #357 (line in Coconut source)
                        if not _coconut_match_kwargs:  #357 (line in Coconut source)
                            _coconut_match_check_6 = True  #357 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_45 is None:  #357 (line in Coconut source)
                        _coconut_match_check_6 = None  #357 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_44, Inlines, 'Inlines', 1, ())  #357 (line in Coconut source)
            if _coconut_match_check_6:  #357 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #357 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #357 (line in Coconut source)

                return _coconut_tail_call_of(Inlines)(  #357 (line in Coconut source)
                    [_add_to(attributes, (Link, Image, Span, Code), Span, x) for x in xs])  #358 (line in Coconut source)

        if not _coconut_match_check_6:  #360 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #360 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #360 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_46  #360 (line in Coconut source)
                if not _coconut_match_kwargs:  #360 (line in Coconut source)
                    _coconut_match_check_6 = True  #360 (line in Coconut source)
            if _coconut_match_check_6:  #360 (line in Coconut source)
                x = _coconut_match_set_name_x  #360 (line in Coconut source)

                return x  #360 (line in Coconut source)






        if not _coconut_match_check_6:  #352 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _add_attributes', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_3)  #352 (line in Coconut source)




if TYPE_CHECKING:  #366 (line in Coconut source)
    @_coconut_tco  #366 (line in Coconut source)
    def _without_note(x: Inline) -> Inline:  #366 (line in Coconut source)

        _coconut_case_fields_10 = _coconut_match_fields(None, Note, 'Note', 1)  # type: _coconut_matched_fields  #368 (line in Coconut source)
        if _coconut.isinstance(x, Note):  #368 (line in Coconut source)
            return Str("")  #368 (line in Coconut source)
        return x  #369 (line in Coconut source)


else:  #366 (line in Coconut source)
    @_coconut_tco  #366 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'Inline', "return": 'Inline'})  #366 (line in Coconut source)
    def _without_note(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #366 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #366 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #366 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #366 (line in Coconut source)
        if not _coconut_match_check_7:  #368 (line in Coconut source)
            if _coconut_match_args_len == 1:  #368 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0]  #368 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, Note if TYPE_CHECKING or _coconut_type(Note) is _coconut_type else _coconut_checkable(Note)):  #368 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, Note, 'Note', 1)  # type: _coconut_matched_fields  #368 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #368 (line in Coconut source)
                        if not _coconut_match_kwargs:  #368 (line in Coconut source)
                            _coconut_match_check_7 = True  #368 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_48 is None:  #368 (line in Coconut source)
                        _coconut_match_check_7 = None  #368 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_47, Note, 'Note', 1, ())  #368 (line in Coconut source)
            if _coconut_match_check_7:  #368 (line in Coconut source)

                return _coconut_tail_call_of(Str)("")  #368 (line in Coconut source)

        if not _coconut_match_check_7:  #369 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #369 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #369 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_49  #369 (line in Coconut source)
                if not _coconut_match_kwargs:  #369 (line in Coconut source)
                    _coconut_match_check_7 = True  #369 (line in Coconut source)
            if _coconut_match_check_7:  #369 (line in Coconut source)
                x = _coconut_match_set_name_x  #369 (line in Coconut source)

                return x  #369 (line in Coconut source)



        if not _coconut_match_check_7:  #366 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _without_note', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_4)  #366 (line in Coconut source)




if TYPE_CHECKING:  #372 (line in Coconut source)
    @_coconut_tco  #372 (line in Coconut source)
    def _simple(x: Inline) -> Inline:  #372 (line in Coconut source)
        """Without what toPlainText has something else for: notes, quotes, and emoji."""  #372 (line in Coconut source)

        _coconut_case_fields_11 = _coconut_match_fields(None, Note, 'Note', 1)  # type: _coconut_matched_fields  #375 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Quoted, 'Quoted', 2)  # type: _coconut_matched_fields  #376 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, SingleQuote, 'SingleQuote', 0)  # type: _coconut_matched_fields  #376 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, Quoted, 'Quoted', 2)  # type: _coconut_matched_fields  #377 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, DoubleQuote, 'DoubleQuote', 0)  # type: _coconut_matched_fields  #377 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, Span, 'Span', 2)  # type: _coconut_matched_fields  #378 (line in Coconut source)
        if _coconut.isinstance(x, Note):  #375 (line in Coconut source)
            return Str("")  #375 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(SingleQuote, _coconut.typing.cast(SingleQuote, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #376 (line in Coconut source)
        if _coconut.isinstance(x, Quoted) and _coconut.bool():  #376 (line in Coconut source)
            _coconut_case_item_17 = _coconut.data_fields_tuple(_coconut.fields_of(Quoted)(x))[0]  #376 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_17, _coconut_case_instance_0)  #376 (line in Coconut source)
            _coconut_case_xs_5 = _coconut.data_fields_tuple(_coconut.fields_of(Quoted)(x))[1]  #376 (line in Coconut source)
            return Span(nullAttr, [Str("‘"), *_coconut_case_xs_5, Str("’")])  #376 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(DoubleQuote, _coconut.typing.cast(DoubleQuote, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #377 (line in Coconut source)
        if _coconut.isinstance(x, Quoted) and _coconut.bool():  #377 (line in Coconut source)
            _coconut_case_item_18 = _coconut.data_fields_tuple(_coconut.fields_of(Quoted)(x))[0]  #377 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_18, _coconut_case_instance_1)  #377 (line in Coconut source)
            _coconut_case_xs_6 = _coconut.data_fields_tuple(_coconut.fields_of(Quoted)(x))[1]  #377 (line in Coconut source)
            return Span(nullAttr, [Str("“"), *_coconut_case_xs_6, Str("”")])  #377 (line in Coconut source)
        if _coconut.isinstance(x, Span) and _coconut.bool():  #378 (line in Coconut source)
            _coconut_case_item_19 = _coconut.data_fields_tuple(_coconut.fields_of(Span)(x))[0]  #378 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_19, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_19, (_coconut.str, _coconut.bytes))  #378 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_19) == 3  #378 (line in Coconut source)
            _coconut_case_item_20 = _coconut_case_item_19[0]  # pyright: ignore[reportGeneralTypeIssues]  #378 (line in Coconut source)
            assert _coconut_case_item_20 == ""  #378 (line in Coconut source)
            _coconut_case_item_21 = _coconut_case_item_19[1]  # pyright: ignore[reportGeneralTypeIssues]  #378 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_21, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_21, (_coconut.str, _coconut.bytes))  #378 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_21) == 1  #378 (line in Coconut source)
            _coconut_case_item_22 = _coconut_case_item_21[0]  # pyright: ignore[reportGeneralTypeIssues]  #378 (line in Coconut source)
            assert _coconut_case_item_22 == "emoji"  #378 (line in Coconut source)
            _coconut_case_item_23 = _coconut_case_item_19[2]  # pyright: ignore[reportGeneralTypeIssues]  #378 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_23, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_23, (_coconut.str, _coconut.bytes))  #378 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_23) == 1  #378 (line in Coconut source)
            _coconut_case_item_24 = _coconut_case_item_23[0]  # pyright: ignore[reportGeneralTypeIssues]  #378 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_24, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_24, (_coconut.str, _coconut.bytes))  #378 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_24) == 2  #378 (line in Coconut source)
            _coconut_case_item_25 = _coconut_case_item_24[0]  # pyright: ignore[reportGeneralTypeIssues]  #378 (line in Coconut source)
            assert _coconut_case_item_25 == "data-emoji"  #378 (line in Coconut source)
            name = _coconut_case_item_24[1]  # pyright: ignore[reportGeneralTypeIssues]  #378 (line in Coconut source)
            return Str(f":{name}:")  #378 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #379 (line in Coconut source)
        return _coconut_case_x_2  #379 (line in Coconut source)


else:  #372 (line in Coconut source)
    @_coconut_tco  #372 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'Inline', "return": 'Inline'})  #372 (line in Coconut source)
    def _simple(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #372 (line in Coconut source)
        """Without what toPlainText has something else for: notes, quotes, and emoji."""  #372 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #372 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #372 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #372 (line in Coconut source)
        if not TYPE_CHECKING:  #372 (line in Coconut source)
            _coconut_match_temp_50 = _coconut_sentinel  #372 (line in Coconut source)
        if not _coconut_match_check_8:  #375 (line in Coconut source)
            if _coconut_match_args_len == 1:  #375 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #375 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, Note if TYPE_CHECKING or _coconut_type(Note) is _coconut_type else _coconut_checkable(Note)):  #375 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_51, Note, 'Note', 1)  # type: _coconut_matched_fields  #375 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #375 (line in Coconut source)
                        if not _coconut_match_kwargs:  #375 (line in Coconut source)
                            _coconut_match_check_8 = True  #375 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_52 is None:  #375 (line in Coconut source)
                        _coconut_match_check_8 = None  #375 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_51, Note, 'Note', 1, ())  #375 (line in Coconut source)
            if _coconut_match_check_8:  #375 (line in Coconut source)

                return _coconut_tail_call_of(Str)("")  #375 (line in Coconut source)

        if not _coconut_match_check_8:  #376 (line in Coconut source)
            if not TYPE_CHECKING:  #376 (line in Coconut source)
                _coconut_case_fact_3 = (_coconut.isinstance(_coconut_match_args[0], Quoted if TYPE_CHECKING or _coconut_type(Quoted) is _coconut_type else _coconut_checkable(Quoted))) if _coconut_match_args_len == 1 else False  #376 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3:  #376 (line in Coconut source)
                if _coconut_match_args_len == 1:  #376 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[0]  #376 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_53, Quoted if TYPE_CHECKING or _coconut_type(Quoted) is _coconut_type else _coconut_checkable(Quoted))):  #376 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_53, Quoted, 'Quoted', 2)  # type: _coconut_matched_fields  #376 (line in Coconut source)
                        if _coconut_match_temp_50 is not None:  #376 (line in Coconut source)
                            _coconut_match_temp_54 = _coconut_match_temp_50[0]  #376 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_50[1]  #376 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_54, SingleQuote if TYPE_CHECKING or _coconut_type(SingleQuote) is _coconut_type else _coconut_checkable(SingleQuote)):  #376 (line in Coconut source)
                                _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_54, SingleQuote, 'SingleQuote', 0)  # type: _coconut_matched_fields  #376 (line in Coconut source)
                                if _coconut_match_temp_55 is not None:  #376 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #376 (line in Coconut source)
                                        _coconut_match_check_8 = True  #376 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_55 is None:  #376 (line in Coconut source)
                                    _coconut_match_check_8 = None  #376 (line in Coconut source)
                                    _coconut_match_left_out_5 = (_coconut_match_temp_54, SingleQuote, 'SingleQuote', 0, ())  #376 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_50 is None:  #376 (line in Coconut source)
                            _coconut_match_check_8 = None  #376 (line in Coconut source)
                            _coconut_match_left_out_5 = (_coconut_match_temp_53, Quoted, 'Quoted', 2, ())  #376 (line in Coconut source)
                if _coconut_match_check_8:  #376 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #376 (line in Coconut source)

                    return _coconut_tail_call_of(Span)(nullAttr, [Str("‘"), *xs, Str("’")])  #376 (line in Coconut source)

        if not _coconut_match_check_8:  #377 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3:  #377 (line in Coconut source)
                if _coconut_match_args_len == 1:  #377 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[0]  #377 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_56, Quoted if TYPE_CHECKING or _coconut_type(Quoted) is _coconut_type else _coconut_checkable(Quoted))):  #377 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_56, Quoted, 'Quoted', 2) if TYPE_CHECKING or _coconut_match_temp_50 is not _coconut_match_temp_56 else _coconut_match_temp_56  # type: _coconut_matched_fields  #377 (line in Coconut source)
                        if _coconut_match_temp_57 is not None:  #377 (line in Coconut source)
                            _coconut_match_temp_58 = _coconut_match_temp_57[0]  #377 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_57[1]  #377 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_58, DoubleQuote if TYPE_CHECKING or _coconut_type(DoubleQuote) is _coconut_type else _coconut_checkable(DoubleQuote)):  #377 (line in Coconut source)
                                _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_58, DoubleQuote, 'DoubleQuote', 0)  # type: _coconut_matched_fields  #377 (line in Coconut source)
                                if _coconut_match_temp_59 is not None:  #377 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #377 (line in Coconut source)
                                        _coconut_match_check_8 = True  #377 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_59 is None:  #377 (line in Coconut source)
                                    _coconut_match_check_8 = None  #377 (line in Coconut source)
                                    _coconut_match_left_out_5 = (_coconut_match_temp_58, DoubleQuote, 'DoubleQuote', 0, ())  #377 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_57 is None:  #377 (line in Coconut source)
                            _coconut_match_check_8 = None  #377 (line in Coconut source)
                            _coconut_match_left_out_5 = (_coconut_match_temp_56, Quoted, 'Quoted', 2, ())  #377 (line in Coconut source)
                if _coconut_match_check_8:  #377 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #377 (line in Coconut source)

                    return _coconut_tail_call_of(Span)(nullAttr, [Str("“"), *xs, Str("”")])  #377 (line in Coconut source)

        if not _coconut_match_check_8:  #378 (line in Coconut source)
            if _coconut_match_args_len == 1:  #378 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #378 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, Span if TYPE_CHECKING or _coconut_type(Span) is _coconut_type else _coconut_checkable(Span)):  #378 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_60, Span, 'Span', 2)  # type: _coconut_matched_fields  #378 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #378 (line in Coconut source)
                        _coconut_match_temp_62 = _coconut_match_temp_61[0]  #378 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_62, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_62, _coconut.list) or _coconut.isinstance(_coconut_match_temp_62, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_62, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_62) == 3) and (_coconut_match_temp_62[0] == ""):  #378 (line in Coconut source)
                            _coconut_match_temp_63 = _coconut_match_temp_62[1]  #378 (line in Coconut source)
                            _coconut_match_temp_64 = _coconut_match_temp_62[2]  #378 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_63, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_63, _coconut.list) or _coconut.isinstance(_coconut_match_temp_63, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_63, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_63) == 1) and (_coconut_match_temp_63[0] == "emoji") and ((_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list) or _coconut.isinstance(_coconut_match_temp_64, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_64, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_64) == 1):  #378 (line in Coconut source)
                                _coconut_match_temp_65 = _coconut_match_temp_64[0]  #378 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list) or _coconut.isinstance(_coconut_match_temp_65, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_65, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_65) == 2) and (_coconut_match_temp_65[0] == "data-emoji"):  #378 (line in Coconut source)
                                    _coconut_match_set_name_name = _coconut_match_temp_65[1]  #378 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #378 (line in Coconut source)
                                        _coconut_match_check_8 = True  #378 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_61 is None:  #378 (line in Coconut source)
                        _coconut_match_check_8 = None  #378 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_60, Span, 'Span', 2, ())  #378 (line in Coconut source)
            if _coconut_match_check_8:  #378 (line in Coconut source)
                name = _coconut_match_set_name_name  #378 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_62, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_62, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_62, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_63, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_63, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_63, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_64, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_65, _coconut.str_like_types)):  #378 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Span(("", ["emoji"], [("data-emoji", name)]), _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #378 (line in Coconut source)

                return _coconut_tail_call_of(Str)(f":{name}:")  #378 (line in Coconut source)

        if not _coconut_match_check_8:  #379 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #379 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #379 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_66  #379 (line in Coconut source)
                if not _coconut_match_kwargs:  #379 (line in Coconut source)
                    _coconut_match_check_8 = True  #379 (line in Coconut source)
            if _coconut_match_check_8:  #379 (line in Coconut source)
                x = _coconut_match_set_name_x  #379 (line in Coconut source)

                return x  #379 (line in Coconut source)



        if not _coconut_match_check_8:  #372 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _simple', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_8 is None and _coconut_match_left_out_5)  #372 (line in Coconut source)




if TYPE_CHECKING:  #382 (line in Coconut source)
    def _own_text(x: Inline) -> str:  #382 (line in Coconut source)
        """The text that's directly in something."""  #382 (line in Coconut source)

        _coconut_case_fields_17 = _coconut_match_fields(None, Space, 'Space', 0)  # type: _coconut_matched_fields  #385 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, SoftBreak, 'SoftBreak', 0)  # type: _coconut_matched_fields  #385 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, LineBreak, 'LineBreak', 0)  # type: _coconut_matched_fields  #385 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, Str, 'Str', 1)  # type: _coconut_matched_fields  #386 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, Code, 'Code', 2)  # type: _coconut_matched_fields  #387 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, Math, 'Math', 2)  # type: _coconut_matched_fields  #388 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, RawInline, 'RawInline', 2)  # type: _coconut_matched_fields  #389 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Space, _coconut.typing.cast(Space, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #385 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(SoftBreak, _coconut.typing.cast(SoftBreak, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #385 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(LineBreak, _coconut.typing.cast(LineBreak, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #385 (line in Coconut source)
        if (_coconut.is_instance(x, _coconut_case_instance_2) or _coconut.is_instance(x, _coconut_case_instance_3) or _coconut.is_instance(x, _coconut_case_instance_4)):  #385 (line in Coconut source)
            return " "  #385 (line in Coconut source)
        if _coconut.isinstance(x, Str):  #386 (line in Coconut source)
            _coconut_case_s_0 = _coconut.data_fields_tuple(_coconut.fields_of(Str)(x))[0]  #386 (line in Coconut source)
            return _coconut_case_s_0  #386 (line in Coconut source)
        if _coconut.isinstance(x, Code):  #387 (line in Coconut source)
            _coconut_case_s_1 = _coconut.data_fields_tuple(_coconut.fields_of(Code)(x))[1]  #387 (line in Coconut source)
            return _coconut_case_s_1  #387 (line in Coconut source)
        if _coconut.isinstance(x, Math):  #388 (line in Coconut source)
            _coconut_case_s_2 = _coconut.data_fields_tuple(_coconut.fields_of(Math)(x))[1]  #388 (line in Coconut source)
            return _coconut_case_s_2  #388 (line in Coconut source)
        if _coconut.isinstance(x, RawInline):  #389 (line in Coconut source)
            form = _coconut.data_fields_tuple(_coconut.fields_of(RawInline)(x))[0]  #389 (line in Coconut source)
            _coconut_case_s_3 = _coconut.data_fields_tuple(_coconut.fields_of(RawInline)(x))[1]  #389 (line in Coconut source)
            if form == Format("html") and _coconut_case_s_3.startswith("<br"):  #389 (line in Coconut source)
                return " "  #389 (line in Coconut source)
        return ""  #390 (line in Coconut source)


else:  #382 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'Inline', "return": 'str'})  #382 (line in Coconut source)
    def _own_text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #382 (line in Coconut source)
        """The text that's directly in something."""  #382 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #382 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #382 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #382 (line in Coconut source)
        if not _coconut_match_check_9:  #385 (line in Coconut source)
            if _coconut_match_args_len == 1:  #385 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0]  #385 (line in Coconut source)
                if not _coconut_match_kwargs:  #385 (line in Coconut source)
                    _coconut_match_check_9 = True  #385 (line in Coconut source)
            if _coconut_match_check_9:  #385 (line in Coconut source)
                _coconut_match_check_9 = False  #385 (line in Coconut source)
                if not _coconut_match_check_9:  #385 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_67, Space if TYPE_CHECKING or _coconut_type(Space) is _coconut_type else _coconut_checkable(Space)):  #385 (line in Coconut source)
                        _coconut_match_temp_68 = _coconut_match_fields(_coconut_match_temp_67, Space, 'Space', 0)  # type: _coconut_matched_fields  #385 (line in Coconut source)
                        if _coconut_match_temp_68 is not None:  #385 (line in Coconut source)
                            _coconut_match_check_9 = True  #385 (line in Coconut source)

                if not _coconut_match_check_9:  #385 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_temp_67  #385 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_69, SoftBreak if TYPE_CHECKING or _coconut_type(SoftBreak) is _coconut_type else _coconut_checkable(SoftBreak)):  #385 (line in Coconut source)
                        _coconut_match_temp_70 = _coconut_match_fields(_coconut_match_temp_69, SoftBreak, 'SoftBreak', 0)  # type: _coconut_matched_fields  #385 (line in Coconut source)
                        if _coconut_match_temp_70 is not None:  #385 (line in Coconut source)
                            _coconut_match_check_9 = True  #385 (line in Coconut source)

                if not _coconut_match_check_9:  #385 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_temp_67  #385 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_71, LineBreak if TYPE_CHECKING or _coconut_type(LineBreak) is _coconut_type else _coconut_checkable(LineBreak)):  #385 (line in Coconut source)
                        _coconut_match_temp_72 = _coconut_match_fields(_coconut_match_temp_71, LineBreak, 'LineBreak', 0)  # type: _coconut_matched_fields  #385 (line in Coconut source)
                        if _coconut_match_temp_72 is not None:  #385 (line in Coconut source)
                            _coconut_match_check_9 = True  #385 (line in Coconut source)

            if _coconut_match_check_9:  #385 (line in Coconut source)

                return " "  #385 (line in Coconut source)

        if not _coconut_match_check_9:  #386 (line in Coconut source)
            if _coconut_match_args_len == 1:  #386 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0]  #386 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_73, Str if TYPE_CHECKING or _coconut_type(Str) is _coconut_type else _coconut_checkable(Str)):  #386 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_fields(_coconut_match_temp_73, Str, 'Str', 1)  # type: _coconut_matched_fields  #386 (line in Coconut source)
                    if _coconut_match_temp_74 is not None:  #386 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_74[0]  #386 (line in Coconut source)
                        if not _coconut_match_kwargs:  #386 (line in Coconut source)
                            _coconut_match_check_9 = True  #386 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_74 is None:  #386 (line in Coconut source)
                        _coconut_match_check_9 = None  #386 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_73, Str, 'Str', 1, ())  #386 (line in Coconut source)
            if _coconut_match_check_9:  #386 (line in Coconut source)
                s = _coconut_match_set_name_s  #386 (line in Coconut source)

                return s  #386 (line in Coconut source)

        if not _coconut_match_check_9:  #387 (line in Coconut source)
            if _coconut_match_args_len == 1:  #387 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0]  #387 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_75, Code if TYPE_CHECKING or _coconut_type(Code) is _coconut_type else _coconut_checkable(Code)):  #387 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_fields(_coconut_match_temp_75, Code, 'Code', 2)  # type: _coconut_matched_fields  #387 (line in Coconut source)
                    if _coconut_match_temp_76 is not None:  #387 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_76[1]  #387 (line in Coconut source)
                        if not _coconut_match_kwargs:  #387 (line in Coconut source)
                            _coconut_match_check_9 = True  #387 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_76 is None:  #387 (line in Coconut source)
                        _coconut_match_check_9 = None  #387 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_75, Code, 'Code', 2, ())  #387 (line in Coconut source)
            if _coconut_match_check_9:  #387 (line in Coconut source)
                s = _coconut_match_set_name_s  #387 (line in Coconut source)

                return s  #387 (line in Coconut source)

        if not _coconut_match_check_9:  #388 (line in Coconut source)
            if _coconut_match_args_len == 1:  #388 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[0]  #388 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_77, Math if TYPE_CHECKING or _coconut_type(Math) is _coconut_type else _coconut_checkable(Math)):  #388 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_fields(_coconut_match_temp_77, Math, 'Math', 2)  # type: _coconut_matched_fields  #388 (line in Coconut source)
                    if _coconut_match_temp_78 is not None:  #388 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_78[1]  #388 (line in Coconut source)
                        if not _coconut_match_kwargs:  #388 (line in Coconut source)
                            _coconut_match_check_9 = True  #388 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_78 is None:  #388 (line in Coconut source)
                        _coconut_match_check_9 = None  #388 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_77, Math, 'Math', 2, ())  #388 (line in Coconut source)
            if _coconut_match_check_9:  #388 (line in Coconut source)
                s = _coconut_match_set_name_s  #388 (line in Coconut source)

                return s  #388 (line in Coconut source)

        if not _coconut_match_check_9:  #389 (line in Coconut source)
            if _coconut_match_args_len == 1:  #389 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0]  #389 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_79, RawInline if TYPE_CHECKING or _coconut_type(RawInline) is _coconut_type else _coconut_checkable(RawInline)):  #389 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_fields(_coconut_match_temp_79, RawInline, 'RawInline', 2)  # type: _coconut_matched_fields  #389 (line in Coconut source)
                    if _coconut_match_temp_80 is not None:  #389 (line in Coconut source)
                        _coconut_match_set_name_form = _coconut_match_temp_80[0]  #389 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_80[1]  #389 (line in Coconut source)
                        if not _coconut_match_kwargs:  #389 (line in Coconut source)
                            _coconut_match_check_9 = True  #389 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_80 is None:  #389 (line in Coconut source)
                        _coconut_match_check_9 = None  #389 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_79, RawInline, 'RawInline', 2, ())  #389 (line in Coconut source)
            if _coconut_match_check_9:  #389 (line in Coconut source)
                form = _coconut_match_set_name_form  #389 (line in Coconut source)
                s = _coconut_match_set_name_s  #389 (line in Coconut source)
                if form == Format("html") and s.startswith("<br"):  #389 (line in Coconut source)

                    return " "  #389 (line in Coconut source)
                else:  #389 (line in Coconut source)
                    _coconut_match_check_9 = False  #389 (line in Coconut source)

        if not _coconut_match_check_9:  #390 (line in Coconut source)
            if _coconut_match_args_len == 1:  #390 (line in Coconut source)
                if not _coconut_match_kwargs:  #390 (line in Coconut source)
                    _coconut_match_check_9 = True  #390 (line in Coconut source)
            if _coconut_match_check_9:  #390 (line in Coconut source)

                return ""  #390 (line in Coconut source)



        if not _coconut_match_check_9:  #382 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _own_text', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_9 is None and _coconut_match_left_out_6)  #382 (line in Coconut source)




def _plain_text(xs: T.Any) -> str:  #393 (line in Coconut source)
    return "".join(  #393 (line in Coconut source)
        query(Inline, lambda x: [_own_text(x),], walk(Inline, _simple, xs)) if xs else [])  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain_text)  #393 (line in Coconut source)


__all__ = ["Cm", "RangedCm"]  #398 (line in Coconut source)
