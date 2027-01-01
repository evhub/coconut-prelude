#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa4c55598

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Text/DocLayout/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.DocLayout (the doclayout package): a prettyprinter for text that's made to
be wrapped, such as Markdown, with blocks that go next to each other. Pandoc's
writers and templates are made with it:
    from prelude import operator <>, nothing, Just
    from prelude.Text.DocLayout import operator <+>, hang, hsep, prefixed, render, text
    words = hsep(["hello", "there", "this", "is", "a", "test"])
    render(Just(10), words) == "hello\\nthere this\\nis a test"
    render(nothing, prefixed("> ", text("foo") <+> "bar")) == "> foo bar"
    render(Just(12), hang(2, "- ", words)) == "- hello\\n  there this\\n  is a test"
Wherever a Doc goes, a string can too, as with Haskell's OverloadedStrings.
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.deriving import deriving  #16 (line in Coconut source)
from prelude.base.deriving import Ord  #16 (line in Coconut source)
from prelude.base.deriving import Read  #16 (line in Coconut source)
from prelude.base.foldable import maximum  #17 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import Nothing  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import baseFont  #19 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import BG  #19 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import Black  #19 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import Blue  #19 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import Bold  #19 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import Color8  #19 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import Cyan  #19 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import FG  #19 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import Font  #19 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import Green  #19 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import Italic  #19 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import Magenta  #19 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import RBackground  #19 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import Red  #19 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import renderFont  #19 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import renderOSC8  #19 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import RForeground  #19 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import RShape  #19 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import RStrikeout  #19 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import RUnderline  #19 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import RWeight  #19 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import Struck  #19 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import StyleReq  #19 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import ULSingle  #19 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import White  #19 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import Yellow  #19 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import _coconut_op_U7e_U3e  #19 (line in Coconut source)
from prelude.Text.DocLayout.Attributed import Attr  #48 (line in Coconut source)
from prelude.Text.DocLayout.Attributed import Attributed  #48 (line in Coconut source)
from prelude.Text.DocLayout.Attributed import fromList as _fromList  #48 (line in Coconut source)
from prelude.Text.DocLayout.Attributed import Link  #48 (line in Coconut source)
from prelude.Text.DocLayout.Attributed import singleton as _singleton  #48 (line in Coconut source)
from prelude.Text.DocLayout.Width import charWidth  #55 (line in Coconut source)
from prelude.Text.DocLayout.Width import isEmojiVariation  #55 (line in Coconut source)
from prelude.Text.DocLayout.Width import isSkinToneModifier  #55 (line in Coconut source)
from prelude.Text.DocLayout.Width import isZWJ  #55 (line in Coconut source)
from prelude.Text.DocLayout.Width import realLength  #55 (line in Coconut source)
from prelude.Text.DocLayout.Width import realLengthNarrowContext  #55 (line in Coconut source)
from prelude.Text.DocLayout.Width import realLengthWideContext  #55 (line in Coconut source)


@deriving(Ord, Read)  #66 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Doc'))  #67 (line in Coconut source)
class _coconut_union_Doc(_coconut.union_base):  #67 (line in Coconut source)
    """
    data Doc a
      = Text Int a                    -- text, and how wide it is
      | Block Int [Attributed a]      -- lines, in a column that wide
      | VFill Int a                   -- text that's repeated on each line of the
                                      --  blocks next to it
      | CookedText Int (Attributed a) -- text that's been laid out already
      | Prefixed Text (Doc a)         -- each line with something before it
      | BeforeNonBlank (Doc a)        -- only there if what's next isn't blank
      | Flush (Doc a)                 -- without the prefixes around it
      | BreakingSpace                 -- a space, or the end of a line
      | AfterBreak Text               -- only there at the start of a line
      | CarriageReturn                -- a newline, unless a line has just started
      | NewLine
      | BlankLines Int                -- at least that many blank lines
      | Concat (Doc a) (Doc a)
      | Styled StyleReq (Doc a)
      | Linked Text (Doc a)
      | Empty
    """  #87 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    if TYPE_CHECKING:  #67 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Text], _coconut.typing.Type[Block], _coconut.typing.Type[VFill], _coconut.typing.Type[CookedText], _coconut.typing.Type[Prefixed], _coconut.typing.Type[BeforeNonBlank], _coconut.typing.Type[Flush], _coconut.typing.Type[BreakingSpace], _coconut.typing.Type[AfterBreak], _coconut.typing.Type[CarriageReturn], _coconut.typing.Type[NewLine], _coconut.typing.Type[BlankLines], _coconut.typing.Type[Concat], _coconut.typing.Type[Styled], _coconut.typing.Type[Linked], _coconut.typing.Type[Empty]], ...]]'  #67 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Doc]]'  #67 (line in Coconut source)
    else:  #67 (line in Coconut source)
        _coconut_union_variants = ('Text', 'Block', 'VFill', 'CookedText', 'Prefixed', 'BeforeNonBlank', 'Flush', 'BreakingSpace', 'AfterBreak', 'CarriageReturn', 'NewLine', 'BlankLines', 'Concat', 'Styled', 'Linked', 'Empty')  #67 (line in Coconut source)

    @_coconut_tco  #105 (line in Coconut source)
    def __mappend__(self: Doc, other: _coconut.typing.Union[Doc, str]) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #105 (line in Coconut source)
        return _coconut_tail_call_of(_join)(self, _doc(other))  #105 (line in Coconut source)


    @staticmethod  #107 (line in Coconut source)
    def __mempty__() -> Doc:  #108 (line in Coconut source)
        return Empty()  #108 (line in Coconut source)

    # (it's only ever a functor from text to text)

    @_coconut_tco  #111 (line in Coconut source)
    def __fmap__(self: Doc, func: _coconut.typing.Callable[[str], str]) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #111 (line in Coconut source)
        return _coconut_tail_call_of(_map_parts)(_coconut_partial(_map_text, func), self)  #111 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #113 (line in Coconut source)
    def __add__(self: Doc, other: T.Any) -> Doc:  # type: ignore[override]  # pyright: ignore[reportGeneralTypeIssues]  #113 (line in Coconut source)
        return _coconut_tail_call_of(_join)(self, _doc(other))  # type: ignore[override]  #113 (line in Coconut source)


    @_coconut_tco  #115 (line in Coconut source)
    def __radd__(self: Doc, other: T.Any) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #115 (line in Coconut source)
        return _coconut_tail_call_of(_join)(_doc(other), self)  #115 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #67 (line in Coconut source)
class Text(_coconut_union_Doc, _coconut.NamedTuple("Text", [("width", 'int'), ("text", 'str')]), _coconut.union_variant):  #88 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('width', 'text')  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        width: int  #88 (line in Coconut source)
        text: str  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (width, text,) = _coconut.data_field_getters(2)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('width', 'text'))  #88 (line in Coconut source)
class Block(_coconut_union_Doc, _coconut.NamedTuple("Block", [("width", 'int'), ("lines", '_coconut.typing.Sequence[Attributed]')]), _coconut.union_variant):  #89 (line in Coconut source)
    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ('width', 'lines')  #89 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        width: int  #89 (line in Coconut source)
        lines: _coconut.typing.Sequence[Attributed]  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (width, lines,) = _coconut.data_field_getters(2)  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('width', 'lines'))  #89 (line in Coconut source)
class VFill(_coconut_union_Doc, _coconut.NamedTuple("VFill", [("width", 'int'), ("text", 'str')]), _coconut.union_variant):  #90 (line in Coconut source)
    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ('width', 'text')  #90 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        width: int  #90 (line in Coconut source)
        text: str  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (width, text,) = _coconut.data_field_getters(2)  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('width', 'text'))  #90 (line in Coconut source)
class CookedText(_coconut_union_Doc, _coconut.NamedTuple("CookedText", [("width", 'int'), ("cooked", 'Attributed')]), _coconut.union_variant):  #91 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('width', 'cooked')  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        width: int  #91 (line in Coconut source)
        cooked: Attributed  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (width, cooked,) = _coconut.data_field_getters(2)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('width', 'cooked'))  #91 (line in Coconut source)
class Prefixed(_coconut_union_Doc, _coconut.NamedTuple("Prefixed", [("prefix", 'str'), ("doc", 'Doc')]), _coconut.union_variant):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('prefix', 'doc')  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        prefix: str  #92 (line in Coconut source)
        doc: Doc  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prefix, doc,) = _coconut.data_field_getters(2)  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prefix', 'doc'))  #92 (line in Coconut source)
class BeforeNonBlank(_coconut_union_Doc, _coconut.NamedTuple("BeforeNonBlank", [("doc", 'Doc')]), _coconut.union_variant):  #93 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ('doc',)  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        doc: Doc  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (doc,) = _coconut.data_field_getters(1)  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('doc',))  #93 (line in Coconut source)
class Flush(_coconut_union_Doc, _coconut.NamedTuple("Flush", [("doc", 'Doc')]), _coconut.union_variant):  #94 (line in Coconut source)
    __slots__ = ()  #94 (line in Coconut source)
    _coconut_is_data = True  #94 (line in Coconut source)
    __match_args__ = ('doc',)  #94 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #94 (line in Coconut source)
    def __eq__(self, other):  #94 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #94 (line in Coconut source)
    def __hash__(self):  #94 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        doc: Doc  #94 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #94 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #94 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #94 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #94 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #94 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (doc,) = _coconut.data_field_getters(1)  #94 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #94 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('doc',))  #94 (line in Coconut source)
class BreakingSpace(_coconut_union_Doc, _coconut.collections.namedtuple("BreakingSpace", ()), _coconut.union_variant):  #95 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ()  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)

class AfterBreak(_coconut_union_Doc, _coconut.NamedTuple("AfterBreak", [("text", 'str')]), _coconut.union_variant):  #96 (line in Coconut source)
    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('text',)  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        text: str  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #96 (line in Coconut source)
class CarriageReturn(_coconut_union_Doc, _coconut.collections.namedtuple("CarriageReturn", ()), _coconut.union_variant):  #97 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ()  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)

class NewLine(_coconut_union_Doc, _coconut.collections.namedtuple("NewLine", ()), _coconut.union_variant):  #98 (line in Coconut source)
    __slots__ = ()  #98 (line in Coconut source)
    _coconut_is_data = True  #98 (line in Coconut source)
    __match_args__ = ()  #98 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #98 (line in Coconut source)
    def __eq__(self, other):  #98 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #98 (line in Coconut source)
    def __hash__(self):  #98 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #98 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #98 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #98 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #98 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #98 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #98 (line in Coconut source)

class BlankLines(_coconut_union_Doc, _coconut.NamedTuple("BlankLines", [("lines", 'int')]), _coconut.union_variant):  #99 (line in Coconut source)
    __slots__ = ()  #99 (line in Coconut source)
    _coconut_is_data = True  #99 (line in Coconut source)
    __match_args__ = ('lines',)  #99 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #99 (line in Coconut source)
    def __eq__(self, other):  #99 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #99 (line in Coconut source)
    def __hash__(self):  #99 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #99 (line in Coconut source)
    if not TYPE_CHECKING:  #99 (line in Coconut source)
        lines: int  #99 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #99 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #99 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #99 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #99 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #99 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lines,) = _coconut.data_field_getters(1)  #99 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #99 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lines',))  #99 (line in Coconut source)
class Concat(_coconut_union_Doc, _coconut.NamedTuple("Concat", [("before", 'Doc'), ("after", 'Doc')]), _coconut.union_variant):  #100 (line in Coconut source)
    __slots__ = ()  #100 (line in Coconut source)
    _coconut_is_data = True  #100 (line in Coconut source)
    __match_args__ = ('before', 'after')  #100 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #100 (line in Coconut source)
    def __eq__(self, other):  #100 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #100 (line in Coconut source)
    def __hash__(self):  #100 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #100 (line in Coconut source)
    if not TYPE_CHECKING:  #100 (line in Coconut source)
        before: Doc  #100 (line in Coconut source)
        after: Doc  #100 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #100 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #100 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #100 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #100 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #100 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (before, after,) = _coconut.data_field_getters(2)  #100 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #100 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('before', 'after'))  #100 (line in Coconut source)
class Styled(_coconut_union_Doc, _coconut.NamedTuple("Styled", [("style", 'StyleReq'), ("doc", 'Doc')]), _coconut.union_variant):  #101 (line in Coconut source)
    __slots__ = ()  #101 (line in Coconut source)
    _coconut_is_data = True  #101 (line in Coconut source)
    __match_args__ = ('style', 'doc')  #101 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #101 (line in Coconut source)
    def __eq__(self, other):  #101 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #101 (line in Coconut source)
    def __hash__(self):  #101 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #101 (line in Coconut source)
    if not TYPE_CHECKING:  #101 (line in Coconut source)
        style: StyleReq  #101 (line in Coconut source)
        doc: Doc  #101 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #101 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #101 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #101 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #101 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #101 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (style, doc,) = _coconut.data_field_getters(2)  #101 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #101 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('style', 'doc'))  #101 (line in Coconut source)
class Linked(_coconut_union_Doc, _coconut.NamedTuple("Linked", [("target", 'str'), ("doc", 'Doc')]), _coconut.union_variant):  #102 (line in Coconut source)
    __slots__ = ()  #102 (line in Coconut source)
    _coconut_is_data = True  #102 (line in Coconut source)
    __match_args__ = ('target', 'doc')  #102 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #102 (line in Coconut source)
    def __eq__(self, other):  #102 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #102 (line in Coconut source)
    def __hash__(self):  #102 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #102 (line in Coconut source)
    if not TYPE_CHECKING:  #102 (line in Coconut source)
        target: str  #102 (line in Coconut source)
        doc: Doc  #102 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #102 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #102 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #102 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #102 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #102 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (target, doc,) = _coconut.data_field_getters(2)  #102 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #102 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('target', 'doc'))  #102 (line in Coconut source)
class Empty(_coconut_union_Doc, _coconut.collections.namedtuple("Empty", ()), _coconut.union_variant):  #103 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ()  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)

if TYPE_CHECKING:  #67 (line in Coconut source)
    Doc: _coconut.typing.TypeAlias = Text | Block | VFill | CookedText | Prefixed | BeforeNonBlank | Flush | BreakingSpace | AfterBreak | CarriageReturn | NewLine | BlankLines | Concat | Styled | Linked | Empty  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    _coconut_union_Doc.__union_variants__ = (Text, Block, VFill, CookedText, Prefixed, BeforeNonBlank, Flush, BreakingSpace, AfterBreak, CarriageReturn, NewLine, BlankLines, Concat, Styled, Linked, Empty)  #67 (line in Coconut source)
    _coconut_union_Doc.__union__ = _coconut_union_Doc  #67 (line in Coconut source)
    Doc = _coconut_union_Doc  #67 (line in Coconut source)

if TYPE_CHECKING:  #118 (line in Coconut source)
    def _join(x: Doc, y: Doc) -> Doc:  #118 (line in Coconut source)

        if _coconut.isinstance(y, Empty):  #120 (line in Coconut source)
            return x  #120 (line in Coconut source)
        if _coconut.isinstance(x, Empty):  #121 (line in Coconut source)
            return y  #121 (line in Coconut source)
        return Concat(x, y)  #122 (line in Coconut source)


else:  #118 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'Doc', "y": 'Doc', "return": 'Doc'})  #118 (line in Coconut source)
    def _join(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #118 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #118 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #118 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #118 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #118 (line in Coconut source)
        if not _coconut_match_check_0:  #120 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #120 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #120 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Empty):  #120 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, Empty, 'Empty', 0)  #120 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_0 = True  #120 (line in Coconut source)
            if _coconut_match_check_0:  #120 (line in Coconut source)
                x = _coconut_match_set_name_x  #120 (line in Coconut source)

                return x  #120 (line in Coconut source)

        if not _coconut_match_check_0:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #121 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #121 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #121 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Empty):  #121 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_2, Empty, 'Empty', 0)  #121 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_3  #121 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_0 = True  #121 (line in Coconut source)
            if _coconut_match_check_0:  #121 (line in Coconut source)
                y = _coconut_match_set_name_y  #121 (line in Coconut source)

                return y  #121 (line in Coconut source)

        if not _coconut_match_check_0:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #122 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #122 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #122 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #122 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_6  #122 (line in Coconut source)
                if not _coconut_match_kwargs:  #122 (line in Coconut source)
                    _coconut_match_check_0 = True  #122 (line in Coconut source)
            if _coconut_match_check_0:  #122 (line in Coconut source)
                x = _coconut_match_set_name_x  #122 (line in Coconut source)
                y = _coconut_match_set_name_y  #122 (line in Coconut source)

                return Concat(x, y)  #122 (line in Coconut source)



        if _coconut_match_check_0 is False:  #118 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _join', _coconut_match_args, _coconut_match_kwargs)  #118 (line in Coconut source)




if TYPE_CHECKING:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    def _doc(x: _coconut.typing.Union[Doc, str]) -> Doc:  #125 (line in Coconut source)
        """Something that's a Doc, or a string that stands for one."""  #125 (line in Coconut source)

        if _coconut.isinstance(x, str):  #128 (line in Coconut source)
            _coconut_case_x_0 = x  #128 (line in Coconut source)
            return literal(_coconut_case_x_0)  #128 (line in Coconut source)
        return x  #129 (line in Coconut source)


# Making docs:


#: empty :: Doc a
else:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": '_coconut.typing.Union[Doc, str]', "return": 'Doc'})  #125 (line in Coconut source)
    def _doc(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)
        """Something that's a Doc, or a string that stands for one."""  #125 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #125 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #125 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #125 (line in Coconut source)
        if not _coconut_match_check_1:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #128 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_7, str):  #128 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #128 (line in Coconut source)
                    if not _coconut_match_kwargs:  #128 (line in Coconut source)
                        _coconut_match_check_1 = True  #128 (line in Coconut source)
            if _coconut_match_check_1:  #128 (line in Coconut source)
                x = _coconut_match_set_name_x  #128 (line in Coconut source)

                return _coconut_tail_call_of(literal)(x)  #128 (line in Coconut source)

        if not _coconut_match_check_1:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #129 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #129 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_8  #129 (line in Coconut source)
                if not _coconut_match_kwargs:  #129 (line in Coconut source)
                    _coconut_match_check_1 = True  #129 (line in Coconut source)
            if _coconut_match_check_1:  #129 (line in Coconut source)
                x = _coconut_match_set_name_x  #129 (line in Coconut source)

                return x  #129 (line in Coconut source)







        if _coconut_match_check_1 is False:  #125 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _doc', _coconut_match_args, _coconut_match_kwargs)  #125 (line in Coconut source)




empty: Doc = Empty()  #136 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #136 (line in Coconut source)

#: space :: Doc a -- a space that a line can be broken at
space: Doc = BreakingSpace()  #139 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #139 (line in Coconut source)

#: cr :: Doc a -- a newline, unless a line has just started
cr: Doc = CarriageReturn()  #142 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #142 (line in Coconut source)

#: blankline :: Doc a -- at least one blank line, unless it's the start or end
blankline: Doc = BlankLines(1)  #145 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #145 (line in Coconut source)


def blanklines(n: int) -> Doc:  #148 (line in Coconut source)
    """
    blanklines :: Int -> Doc a
    -- at least n blank lines
    """  #152 (line in Coconut source)
    return BlankLines(n)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(blanklines)  #148 (line in Coconut source)


def literal(s: str) -> Doc:  #156 (line in Coconut source)
    """
    literal :: HasChars a => a -> Doc a
    -- text whose spaces lines aren't broken at
    """  #160 (line in Coconut source)
    _coconut_where_first_0, *_coconut_where_rest_0 = s.split("\n")  #166 (line in Coconut source)


    return reduce(  #161 (line in Coconut source)
        lambda acc, line: _join(Concat(acc, NewLine()), _line(line)),  #162 (line in Coconut source)
        _coconut_where_rest_0,  #163 (line in Coconut source)
        _line(_coconut_where_first_0))  #164 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(literal)  #156 (line in Coconut source)


def _line(s: str) -> Doc:  #169 (line in Coconut source)
    return Text(realLength(s), s) if s else Empty()  #169 (line in Coconut source)


#: text :: HasChars a => String -> Doc a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line)  #169 (line in Coconut source)


text = literal  #173 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def char(c: str) -> Doc:  #176 (line in Coconut source)
    """char :: HasChars a => Char -> Doc a"""  #177 (line in Coconut source)
    return _coconut_tail_call_of(literal)(c)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(char)  #176 (line in Coconut source)


def isEmpty(doc: _coconut.typing.Union[Doc, str]) -> bool:  #181 (line in Coconut source)
    """isEmpty :: Doc a -> Bool"""  #182 (line in Coconut source)
    return (_coconut.isinstance)(_doc(doc), Empty)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmpty)  #181 (line in Coconut source)


def prefixed(prefix: str, doc: _coconut.typing.Union[Doc, str]) -> Doc:  #186 (line in Coconut source)
    """
    prefixed :: IsString a => String -> Doc a -> Doc a
    -- doc, with prefix at the start of each of its lines (without the spaces
    --  at the end of prefix, on a line that's blank)
    """  #191 (line in Coconut source)
    return Empty() if isEmpty(doc) else Prefixed(prefix, _doc(doc))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prefixed)  #186 (line in Coconut source)


def flush(doc: _coconut.typing.Union[Doc, str]) -> Doc:  #195 (line in Coconut source)
    """
    flush :: Doc a -> Doc a
    -- doc, flush against the left margin
    """  #199 (line in Coconut source)
    return Empty() if isEmpty(doc) else Flush(_doc(doc))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flush)  #195 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def nest(indent: int, doc: _coconut.typing.Union[Doc, str]) -> Doc:  #203 (line in Coconut source)
    """
    nest :: IsString a => Int -> Doc a -> Doc a
    -- doc, with its lines indented by that many more spaces
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(prefixed)(" " * indent, doc)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nest)  #203 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def hang(indent: int, start: _coconut.typing.Union[Doc, str], doc: _coconut.typing.Union[Doc, str]) -> Doc:  #211 (line in Coconut source)
    """
    hang :: IsString a => Int -> Doc a -> Doc a -> Doc a
    -- start and then doc, whose other lines are indented, as in a list's item
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(_join)(_doc(start), nest(indent, doc))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hang)  #211 (line in Coconut source)


def beforeNonBlank(doc: _coconut.typing.Union[Doc, str]) -> Doc:  #219 (line in Coconut source)
    """
    beforeNonBlank :: Doc a -> Doc a
    -- doc, unless what comes next is blank
    """  #223 (line in Coconut source)
    return BeforeNonBlank(_doc(doc))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(beforeNonBlank)  #219 (line in Coconut source)


def afterBreak(s: str) -> Doc:  #227 (line in Coconut source)
    """
    afterBreak :: Text -> Doc a
    -- s, if it's at the start of a line
    """  #231 (line in Coconut source)
    return AfterBreak(s)  #232 (line in Coconut source)


# Joining docs (in loops rather than by recursion, as a document can have
# thousands of parts):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(afterBreak)  #227 (line in Coconut source)


_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #239 (line in Coconut source)

@_coconut_tco  #243 (line in Coconut source)
def _leaves(joined: T.Any, tree: _coconut_typevar_D_0, rest: T.Any=None) -> T.Iterator[_coconut_typevar_D_0]:  #239 (line in Coconut source)
    """
    The parts that something was joined from, in order, where joined is a data
    type with the two things that it joined, and rest is a stack of more parts.
    """  #243 (line in Coconut source)
    while True:  #239 (line in Coconut source)
        if (isinstance)(tree, joined):  #244 (line in Coconut source)
            before, after = T.cast(T.Any, tree)  #245 (line in Coconut source)
            try:  #246 (line in Coconut source)
                _coconut_tre_check_0 = _leaves is _coconut_recursive_func_0  #246 (line in Coconut source)
            except _coconut.NameError:  #246 (line in Coconut source)
                _coconut_tre_check_0 = False  #246 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #246 (line in Coconut source)
                (joined, tree, rest,) = (joined, before, (after, rest),)  #246 (line in Coconut source)
                continue  #246 (line in Coconut source)
            else:  #246 (line in Coconut source)
                return _coconut_tail_call_of(_leaves)(joined, before, (after, rest))  #246 (line in Coconut source)

        return iter(_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: (tree,), lambda: (() if rest is None else _leaves(joined, *rest))))))  #247 (line in Coconut source)
        return None  #239 (line in Coconut source)


_coconut_recursive_func_0 = _leaves  #239 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_leaves)  #239 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def _parts(doc: Doc) -> T.Iterator[Doc]:  #250 (line in Coconut source)
    return _coconut_tail_call_of(_leaves)(Concat, doc)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #250 (line in Coconut source)


def _joined(docs: _coconut.typing.Iterable[Doc]) -> Doc:  #253 (line in Coconut source)
    return ((reduce)(lambda acc, doc: _join(doc, acc),  #257 (line in Coconut source)
        (reversed)(  #256 (line in Coconut source)
        (tuple)(docs))  #255 (line in Coconut source)
        , empty))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #253 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def hcat(docs: _coconut.typing.Iterable[(_coconut.typing.Union[Doc, str])]) -> Doc:  #261 (line in Coconut source)
    """hcat :: [Doc a] -> Doc a"""  #262 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(map(_doc, docs))  #263 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(hcat)  #261 (line in Coconut source)


def _between(between: Doc, x: Doc, y: Doc) -> Doc:  #271 (line in Coconut source)
    return y if isEmpty(x) else x if isEmpty(y) else Concat(x, Concat(between, y))  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between)  #271 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def _coconut_op_U3c_U2b_U3e(x: _coconut.typing.Union[Doc, str], y: _coconut.typing.Union[Doc, str]) -> Doc:  #275 (line in Coconut source)
    """
    (<+>) :: Doc a -> Doc a -> Doc a
    -- x and y with a space between them that a line can be broken at, unless
    --  one of them is empty
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(_between)(space, _doc(x), _doc(y))  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2b_U3e)  #275 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def _coconut_op_U24_U24(x: _coconut.typing.Union[Doc, str], y: _coconut.typing.Union[Doc, str]) -> Doc:  #284 (line in Coconut source)
    """
    ($$) :: Doc a -> Doc a -> Doc a
    -- x above y
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(_between)(cr, _doc(x), _doc(y))  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U24_U24)  #284 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def _coconut_op_U24_U2b_U24(x: _coconut.typing.Union[Doc, str], y: _coconut.typing.Union[Doc, str]) -> Doc:  #292 (line in Coconut source)
    """
    ($+$) :: Doc a -> Doc a -> Doc a
    -- x above y, with a blank line between them
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(_between)(blankline, _doc(x), _doc(y))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U24_U2b_U24)  #292 (line in Coconut source)


def _separated(between: Doc, docs: _coconut.typing.Iterable[(_coconut.typing.Union[Doc, str])]) -> Doc:  #300 (line in Coconut source)
    return ((reduce)(lambda acc, doc: _between(between, doc, acc),  #305 (line in Coconut source)
        (reversed)(  #304 (line in Coconut source)
        (tuple)(  #303 (line in Coconut source)
        (map)(_doc, docs)))  #302 (line in Coconut source)
        , empty))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_separated)  #300 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def hsep(docs: _coconut.typing.Iterable[(_coconut.typing.Union[Doc, str])]) -> Doc:  #309 (line in Coconut source)
    """hsep :: [Doc a] -> Doc a -- joined with (<+>)"""  #310 (line in Coconut source)
    return _coconut_tail_call_of(_separated)(space, docs)  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hsep)  #309 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def vcat(docs: _coconut.typing.Iterable[(_coconut.typing.Union[Doc, str])]) -> Doc:  #314 (line in Coconut source)
    """vcat :: [Doc a] -> Doc a -- joined with ($$)"""  #315 (line in Coconut source)
    return _coconut_tail_call_of(_separated)(cr, docs)  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vcat)  #314 (line in Coconut source)


@_coconut_tco  #319 (line in Coconut source)
def vsep(docs: _coconut.typing.Iterable[(_coconut.typing.Union[Doc, str])]) -> Doc:  #319 (line in Coconut source)
    """vsep :: [Doc a] -> Doc a -- joined with ($+$)"""  #320 (line in Coconut source)
    return _coconut_tail_call_of(_separated)(blankline, docs)  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vsep)  #319 (line in Coconut source)


def _is_break(doc: Doc) -> bool:  #324 (line in Coconut source)
    return (_coconut.isinstance)(doc, (BlankLines, NewLine, CarriageReturn))  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_break)  #324 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def nestle(doc: _coconut.typing.Union[Doc, str]) -> Doc:  #327 (line in Coconut source)
    """
    nestle :: Doc a -> Doc a
    -- doc without the blank lines at its start
    """  #331 (line in Coconut source)
    _coconut_where_parts_0 = tuple(_parts(_doc(doc)))  #333 (line in Coconut source)
    _coconut_where_kept_0 = (  #334 (line in Coconut source)
        (tuple)(  #337 (line in Coconut source)
        (dropwhile)(_is_break, _coconut_where_parts_0)))  #336 (line in Coconut source)


    return _coconut_tail_call_of(_joined)(_coconut_where_kept_0 or (filter)(_coconut_complex_partial(isinstance, {1: CarriageReturn}, 2, ()), _coconut_where_parts_0[-1:]))  #332 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(nestle)  #327 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def chomp(doc: _coconut.typing.Union[Doc, str]) -> Doc:  #341 (line in Coconut source)
    """
    chomp :: Doc a -> Doc a
    -- doc without the blank space at its end
    """  #345 (line in Coconut source)
    return _coconut_tail_call_of(_chomped)(tuple(_parts(_doc(doc))))  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chomp)  #341 (line in Coconut source)


if TYPE_CHECKING:  #349 (line in Coconut source)
    @_coconut_tco  #349 (line in Coconut source)
    def _chomped(parts: _coconut.typing.Sequence[Doc]) -> Doc:  #349 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #351 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and not _coconut.isinstance(parts, (_coconut.str, _coconut.bytes)) and _coconut.len(parts) == 0:  #351 (line in Coconut source)
            return Empty()  #351 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #352 (line in Coconut source)
        _coconut_case_item_0 = parts  #352 (line in Coconut source)
        if _coconut.bool():  #352 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #352 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 1  #352 (line in Coconut source)
            last = _coconut_case_item_0[-1]  # pyright: ignore[reportGeneralTypeIssues]  #352 (line in Coconut source)
            before = _coconut.list(_coconut_case_item_0)[0:-1]  #352 (line in Coconut source)
            end = _chomped_part(last)  #353 (line in Coconut source)
            return _chomped(tuple(before)) if isEmpty(end) else _joined((*before, end))  #354 (line in Coconut source)


        raise _coconut.NotImplementedError  #349 (line in Coconut source)
else:  #349 (line in Coconut source)
    @_coconut_tco  #349 (line in Coconut source)
    @_coconut_match_params('1 parts', {"parts": '_coconut.typing.Sequence[Doc]', "return": 'Doc'})  #349 (line in Coconut source)
    def _chomped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #349 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #349 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #349 (line in Coconut source)
        while True:  #349 (line in Coconut source)
            _coconut_match_check_2 = False  # type: _coconut.bool  #349 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #349 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #349 (line in Coconut source)
            if not _coconut_match_check_2:  #351 (line in Coconut source)
                if _coconut_match_args_len == 1:  #351 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #351 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 0):  #351 (line in Coconut source)
                        if not _coconut_match_kwargs:  #351 (line in Coconut source)
                            _coconut_match_check_2 = True  #351 (line in Coconut source)
                if _coconut_match_check_2:  #351 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #351 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #351 (line in Coconut source)

                    return Empty()  #351 (line in Coconut source)

            if not _coconut_match_check_2:  #352 (line in Coconut source)
                if _coconut_match_args_len == 1:  #352 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)):  #352 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut.list(_coconut_match_args[0])  #352 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_10) >= 1:  #352 (line in Coconut source)
                            _coconut_match_set_name_last = _coconut_match_temp_10[-1]  #352 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_temp_10[:-1]  #352 (line in Coconut source)
                            _coconut_match_set_name_before = _coconut_match_temp_11  #352 (line in Coconut source)
                            if not _coconut_match_kwargs:  #352 (line in Coconut source)
                                _coconut_match_check_2 = True  #352 (line in Coconut source)
                if _coconut_match_check_2:  #352 (line in Coconut source)
                    last = _coconut_match_set_name_last  #352 (line in Coconut source)
                    before = _coconut_match_set_name_before  #352 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #352 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((*before, last))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #352 (line in Coconut source)

                    end = _chomped_part(last)  #353 (line in Coconut source)
                    if isEmpty(end):  #354 (line in Coconut source)
                        try:  #354 (line in Coconut source)
                            _coconut_tre_check_0 = _chomped is _coconut_recursive_func_1  #354 (line in Coconut source)
                        except _coconut.NameError:  #354 (line in Coconut source)
                            _coconut_tre_check_0 = False  #354 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #354 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(tuple(before))  #354 (line in Coconut source)
                            continue  #354 (line in Coconut source)
                        else:  #354 (line in Coconut source)
                            return _coconut_tail_call_of(_chomped)(tuple(before))  #354 (line in Coconut source)
                    return _coconut_tail_call_of(_joined)((*before, end))  #354 (line in Coconut source)



            if _coconut_match_check_2 is False:  #349 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _chomped', _coconut_match_args, _coconut_match_kwargs)  #349 (line in Coconut source)
            return None  #349 (line in Coconut source)

    _coconut_recursive_func_1 = _chomped  #349 (line in Coconut source)



if TYPE_CHECKING:  #357 (line in Coconut source)
    def _chomped_part(part: Doc) -> Doc:  #357 (line in Coconut source)

        if _coconut.isinstance(part, Prefixed):  #359 (line in Coconut source)
            prefix = part.prefix  #359 (line in Coconut source)
            doc = part.doc  #359 (line in Coconut source)
            return Prefixed(prefix, chomp(doc))  #359 (line in Coconut source)
        if _coconut.isinstance(part, BreakingSpace):  #360 (line in Coconut source)
            return Empty()  #360 (line in Coconut source)
        return Empty() if _is_break(part) else part  #361 (line in Coconut source)


else:  #357 (line in Coconut source)
    @_coconut_match_params('0 part', {"part": 'Doc', "return": 'Doc'})  #357 (line in Coconut source)
    def _chomped_part(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #357 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #357 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #357 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #357 (line in Coconut source)
        if not _coconut_match_check_3:  #359 (line in Coconut source)
            if _coconut_match_args_len == 1:  #359 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #359 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Prefixed):  #359 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, Prefixed, 'Prefixed', 2)  #359 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #359 (line in Coconut source)
                        _coconut_match_set_name_prefix = _coconut_match_temp_13[0]  #359 (line in Coconut source)
                        _coconut_match_set_name_doc = _coconut_match_temp_13[1]  #359 (line in Coconut source)
                        if not _coconut_match_kwargs:  #359 (line in Coconut source)
                            _coconut_match_check_3 = True  #359 (line in Coconut source)
            if _coconut_match_check_3:  #359 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #359 (line in Coconut source)
                doc = _coconut_match_set_name_doc  #359 (line in Coconut source)

                return Prefixed(prefix, chomp(doc))  #359 (line in Coconut source)

        if not _coconut_match_check_3:  #360 (line in Coconut source)
            if _coconut_match_args_len == 1:  #360 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #360 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, BreakingSpace):  #360 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, BreakingSpace, 'BreakingSpace', 0)  #360 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #360 (line in Coconut source)
                        if not _coconut_match_kwargs:  #360 (line in Coconut source)
                            _coconut_match_check_3 = True  #360 (line in Coconut source)
            if _coconut_match_check_3:  #360 (line in Coconut source)

                return Empty()  #360 (line in Coconut source)

        if not _coconut_match_check_3:  #361 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)):  #361 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #361 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_temp_16  #361 (line in Coconut source)
                if not _coconut_match_kwargs:  #361 (line in Coconut source)
                    _coconut_match_check_3 = True  #361 (line in Coconut source)
            if _coconut_match_check_3:  #361 (line in Coconut source)
                part = _coconut_match_set_name_part  #361 (line in Coconut source)

                return Empty() if _is_break(part) else part  #361 (line in Coconut source)



        if _coconut_match_check_3 is False:  #357 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _chomped_part', _coconut_match_args, _coconut_match_kwargs)  #357 (line in Coconut source)




if TYPE_CHECKING:  #364 (line in Coconut source)
    @_coconut_tco  #364 (line in Coconut source)
    def _map_parts(func: _coconut.typing.Callable[[Doc], Doc], doc: Doc) -> Doc:  #364 (line in Coconut source)
        """Change the smallest parts of a Doc, each by itself."""  #364 (line in Coconut source)

        if _coconut.isinstance(doc, Concat):  #367 (line in Coconut source)
            _coconut_case_doc_0 = doc  #367 (line in Coconut source)
            return _joined(map(_coconut_partial(_map_parts, func), _parts(_coconut_case_doc_0)))  #367 (line in Coconut source)
        if _coconut.isinstance(doc, Styled):  #368 (line in Coconut source)
            style = doc.style  #368 (line in Coconut source)
            _coconut_case_doc_1 = doc.doc  #368 (line in Coconut source)
            return Styled(style, _map_parts(func, _coconut_case_doc_1))  #368 (line in Coconut source)
        if _coconut.isinstance(doc, Linked):  #369 (line in Coconut source)
            target = doc.target  #369 (line in Coconut source)
            _coconut_case_doc_2 = doc.doc  #369 (line in Coconut source)
            return Linked(target, _map_parts(func, _coconut_case_doc_2))  #369 (line in Coconut source)
        if _coconut.isinstance(doc, Prefixed):  #370 (line in Coconut source)
            prefix = doc.prefix  #370 (line in Coconut source)
            _coconut_case_doc_3 = doc.doc  #370 (line in Coconut source)
            return Prefixed(prefix, _map_parts(func, _coconut_case_doc_3))  #370 (line in Coconut source)
        if _coconut.isinstance(doc, BeforeNonBlank):  #371 (line in Coconut source)
            _coconut_case_doc_4 = doc.doc  #371 (line in Coconut source)
            return BeforeNonBlank(_map_parts(func, _coconut_case_doc_4))  #371 (line in Coconut source)
        if _coconut.isinstance(doc, Flush):  #372 (line in Coconut source)
            _coconut_case_doc_5 = doc.doc  #372 (line in Coconut source)
            return Flush(_map_parts(func, _coconut_case_doc_5))  #372 (line in Coconut source)
        return func(doc)  #373 (line in Coconut source)


else:  #364 (line in Coconut source)
    @_coconut_tco  #364 (line in Coconut source)
    @_coconut_match_params('0 func, doc', {"func": '_coconut.typing.Callable[[Doc], Doc]', "doc": 'Doc', "return": 'Doc'})  #364 (line in Coconut source)
    def _map_parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #364 (line in Coconut source)
        """Change the smallest parts of a Doc, each by itself."""  #364 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #364 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #364 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #364 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #364 (line in Coconut source)
        if not _coconut_match_check_4:  #367 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #367 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("doc" in _coconut_match_kwargs)):  #367 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #367 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("doc")  #367 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_17  #367 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_18, Concat):  #367 (line in Coconut source)
                    _coconut_match_set_name_doc = _coconut_match_temp_18  #367 (line in Coconut source)
                    if not _coconut_match_kwargs:  #367 (line in Coconut source)
                        _coconut_match_check_4 = True  #367 (line in Coconut source)
            if _coconut_match_check_4:  #367 (line in Coconut source)
                func = _coconut_match_set_name_func  #367 (line in Coconut source)
                doc = _coconut_match_set_name_doc  #367 (line in Coconut source)

                return _coconut_tail_call_of(_joined)(map(_coconut_partial(_map_parts, func), _parts(doc)))  #367 (line in Coconut source)

        if not _coconut_match_check_4:  #368 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #368 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #368 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #368 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #368 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Styled):  #368 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_data_fields(_coconut_match_temp_19, Styled, 'Styled', 2)  #368 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #368 (line in Coconut source)
                        _coconut_match_set_name_style = _coconut_match_temp_20[0]  #368 (line in Coconut source)
                        _coconut_match_set_name_doc = _coconut_match_temp_20[1]  #368 (line in Coconut source)
                        if not _coconut_match_kwargs:  #368 (line in Coconut source)
                            _coconut_match_check_4 = True  #368 (line in Coconut source)
            if _coconut_match_check_4:  #368 (line in Coconut source)
                func = _coconut_match_set_name_func  #368 (line in Coconut source)
                style = _coconut_match_set_name_style  #368 (line in Coconut source)
                doc = _coconut_match_set_name_doc  #368 (line in Coconut source)

                return Styled(style, _map_parts(func, doc))  #368 (line in Coconut source)

        if not _coconut_match_check_4:  #369 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #369 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #369 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #369 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #369 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Linked):  #369 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_match_temp_21, Linked, 'Linked', 2)  #369 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #369 (line in Coconut source)
                        _coconut_match_set_name_target = _coconut_match_temp_22[0]  #369 (line in Coconut source)
                        _coconut_match_set_name_doc = _coconut_match_temp_22[1]  #369 (line in Coconut source)
                        if not _coconut_match_kwargs:  #369 (line in Coconut source)
                            _coconut_match_check_4 = True  #369 (line in Coconut source)
            if _coconut_match_check_4:  #369 (line in Coconut source)
                func = _coconut_match_set_name_func  #369 (line in Coconut source)
                target = _coconut_match_set_name_target  #369 (line in Coconut source)
                doc = _coconut_match_set_name_doc  #369 (line in Coconut source)

                return Linked(target, _map_parts(func, doc))  #369 (line in Coconut source)

        if not _coconut_match_check_4:  #370 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #370 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #370 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #370 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #370 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Prefixed):  #370 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_data_fields(_coconut_match_temp_23, Prefixed, 'Prefixed', 2)  #370 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #370 (line in Coconut source)
                        _coconut_match_set_name_prefix = _coconut_match_temp_24[0]  #370 (line in Coconut source)
                        _coconut_match_set_name_doc = _coconut_match_temp_24[1]  #370 (line in Coconut source)
                        if not _coconut_match_kwargs:  #370 (line in Coconut source)
                            _coconut_match_check_4 = True  #370 (line in Coconut source)
            if _coconut_match_check_4:  #370 (line in Coconut source)
                func = _coconut_match_set_name_func  #370 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #370 (line in Coconut source)
                doc = _coconut_match_set_name_doc  #370 (line in Coconut source)

                return Prefixed(prefix, _map_parts(func, doc))  #370 (line in Coconut source)

        if not _coconut_match_check_4:  #371 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #371 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #371 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #371 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1]  #371 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, BeforeNonBlank):  #371 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_match_temp_25, BeforeNonBlank, 'BeforeNonBlank', 1)  #371 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #371 (line in Coconut source)
                        _coconut_match_set_name_doc = _coconut_match_temp_26[0]  #371 (line in Coconut source)
                        if not _coconut_match_kwargs:  #371 (line in Coconut source)
                            _coconut_match_check_4 = True  #371 (line in Coconut source)
            if _coconut_match_check_4:  #371 (line in Coconut source)
                func = _coconut_match_set_name_func  #371 (line in Coconut source)
                doc = _coconut_match_set_name_doc  #371 (line in Coconut source)

                return BeforeNonBlank(_map_parts(func, doc))  #371 (line in Coconut source)

        if not _coconut_match_check_4:  #372 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #372 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #372 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #372 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #372 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Flush):  #372 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_data_fields(_coconut_match_temp_27, Flush, 'Flush', 1)  #372 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #372 (line in Coconut source)
                        _coconut_match_set_name_doc = _coconut_match_temp_28[0]  #372 (line in Coconut source)
                        if not _coconut_match_kwargs:  #372 (line in Coconut source)
                            _coconut_match_check_4 = True  #372 (line in Coconut source)
            if _coconut_match_check_4:  #372 (line in Coconut source)
                func = _coconut_match_set_name_func  #372 (line in Coconut source)
                doc = _coconut_match_set_name_doc  #372 (line in Coconut source)

                return Flush(_map_parts(func, doc))  #372 (line in Coconut source)

        if not _coconut_match_check_4:  #373 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #373 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("doc" in _coconut_match_kwargs)):  #373 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #373 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("doc")  #373 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_29  #373 (line in Coconut source)
                _coconut_match_set_name_doc = _coconut_match_temp_30  #373 (line in Coconut source)
                if not _coconut_match_kwargs:  #373 (line in Coconut source)
                    _coconut_match_check_4 = True  #373 (line in Coconut source)
            if _coconut_match_check_4:  #373 (line in Coconut source)
                func = _coconut_match_set_name_func  #373 (line in Coconut source)
                doc = _coconut_match_set_name_doc  #373 (line in Coconut source)

                return _coconut_tail_call_of(func)(doc)  #373 (line in Coconut source)



        if _coconut_match_check_4 is False:  #364 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _map_parts', _coconut_match_args, _coconut_match_kwargs)  #364 (line in Coconut source)




@_coconut_tco  #376 (line in Coconut source)
def nowrap(doc: _coconut.typing.Union[Doc, str]) -> Doc:  #376 (line in Coconut source)
    """
    nowrap :: IsString a => Doc a -> Doc a
    -- doc, without breaking lines at its spaces
    """  #380 (line in Coconut source)
    return _coconut_tail_call_of(_map_parts)(lambda part: Text(1, " ") if part == space else part, _doc(doc))  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nowrap)  #376 (line in Coconut source)


if TYPE_CHECKING:  #384 (line in Coconut source)
    def _map_text(func: _coconut.typing.Callable[[str], str], part: Doc) -> Doc:  #384 (line in Coconut source)
        """Change the text of a part of a Doc (but not how wide it's taken to be)."""  #384 (line in Coconut source)

        if _coconut.isinstance(part, Text):  #387 (line in Coconut source)
            _coconut_case_n_0 = part.width  #387 (line in Coconut source)
            _coconut_case_s_0 = part.text  #387 (line in Coconut source)
            return Text(_coconut_case_n_0, func(_coconut_case_s_0))  #387 (line in Coconut source)
        if _coconut.isinstance(part, VFill):  #388 (line in Coconut source)
            _coconut_case_n_1 = part.width  #388 (line in Coconut source)
            _coconut_case_s_1 = part.text  #388 (line in Coconut source)
            return VFill(_coconut_case_n_1, func(_coconut_case_s_1))  #388 (line in Coconut source)
        if _coconut.isinstance(part, Block):  #389 (line in Coconut source)
            _coconut_case_n_2 = part.width  #389 (line in Coconut source)
            lines = part.lines  #389 (line in Coconut source)
            return Block(_coconut_case_n_2, [line.__fmap__(func) for line in lines])  #389 (line in Coconut source)
        if _coconut.isinstance(part, CookedText):  #390 (line in Coconut source)
            _coconut_case_n_3 = part.width  #390 (line in Coconut source)
            _coconut_case_s_2 = part.cooked  #390 (line in Coconut source)
            return CookedText(_coconut_case_n_3, _coconut_case_s_2.__fmap__(func))  #390 (line in Coconut source)
        return part  #391 (line in Coconut source)


else:  #384 (line in Coconut source)
    @_coconut_match_params('0 func, part', {"func": '_coconut.typing.Callable[[str], str]', "part": 'Doc', "return": 'Doc'})  #384 (line in Coconut source)
    def _map_text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #384 (line in Coconut source)
        """Change the text of a part of a Doc (but not how wide it's taken to be)."""  #384 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #384 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #384 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #384 (line in Coconut source)
        if not _coconut_match_check_5:  #387 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #387 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #387 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1]  #387 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Text):  #387 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_data_fields(_coconut_match_temp_31, Text, 'Text', 2)  #387 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #387 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_32[0]  #387 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_32[1]  #387 (line in Coconut source)
                        if not _coconut_match_kwargs:  #387 (line in Coconut source)
                            _coconut_match_check_5 = True  #387 (line in Coconut source)
            if _coconut_match_check_5:  #387 (line in Coconut source)
                func = _coconut_match_set_name_func  #387 (line in Coconut source)
                n = _coconut_match_set_name_n  #387 (line in Coconut source)
                s = _coconut_match_set_name_s  #387 (line in Coconut source)

                return Text(n, func(s))  #387 (line in Coconut source)

        if not _coconut_match_check_5:  #388 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #388 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #388 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #388 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, VFill):  #388 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_data_fields(_coconut_match_temp_33, VFill, 'VFill', 2)  #388 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #388 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_34[0]  #388 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_34[1]  #388 (line in Coconut source)
                        if not _coconut_match_kwargs:  #388 (line in Coconut source)
                            _coconut_match_check_5 = True  #388 (line in Coconut source)
            if _coconut_match_check_5:  #388 (line in Coconut source)
                func = _coconut_match_set_name_func  #388 (line in Coconut source)
                n = _coconut_match_set_name_n  #388 (line in Coconut source)
                s = _coconut_match_set_name_s  #388 (line in Coconut source)

                return VFill(n, func(s))  #388 (line in Coconut source)

        if not _coconut_match_check_5:  #389 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #389 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #389 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1]  #389 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, Block):  #389 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_data_fields(_coconut_match_temp_35, Block, 'Block', 2)  #389 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #389 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_36[0]  #389 (line in Coconut source)
                        _coconut_match_set_name_lines = _coconut_match_temp_36[1]  #389 (line in Coconut source)
                        if not _coconut_match_kwargs:  #389 (line in Coconut source)
                            _coconut_match_check_5 = True  #389 (line in Coconut source)
            if _coconut_match_check_5:  #389 (line in Coconut source)
                func = _coconut_match_set_name_func  #389 (line in Coconut source)
                n = _coconut_match_set_name_n  #389 (line in Coconut source)
                lines = _coconut_match_set_name_lines  #389 (line in Coconut source)

                return Block(n, [line.__fmap__(func) for line in lines])  #389 (line in Coconut source)

        if not _coconut_match_check_5:  #390 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #390 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #390 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1]  #390 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, CookedText):  #390 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_data_fields(_coconut_match_temp_37, CookedText, 'CookedText', 2)  #390 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #390 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_38[0]  #390 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_38[1]  #390 (line in Coconut source)
                        if not _coconut_match_kwargs:  #390 (line in Coconut source)
                            _coconut_match_check_5 = True  #390 (line in Coconut source)
            if _coconut_match_check_5:  #390 (line in Coconut source)
                func = _coconut_match_set_name_func  #390 (line in Coconut source)
                n = _coconut_match_set_name_n  #390 (line in Coconut source)
                s = _coconut_match_set_name_s  #390 (line in Coconut source)

                return CookedText(n, s.__fmap__(func))  #390 (line in Coconut source)

        if not _coconut_match_check_5:  #391 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("part" in _coconut_match_kwargs)):  #391 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("part")  #391 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_temp_39  #391 (line in Coconut source)
                if not _coconut_match_kwargs:  #391 (line in Coconut source)
                    _coconut_match_check_5 = True  #391 (line in Coconut source)
            if _coconut_match_check_5:  #391 (line in Coconut source)
                part = _coconut_match_set_name_part  #391 (line in Coconut source)

                return part  #391 (line in Coconut source)



        if _coconut_match_check_5 is False:  #384 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _map_text', _coconut_match_args, _coconut_match_kwargs)  #384 (line in Coconut source)




@_coconut_tco  #394 (line in Coconut source)
def inside(start: _coconut.typing.Union[Doc, str], end: _coconut.typing.Union[Doc, str], contents: _coconut.typing.Union[Doc, str]) -> Doc:  #394 (line in Coconut source)
    """
    inside :: Doc a -> Doc a -> Doc a -> Doc a
    -- contents between start and end
    """  #398 (line in Coconut source)
    return _coconut_tail_call_of(hcat)((start, contents, end))  #399 (line in Coconut source)


#: braces, brackets, parens, quotes, doubleQuotes :: HasChars a => Doc a -> Doc a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(inside)  #394 (line in Coconut source)


braces = _coconut_partial(inside, "{", "}")  #403 (line in Coconut source)
brackets = _coconut_partial(inside, "[", "]")  #404 (line in Coconut source)
parens = _coconut_partial(inside, "(", ")")  #405 (line in Coconut source)
quotes = _coconut_partial(inside, "'", "'")  #406 (line in Coconut source)
doubleQuotes = _coconut_partial(inside, '"', '"')  #407 (line in Coconut source)


# Styles:


def _styled(style: StyleReq, doc: _coconut.typing.Union[Doc, str]) -> Doc:  #413 (line in Coconut source)
    return Empty() if isEmpty(doc) else Styled(style, _doc(doc))  #414 (line in Coconut source)


#: bold, italic, underlined, strikeout :: HasChars a => Doc a -> Doc a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_styled)  #413 (line in Coconut source)


bold = _coconut_partial(_styled, RWeight(Bold()))  #418 (line in Coconut source)
italic = _coconut_partial(_styled, RShape(Italic()))  #419 (line in Coconut source)
underlined = _coconut_partial(_styled, RUnderline(ULSingle()))  #420 (line in Coconut source)
strikeout = _coconut_partial(_styled, RStrikeout(Struck()))  #421 (line in Coconut source)

#: type Color = Color8
if TYPE_CHECKING:  #424 (line in Coconut source)
    Color = _coconut.TypeAliasType("Color", 'Color8')  # type: _coconut.typing.TypeAlias  #424 (line in Coconut source)
else:  #424 (line in Coconut source)
    Color = _coconut_type_alias('Color', 'Color8', _coconut.globals())  #424 (line in Coconut source)


#: black, red, green, yellow, blue, magenta, cyan, white :: Color
black: Color8 = Black()  #427 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #427 (line in Coconut source)
red: Color8 = Red()  #428 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #428 (line in Coconut source)
green: Color8 = Green()  #429 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #429 (line in Coconut source)
yellow: Color8 = Yellow()  #430 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #430 (line in Coconut source)
blue: Color8 = Blue()  #431 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #431 (line in Coconut source)
magenta: Color8 = Magenta()  #432 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #432 (line in Coconut source)
cyan: Color8 = Cyan()  #433 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #433 (line in Coconut source)
white: Color8 = White()  #434 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #434 (line in Coconut source)


@_coconut_tco  #437 (line in Coconut source)
def fg(color: Color8, doc: _coconut.typing.Union[Doc, str]) -> Doc:  #437 (line in Coconut source)
    """
    fg :: HasChars a => Color -> Doc a -> Doc a
    -- doc in a color
    """  #441 (line in Coconut source)
    return _coconut_tail_call_of(_styled)(RForeground(FG(color)), doc)  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fg)  #437 (line in Coconut source)


@_coconut_tco  #445 (line in Coconut source)
def bg(color: Color8, doc: _coconut.typing.Union[Doc, str]) -> Doc:  #445 (line in Coconut source)
    """
    bg :: HasChars a => Color -> Doc a -> Doc a
    -- doc on a background of a color
    """  #449 (line in Coconut source)
    return _coconut_tail_call_of(_styled)(RBackground(BG(color)), doc)  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bg)  #445 (line in Coconut source)


def link(target: str, doc: _coconut.typing.Union[Doc, str]) -> Doc:  #453 (line in Coconut source)
    """link :: HasChars a => Text -> Doc a -> Doc a"""  #454 (line in Coconut source)
    return Linked(target, _doc(doc))  #455 (line in Coconut source)


# Measuring docs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(link)  #453 (line in Coconut source)


@_coconut_tco  #461 (line in Coconut source)
def _offset(  #461 (line in Coconut source)
    break_when: _coconut.typing.Callable[[int], bool],  #462 (line in Coconut source)
    prefix: int,  #463 (line in Coconut source)
    longest: int,  #464 (line in Coconut source)
    column: int,  #465 (line in Coconut source)
    docs: _coconut.typing.Optional[(_coconut.typing.Tuple[Doc, T.Any])]) -> (  #466 (line in Coconut source)
    _coconut.typing.Tuple[int, int]):  #467 (line in Coconut source)
    """
    How long the longest line of a stack of docs is, apart from the last, and
    what column they end at.
    """  #471 (line in Coconut source)
    if docs is None:  #472 (line in Coconut source)
        return longest, column  #473 (line in Coconut source)
    doc, rest = docs  #474 (line in Coconut source)
    after = _coconut_partial(_offset, break_when, prefix)  #475 (line in Coconut source)
    _coconut_case_match_to_0 = doc  #476 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #477 (line in Coconut source)
    if TYPE_CHECKING:  #477 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #477 (line in Coconut source)
        _coconut_match_set_name_n = _coconut_sentinel  #477 (line in Coconut source)
        n = _coconut_sentinel  #477 (line in Coconut source)
    _coconut_case_match_check_0 = True  #477 (line in Coconut source)
    if _coconut_case_match_check_0:  #477 (line in Coconut source)
        _coconut_case_match_check_0 = False  #477 (line in Coconut source)
        if not _coconut_case_match_check_0:  #477 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Text):  #477 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_data_fields(_coconut_case_match_to_0, Text, 'Text', 2)  #477 (line in Coconut source)
                if _coconut_match_temp_40 is not None:  #477 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_40[0]  #477 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #477 (line in Coconut source)
            if _coconut_case_match_check_0:  #477 (line in Coconut source)
                n = _coconut_match_set_name_n  #477 (line in Coconut source)

        if not _coconut_case_match_check_0:  #477 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Block):  #477 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_data_fields(_coconut_case_match_to_0, Block, 'Block', 2)  #477 (line in Coconut source)
                if _coconut_match_temp_41 is not None:  #477 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_41[0]  #477 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #477 (line in Coconut source)
            if _coconut_case_match_check_0:  #477 (line in Coconut source)
                n = _coconut_match_set_name_n  #477 (line in Coconut source)

        if not _coconut_case_match_check_0:  #477 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, VFill):  #477 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_data_fields(_coconut_case_match_to_0, VFill, 'VFill', 2)  #477 (line in Coconut source)
                if _coconut_match_temp_42 is not None:  #477 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_42[0]  #477 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #477 (line in Coconut source)
            if _coconut_case_match_check_0:  #477 (line in Coconut source)
                n = _coconut_match_set_name_n  #477 (line in Coconut source)

        if not _coconut_case_match_check_0:  #477 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, CookedText):  #477 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_data_fields(_coconut_case_match_to_0, CookedText, 'CookedText', 2)  #477 (line in Coconut source)
                if _coconut_match_temp_43 is not None:  #477 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_43[0]  #477 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #477 (line in Coconut source)
            if _coconut_case_match_check_0:  #477 (line in Coconut source)
                n = _coconut_match_set_name_n  #477 (line in Coconut source)

    if _coconut_case_match_check_0 is True:  #477 (line in Coconut source)
        return _coconut_tail_call_of(after)(longest, column + n, rest)  #478 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #479 (line in Coconut source)
        if TYPE_CHECKING:  #479 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #479 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #479 (line in Coconut source)
            inner = _coconut_sentinel  #479 (line in Coconut source)
        _coconut_case_match_check_0 = True  #479 (line in Coconut source)
        if _coconut_case_match_check_0:  #479 (line in Coconut source)
            _coconut_case_match_check_0 = False  #479 (line in Coconut source)
            if not _coconut_case_match_check_0:  #479 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Styled):  #479 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_data_fields(_coconut_case_match_to_0, Styled, 'Styled', 2)  #479 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #479 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_44[1]  #479 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #479 (line in Coconut source)
                if _coconut_case_match_check_0:  #479 (line in Coconut source)
                    inner = _coconut_match_set_name_inner  #479 (line in Coconut source)

            if not _coconut_case_match_check_0:  #479 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Linked):  #479 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_data_fields(_coconut_case_match_to_0, Linked, 'Linked', 2)  #479 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #479 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_45[1]  #479 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #479 (line in Coconut source)
                if _coconut_case_match_check_0:  #479 (line in Coconut source)
                    inner = _coconut_match_set_name_inner  #479 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #479 (line in Coconut source)
            return _coconut_tail_call_of(after)(longest, column, (inner, rest))  #480 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #481 (line in Coconut source)
        if TYPE_CHECKING:  #481 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #481 (line in Coconut source)
        _coconut_case_match_check_0 = True  #481 (line in Coconut source)
        if _coconut_case_match_check_0:  #481 (line in Coconut source)
            _coconut_case_match_check_0 = False  #481 (line in Coconut source)
            if not _coconut_case_match_check_0:  #481 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, CarriageReturn):  #481 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_data_fields(_coconut_case_match_to_0, CarriageReturn, 'CarriageReturn', 0)  #481 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #481 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #481 (line in Coconut source)

            if not _coconut_case_match_check_0:  #481 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, NewLine):  #481 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_data_fields(_coconut_case_match_to_0, NewLine, 'NewLine', 0)  #481 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #481 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #481 (line in Coconut source)

            if not _coconut_case_match_check_0:  #481 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, BlankLines):  #481 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_data_fields(_coconut_case_match_to_0, BlankLines, 'BlankLines', 1)  #481 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #481 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #481 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #481 (line in Coconut source)
            return _coconut_tail_call_of(after)(max(longest, column), prefix, rest)  #482 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #483 (line in Coconut source)
        if TYPE_CHECKING:  #483 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #483 (line in Coconut source)
            _coconut_match_set_name_more = _coconut_sentinel  #483 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #483 (line in Coconut source)
            more = _coconut_sentinel  #483 (line in Coconut source)
            inner = _coconut_sentinel  #483 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Prefixed):  #483 (line in Coconut source)
            _coconut_match_temp_49 = _coconut_match_data_fields(_coconut_case_match_to_0, Prefixed, 'Prefixed', 2)  #483 (line in Coconut source)
            if _coconut_match_temp_49 is not None:  #483 (line in Coconut source)
                _coconut_match_set_name_more = _coconut_match_temp_49[0]  #483 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_49[1]  #483 (line in Coconut source)
                _coconut_case_match_check_0 = True  #483 (line in Coconut source)
        if _coconut_case_match_check_0:  #483 (line in Coconut source)
            more = _coconut_match_set_name_more  #483 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #483 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #483 (line in Coconut source)
            indent = prefix + realLength(more)  #484 (line in Coconut source)
            start = indent if column <= prefix else column  #485 (line in Coconut source)
            return _coconut_tail_call_of(after)(  #486 (line in Coconut source)
                *_offset(break_when, indent, longest, start, (inner, None)), rest)  #487 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #489 (line in Coconut source)
        if TYPE_CHECKING:  #489 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #489 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #489 (line in Coconut source)
            inner = _coconut_sentinel  #489 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Flush):  #489 (line in Coconut source)
            _coconut_match_temp_50 = _coconut_match_data_fields(_coconut_case_match_to_0, Flush, 'Flush', 1)  #489 (line in Coconut source)
            if _coconut_match_temp_50 is not None:  #489 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_50[0]  #489 (line in Coconut source)
                _coconut_case_match_check_0 = True  #489 (line in Coconut source)
        if _coconut_case_match_check_0:  #489 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #489 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #489 (line in Coconut source)
            return _coconut_tail_call_of(after)(*_offset(break_when, 0, longest, column, (inner, None)), rest)  #490 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #491 (line in Coconut source)
        if TYPE_CHECKING:  #491 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #491 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, BreakingSpace):  #491 (line in Coconut source)
            _coconut_match_temp_51 = _coconut_match_data_fields(_coconut_case_match_to_0, BreakingSpace, 'BreakingSpace', 0)  #491 (line in Coconut source)
            if _coconut_match_temp_51 is not None:  #491 (line in Coconut source)
                _coconut_case_match_check_0 = True  #491 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #491 (line in Coconut source)
            if break_when(column):  #493 (line in Coconut source)
                return _coconut_tail_call_of(after)(max(longest, column), prefix, rest)  #493 (line in Coconut source)
            return _coconut_tail_call_of(after)(longest, column + 1, rest)  #494 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #496 (line in Coconut source)
        if TYPE_CHECKING:  #496 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #496 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #496 (line in Coconut source)
            s = _coconut_sentinel  #496 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, AfterBreak):  #496 (line in Coconut source)
            _coconut_match_temp_52 = _coconut_match_data_fields(_coconut_case_match_to_0, AfterBreak, 'AfterBreak', 1)  #496 (line in Coconut source)
            if _coconut_match_temp_52 is not None:  #496 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_52[0]  #496 (line in Coconut source)
                _coconut_case_match_check_0 = True  #496 (line in Coconut source)
        if _coconut_case_match_check_0:  #496 (line in Coconut source)
            s = _coconut_match_set_name_s  #496 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #496 (line in Coconut source)
            return _coconut_tail_call_of(after)(  #497 (line in Coconut source)
                longest, column + (realLength(s) if column == prefix else 0), rest)  #498 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #500 (line in Coconut source)
        if TYPE_CHECKING:  #500 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #500 (line in Coconut source)
            _coconut_match_set_name_before = _coconut_sentinel  #500 (line in Coconut source)
            _coconut_match_set_name_later = _coconut_sentinel  #500 (line in Coconut source)
            before = _coconut_sentinel  #500 (line in Coconut source)
            later = _coconut_sentinel  #500 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Concat):  #500 (line in Coconut source)
            _coconut_match_temp_53 = _coconut_match_data_fields(_coconut_case_match_to_0, Concat, 'Concat', 2)  #500 (line in Coconut source)
            if _coconut_match_temp_53 is not None:  #500 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_temp_53[0]  #500 (line in Coconut source)
                _coconut_match_set_name_later = _coconut_match_temp_53[1]  #500 (line in Coconut source)
                _coconut_case_match_check_0 = True  #500 (line in Coconut source)
        if _coconut_case_match_check_0:  #500 (line in Coconut source)
            before = _coconut_match_set_name_before  #500 (line in Coconut source)
            later = _coconut_match_set_name_later  #500 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #500 (line in Coconut source)
            return _coconut_tail_call_of(after)(longest, column, (before, (later, rest)))  #501 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #502 (line in Coconut source)
        if TYPE_CHECKING:  #502 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #502 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #502 (line in Coconut source)
            inner = _coconut_sentinel  #502 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, BeforeNonBlank):  #502 (line in Coconut source)
            _coconut_match_temp_54 = _coconut_match_data_fields(_coconut_case_match_to_0, BeforeNonBlank, 'BeforeNonBlank', 1)  #502 (line in Coconut source)
            if _coconut_match_temp_54 is not None:  #502 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_54[0]  #502 (line in Coconut source)
                _coconut_case_match_check_0 = True  #502 (line in Coconut source)
        if _coconut_case_match_check_0:  #502 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #502 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #502 (line in Coconut source)
            shown = rest is not None and _is_non_blank(rest[0])  #503 (line in Coconut source)
            return _coconut_tail_call_of(after)(longest, column, (inner, rest) if shown else rest)  #504 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #505 (line in Coconut source)
        if TYPE_CHECKING:  #505 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #505 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Empty):  #505 (line in Coconut source)
            _coconut_match_temp_55 = _coconut_match_data_fields(_coconut_case_match_to_0, Empty, 'Empty', 0)  #505 (line in Coconut source)
            if _coconut_match_temp_55 is not None:  #505 (line in Coconut source)
                _coconut_case_match_check_0 = True  #505 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #505 (line in Coconut source)
            return _coconut_tail_call_of(after)(longest, column, rest)  #506 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #476 (line in Coconut source)
        if TYPE_CHECKING:  #476 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #476 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Text) or _coconut.isinstance(_coconut_case_match_to_0, Block) or _coconut.isinstance(_coconut_case_match_to_0, VFill) or _coconut.isinstance(_coconut_case_match_to_0, CookedText) or _coconut.isinstance(_coconut_case_match_to_0, Styled) or _coconut.isinstance(_coconut_case_match_to_0, Linked) or _coconut.isinstance(_coconut_case_match_to_0, CarriageReturn) or _coconut.isinstance(_coconut_case_match_to_0, NewLine) or _coconut.isinstance(_coconut_case_match_to_0, BlankLines) or _coconut.isinstance(_coconut_case_match_to_0, Prefixed) or _coconut.isinstance(_coconut_case_match_to_0, Flush) or _coconut.isinstance(_coconut_case_match_to_0, BreakingSpace) or _coconut.isinstance(_coconut_case_match_to_0, AfterBreak) or _coconut.isinstance(_coconut_case_match_to_0, Concat) or _coconut.isinstance(_coconut_case_match_to_0, BeforeNonBlank) or _coconut.isinstance(_coconut_case_match_to_0, Empty):  #476 (line in Coconut source)
                _coconut.match_already_handled()  #476 (line in Coconut source)
            else:  #476 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #476 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #476 (line in Coconut source)
            assert not _coconut.isinstance(doc, (Text, Block, VFill, CookedText, Styled, Linked, CarriageReturn, NewLine, BlankLines, Prefixed, Flush, BreakingSpace, AfterBreak, Concat, BeforeNonBlank, Empty))  #476 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_offset)  #461 (line in Coconut source)


if TYPE_CHECKING:  #509 (line in Coconut source)
    @_coconut_tco  #509 (line in Coconut source)
    def _is_non_blank(doc: Doc) -> bool:  #509 (line in Coconut source)

        if _coconut.isinstance(doc, Text):  #511 (line in Coconut source)
            return True  #511 (line in Coconut source)
        if _coconut.isinstance(doc, BeforeNonBlank):  #512 (line in Coconut source)
            _coconut_case_doc_6 = doc.doc  #512 (line in Coconut source)
            return _is_non_blank(_coconut_case_doc_6)  #512 (line in Coconut source)
        if _coconut.isinstance(doc, Flush):  #513 (line in Coconut source)
            _coconut_case_doc_7 = doc.doc  #513 (line in Coconut source)
            return _is_non_blank(_coconut_case_doc_7)  #513 (line in Coconut source)
        if _coconut.isinstance(doc, Concat):  #514 (line in Coconut source)
            _coconut_case_doc_8 = doc.before  #514 (line in Coconut source)
            return _is_non_blank(_coconut_case_doc_8)  #514 (line in Coconut source)
        return False  #515 (line in Coconut source)


else:  #509 (line in Coconut source)
    @_coconut_tco  #509 (line in Coconut source)
    @_coconut_match_params('1 doc', {"doc": 'Doc', "return": 'bool'})  #509 (line in Coconut source)
    def _is_non_blank(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #509 (line in Coconut source)

        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #509 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #509 (line in Coconut source)
        while True:  #509 (line in Coconut source)
            _coconut_match_check_6 = False  # type: _coconut.bool  #509 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #509 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #509 (line in Coconut source)
            if not _coconut_match_check_6:  #511 (line in Coconut source)
                if _coconut_match_args_len == 1:  #511 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[0]  #511 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_56, Text):  #511 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_data_fields(_coconut_match_temp_56, Text, 'Text', 2)  #511 (line in Coconut source)
                        if _coconut_match_temp_57 is not None:  #511 (line in Coconut source)
                            if not _coconut_match_kwargs:  #511 (line in Coconut source)
                                _coconut_match_check_6 = True  #511 (line in Coconut source)
                if _coconut_match_check_6:  #511 (line in Coconut source)

                    return True  #511 (line in Coconut source)

            if not _coconut_match_check_6:  #512 (line in Coconut source)
                if _coconut_match_args_len == 1:  #512 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[0]  #512 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_58, BeforeNonBlank):  #512 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_data_fields(_coconut_match_temp_58, BeforeNonBlank, 'BeforeNonBlank', 1)  #512 (line in Coconut source)
                        if _coconut_match_temp_59 is not None:  #512 (line in Coconut source)
                            _coconut_match_set_name_doc = _coconut_match_temp_59[0]  #512 (line in Coconut source)
                            if not _coconut_match_kwargs:  #512 (line in Coconut source)
                                _coconut_match_check_6 = True  #512 (line in Coconut source)
                if _coconut_match_check_6:  #512 (line in Coconut source)
                    doc = _coconut_match_set_name_doc  #512 (line in Coconut source)

                    try:  #512 (line in Coconut source)
                        _coconut_tre_check_0 = _is_non_blank is _coconut_recursive_func_2  #512 (line in Coconut source)
                    except _coconut.NameError:  #512 (line in Coconut source)
                        _coconut_tre_check_0 = False  #512 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #512 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(doc)  #512 (line in Coconut source)
                        continue  #512 (line in Coconut source)
                    else:  #512 (line in Coconut source)
                        return _coconut_tail_call_of(_is_non_blank)(doc)  #512 (line in Coconut source)


            if not _coconut_match_check_6:  #513 (line in Coconut source)
                if _coconut_match_args_len == 1:  #513 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[0]  #513 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_60, Flush):  #513 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_match_data_fields(_coconut_match_temp_60, Flush, 'Flush', 1)  #513 (line in Coconut source)
                        if _coconut_match_temp_61 is not None:  #513 (line in Coconut source)
                            _coconut_match_set_name_doc = _coconut_match_temp_61[0]  #513 (line in Coconut source)
                            if not _coconut_match_kwargs:  #513 (line in Coconut source)
                                _coconut_match_check_6 = True  #513 (line in Coconut source)
                if _coconut_match_check_6:  #513 (line in Coconut source)
                    doc = _coconut_match_set_name_doc  #513 (line in Coconut source)

                    try:  #513 (line in Coconut source)
                        _coconut_tre_check_0 = _is_non_blank is _coconut_recursive_func_2  #513 (line in Coconut source)
                    except _coconut.NameError:  #513 (line in Coconut source)
                        _coconut_tre_check_0 = False  #513 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #513 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(doc)  #513 (line in Coconut source)
                        continue  #513 (line in Coconut source)
                    else:  #513 (line in Coconut source)
                        return _coconut_tail_call_of(_is_non_blank)(doc)  #513 (line in Coconut source)


            if not _coconut_match_check_6:  #514 (line in Coconut source)
                if _coconut_match_args_len == 1:  #514 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[0]  #514 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_62, Concat):  #514 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_data_fields(_coconut_match_temp_62, Concat, 'Concat', 2)  #514 (line in Coconut source)
                        if _coconut_match_temp_63 is not None:  #514 (line in Coconut source)
                            _coconut_match_set_name_doc = _coconut_match_temp_63[0]  #514 (line in Coconut source)
                            if not _coconut_match_kwargs:  #514 (line in Coconut source)
                                _coconut_match_check_6 = True  #514 (line in Coconut source)
                if _coconut_match_check_6:  #514 (line in Coconut source)
                    doc = _coconut_match_set_name_doc  #514 (line in Coconut source)

                    try:  #514 (line in Coconut source)
                        _coconut_tre_check_0 = _is_non_blank is _coconut_recursive_func_2  #514 (line in Coconut source)
                    except _coconut.NameError:  #514 (line in Coconut source)
                        _coconut_tre_check_0 = False  #514 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #514 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(doc)  #514 (line in Coconut source)
                        continue  #514 (line in Coconut source)
                    else:  #514 (line in Coconut source)
                        return _coconut_tail_call_of(_is_non_blank)(doc)  #514 (line in Coconut source)


            if not _coconut_match_check_6:  #515 (line in Coconut source)
                if _coconut_match_args_len == 1:  #515 (line in Coconut source)
                    if not _coconut_match_kwargs:  #515 (line in Coconut source)
                        _coconut_match_check_6 = True  #515 (line in Coconut source)
                if _coconut_match_check_6:  #515 (line in Coconut source)

                    return False  #515 (line in Coconut source)



            if _coconut_match_check_6 is False:  #509 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _is_non_blank', _coconut_match_args, _coconut_match_kwargs)  #509 (line in Coconut source)
            return None  #509 (line in Coconut source)

    _coconut_recursive_func_2 = _is_non_blank  #509 (line in Coconut source)



def offset(doc: _coconut.typing.Union[Doc, str]) -> int:  #518 (line in Coconut source)
    """
    offset :: (IsString a, HasChars a) => Doc a -> Int
    -- how wide doc is, if no line is broken at a space
    """  #522 (line in Coconut source)
    return max(_offset(const(False), 0, 0, 0, (_doc(doc), None)))  #523 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(offset)  #518 (line in Coconut source)


def minOffset(doc: _coconut.typing.Union[Doc, str]) -> int:  #526 (line in Coconut source)
    """
    minOffset :: HasChars a => Doc a -> Int
    -- how wide doc is, if lines are broken at every space
    """  #530 (line in Coconut source)
    return max(_offset((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())), 0, 0, 0, (_doc(doc), None)))  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minOffset)  #526 (line in Coconut source)


def updateColumn(doc: _coconut.typing.Union[Doc, str], column: int) -> int:  #534 (line in Coconut source)
    """
    updateColumn :: HasChars a => Doc a -> Int -> Int
    -- the column that doc ends at, if it starts at that one
    """  #538 (line in Coconut source)
    return _offset(const(False), 0, 0, column, (_doc(doc), None))[1]  #539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateColumn)  #534 (line in Coconut source)


def height(doc: _coconut.typing.Union[Doc, str]) -> int:  #542 (line in Coconut source)
    """
    height :: HasChars a => Doc a -> Int
    -- how many lines doc has, if it isn't wrapped
    """  #546 (line in Coconut source)
    return len(render(nothing, doc).split("\n"))  #547 (line in Coconut source)


# Blocks:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(height)  #542 (line in Coconut source)


@_coconut_tco  #553 (line in Coconut source)
def _split_lines(text: Attributed) -> _coconut.typing.Sequence[Attributed]:  #553 (line in Coconut source)
    return _coconut_tail_call_of(_split_attrs)(text.attrs, (), ())  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_lines)  #553 (line in Coconut source)


if TYPE_CHECKING:  #556 (line in Coconut source)
    @_coconut_tco  #556 (line in Coconut source)
    def _split_attrs(attrs: _coconut.typing.Sequence[Attr], line: _coconut.typing.Sequence[Attr], lines: _coconut.typing.Sequence[Attributed]) -> _coconut.typing.Sequence[Attributed]:  #556 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((attrs,)))  #558 (line in Coconut source)
        if _coconut.isinstance(attrs, _coconut.abc.Sequence) and not _coconut.isinstance(attrs, (_coconut.str, _coconut.bytes)) and _coconut.len(attrs) == 0:  #558 (line in Coconut source)
            return (*lines, Attributed(line))  #558 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((attrs,)))  #559 (line in Coconut source)
        _coconut_case_item_1 = attrs  #559 (line in Coconut source)
        if _coconut.bool():  #559 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #559 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) >= 1  #559 (line in Coconut source)
            attr = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #559 (line in Coconut source)
            _coconut_case_attrs_0 = _coconut.list(_coconut_case_item_1)[1:]  #559 (line in Coconut source)
            first, *rest = (attr._replace(text=s) for s in attr.text.split("\n"))  #560 (line in Coconut source)
            return (  #561 (line in Coconut source)
                _split_attrs(tuple(_coconut_case_attrs_0), (*line, first), lines) if not rest else  #562 (line in Coconut source)
                _split_attrs(  #563 (line in Coconut source)
                    tuple(_coconut_case_attrs_0),  #564 (line in Coconut source)
                    (rest[-1],),  #565 (line in Coconut source)
                    (*lines, Attributed((*line, first)), *map(_singleton, rest[:-1]))))  #566 (line in Coconut source)


        raise _coconut.NotImplementedError  #556 (line in Coconut source)
else:  #556 (line in Coconut source)
    @_coconut_tco  #556 (line in Coconut source)
    @_coconut_match_params('1 attrs, line, lines', {"attrs": '_coconut.typing.Sequence[Attr]', "line": '_coconut.typing.Sequence[Attr]', "lines": '_coconut.typing.Sequence[Attributed]', "return": '_coconut.typing.Sequence[Attributed]'})  #556 (line in Coconut source)
    def _split_attrs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #556 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #556 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #556 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #556 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #556 (line in Coconut source)
        if not _coconut_match_check_7:  #558 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #558 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("line" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("lines" in _coconut_match_kwargs)):  #558 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0]  #558 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("line")  #558 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("lines")  #558 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list) or _coconut.isinstance(_coconut_match_temp_64, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_64, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_64) == 0):  #558 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_temp_65  #558 (line in Coconut source)
                    _coconut_match_set_name_lines = _coconut_match_temp_66  #558 (line in Coconut source)
                    if not _coconut_match_kwargs:  #558 (line in Coconut source)
                        _coconut_match_check_7 = True  #558 (line in Coconut source)
            if _coconut_match_check_7:  #558 (line in Coconut source)
                line = _coconut_match_set_name_line  #558 (line in Coconut source)
                lines = _coconut_match_set_name_lines  #558 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_64, _coconut.str_like_types)):  #558 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((), line, lines)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #558 (line in Coconut source)

                return (*lines, Attributed(line))  #558 (line in Coconut source)

        if not _coconut_match_check_7:  #559 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #559 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("line" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("lines" in _coconut_match_kwargs)):  #559 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)):  #559 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut.list(_coconut_match_args[0])  #559 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("line")  #559 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("lines")  #559 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_67) >= 1:  #559 (line in Coconut source)
                        _coconut_match_set_name_attr = _coconut_match_temp_67[0]  #559 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_68  #559 (line in Coconut source)
                        _coconut_match_set_name_lines = _coconut_match_temp_69  #559 (line in Coconut source)
                        _coconut_match_temp_70 = _coconut_match_temp_67[1:]  #559 (line in Coconut source)
                        _coconut_match_set_name_attrs = _coconut_match_temp_70  #559 (line in Coconut source)
                        if not _coconut_match_kwargs:  #559 (line in Coconut source)
                            _coconut_match_check_7 = True  #559 (line in Coconut source)
            if _coconut_match_check_7:  #559 (line in Coconut source)
                attr = _coconut_match_set_name_attr  #559 (line in Coconut source)
                attrs = _coconut_match_set_name_attrs  #559 (line in Coconut source)
                line = _coconut_match_set_name_line  #559 (line in Coconut source)
                lines = _coconut_match_set_name_lines  #559 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #559 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((attr, *attrs), line, lines)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #559 (line in Coconut source)

                first, *rest = (attr._replace(text=s) for s in attr.text.split("\n"))  #560 (line in Coconut source)
                if not rest:  #562 (line in Coconut source)
                    return _coconut_tail_call_of(_split_attrs)(tuple(attrs), (*line, first), lines)  #562 (line in Coconut source)
                return _coconut_tail_call_of(_split_attrs)(  #563 (line in Coconut source)
                        tuple(attrs),  #564 (line in Coconut source)
                        (rest[-1],),  #565 (line in Coconut source)
                        (*lines, Attributed((*line, first)), *map(_singleton, rest[:-1])))  #566 (line in Coconut source)



        if _coconut_match_check_7 is False:  #556 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _split_attrs', _coconut_match_args, _coconut_match_kwargs)  #556 (line in Coconut source)




def _chop_line(width: int, line: Attributed) -> _coconut.typing.Sequence[Attributed]:  #571 (line in Coconut source)
    """A line in pieces that are no wider than width, if its characters aren't."""  #572 (line in Coconut source)
    if realLength(str(line)) <= width:  #573 (line in Coconut source)
        return (line,)  #574 (line in Coconut source)

    def add(  #576 (line in Coconut source)
        acc: (_coconut.typing.Tuple[int, _coconut.typing.Sequence[Attr], _coconut.typing.Sequence[Attributed]]),  #577 (line in Coconut source)
        item: (_coconut.typing.Tuple[Attr, str])) -> (  #578 (line in Coconut source)
        _coconut.typing.Tuple[int, _coconut.typing.Sequence[Attr], _coconut.typing.Sequence[Attributed]]):  #579 (line in Coconut source)
        column, pieces, lines = acc  #580 (line in Coconut source)
        attr, c = item  #581 (line in Coconut source)
        wide = charWidth(c)  #582 (line in Coconut source)
        piece = attr._replace(text=c)  #583 (line in Coconut source)
        if column + wide > width and column > 0:  #584 (line in Coconut source)
            return wide, (piece,), (*lines, _merged(pieces))  #585 (line in Coconut source)
        return column + wide, (*pieces, piece), lines  #586 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(add, None,  #576 (line in Coconut source)
        lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "Attr": lambda: Attr, "Attributed": lambda: Attributed,  #577 (line in Coconut source)
        "str": lambda: str})  #578 (line in Coconut source)


    _, last, lines = reduce(  #588 (line in Coconut source)
        add, ((attr, c) for attr in line.attrs for c in attr.text), (0, (), ()))  #589 (line in Coconut source)
    return (*lines, _merged(last))  #591 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chop_line)  #571 (line in Coconut source)


@_coconut_tco  #594 (line in Coconut source)
def _merged(pieces: _coconut.typing.Sequence[Attr]) -> Attributed:  #594 (line in Coconut source)
    """Characters, with those that have the same font and link put together."""  #595 (line in Coconut source)
    if TYPE_CHECKING:  #597 (line in Coconut source)
        def _coconut_where_add_0(acc: _coconut.typing.Sequence[Attr], piece: Attr) -> _coconut.typing.Sequence[Attr]:  #597 (line in Coconut source)

            _coconut.must_not_be_text(_coconut.matched_text((acc,)))  #599 (line in Coconut source)
            _coconut_case_item_2 = acc  #599 (line in Coconut source)
            if _coconut.bool():  #599 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #599 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_2) >= 1  #599 (line in Coconut source)
                last = _coconut_case_item_2[-1]  # pyright: ignore[reportGeneralTypeIssues]  #599 (line in Coconut source)
                before = _coconut.list(_coconut_case_item_2)[0:-1]  #600 (line in Coconut source)
                if (last.font == piece.font and last.link == piece.link):  #600 (line in Coconut source)
                    return (*before, last._replace(text=last.text + piece.text))  #601 (line in Coconut source)
            return (*acc, piece)  #602 (line in Coconut source)


    else:  #597 (line in Coconut source)
        @_coconut_match_params('0 acc, piece', {"acc": '_coconut.typing.Sequence[Attr]', "piece": 'Attr', "return": '_coconut.typing.Sequence[Attr]'}, closure={"_coconut": lambda: _coconut, "Attr": lambda: Attr})  #597 (line in Coconut source)
        def _coconut_where_add_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #597 (line in Coconut source)

            _coconut_match_check_8 = False  # type: _coconut.bool  #597 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #597 (line in Coconut source)

            _coconut_match_iterators_0 = _coconut_match_iterators()  #597 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #597 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #597 (line in Coconut source)
            if not _coconut_match_check_8:  #599 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #599 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("piece" in _coconut_match_kwargs)):  #599 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)):  #599 (line in Coconut source)
                        _coconut_match_temp_71 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[0]), _coconut_match_args[0]))  #599 (line in Coconut source)
                        _coconut_match_temp_72 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("piece")  #599 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_71) >= 1:  #599 (line in Coconut source)
                            _coconut_match_set_name_last = _coconut_match_temp_71[-1]  #599 (line in Coconut source)
                            _coconut_match_set_name_piece = _coconut_match_temp_72  #599 (line in Coconut source)
                            _coconut_match_temp_73 = _coconut_match_temp_71[:-1]  #599 (line in Coconut source)
                            _coconut_match_set_name_before = _coconut_match_temp_73  #599 (line in Coconut source)
                            if not _coconut_match_kwargs:  #599 (line in Coconut source)
                                _coconut_match_check_8 = True  #599 (line in Coconut source)
                if _coconut_match_check_8:  #599 (line in Coconut source)
                    last = _coconut_match_set_name_last  #599 (line in Coconut source)
                    before = _coconut_match_set_name_before  #599 (line in Coconut source)
                    piece = _coconut_match_set_name_piece  #599 (line in Coconut source)
                    if (last.font == piece.font and last.link == piece.link):  #600 (line in Coconut source)
                        if _coconut_match_iterators_0 and not TYPE_CHECKING:  #599 (line in Coconut source)
                            _coconut_match_iterators_0.clear()  #599 (line in Coconut source)
                        if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #599 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((*before, last), piece if (last.font == piece.font and last.link == piece.link))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #599 (line in Coconut source)

                        return (*before, last._replace(text=last.text + piece.text))  #601 (line in Coconut source)
                    else:  #600 (line in Coconut source)
                        _coconut_match_check_8 = False  #599 (line in Coconut source)

            if not _coconut_match_check_8:  #602 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #602 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("piece" in _coconut_match_kwargs)):  #602 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("acc")  #602 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("piece")  #602 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_match_temp_74  #602 (line in Coconut source)
                    _coconut_match_set_name_piece = _coconut_match_temp_75  #602 (line in Coconut source)
                    if not _coconut_match_kwargs:  #602 (line in Coconut source)
                        _coconut_match_check_8 = True  #602 (line in Coconut source)
                if _coconut_match_check_8:  #602 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #602 (line in Coconut source)
                    piece = _coconut_match_set_name_piece  #602 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #602 (line in Coconut source)
                        acc, = _coconut_match_iterators_0.finish((0,), acc)  #602 (line in Coconut source)

                    return (*acc, piece)  #602 (line in Coconut source)



            if _coconut_match_check_8 is False:  #597 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def add', _coconut_match_args, _coconut_match_kwargs)  #597 (line in Coconut source)




    return _coconut_tail_call_of(_fromList)(reduce(_coconut_where_add_0, pieces, ()))  #596 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merged)  #594 (line in Coconut source)


@_coconut_tco  #605 (line in Coconut source)
def _block(filler: _coconut.typing.Callable[[Attributed], Attributed], width: int, doc: _coconut.typing.Union[Doc, str]) -> Doc:  #605 (line in Coconut source)
    while True:  #605 (line in Coconut source)
        if width < 1 and not isEmpty(doc):  #606 (line in Coconut source)
            try:  #607 (line in Coconut source)
                _coconut_tre_check_0 = _block is _coconut_recursive_func_3  #607 (line in Coconut source)
            except _coconut.NameError:  #607 (line in Coconut source)
                _coconut_tre_check_0 = False  #607 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #607 (line in Coconut source)
                (filler, width, doc,) = (filler, 1, doc,)  #607 (line in Coconut source)
                continue  #607 (line in Coconut source)
            else:  #607 (line in Coconut source)
                return _coconut_tail_call_of(_block)(filler, 1, doc)  #607 (line in Coconut source)

        lines = _split_lines(_fromList(_output(Just(width), _doc(doc))))  #608 (line in Coconut source)
        used = lines[:-1] if not str(lines[-1]) else lines  #609 (line in Coconut source)
        return Block(  #610 (line in Coconut source)
            width, (tuple)((map)(filler, (flatten)((map)(_coconut_partial(_chop_line, width), used)))))  #611 (line in Coconut source)
        return None  #605 (line in Coconut source)


_coconut_recursive_func_3 = _block  #605 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block)  #605 (line in Coconut source)


@_coconut_tco  #615 (line in Coconut source)
def _spaces(n: int) -> Attributed:  #615 (line in Coconut source)
    return _coconut_tail_call_of(_singleton)(Attr(nothing, baseFont, " " * max(0, n)))  #615 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_spaces)  #615 (line in Coconut source)


@_coconut_tco  #618 (line in Coconut source)
def _indented(n: int, line: Attributed) -> Attributed:  #618 (line in Coconut source)
    if n > 0:  #619 (line in Coconut source)
        return _coconut_tail_call_of(_spaces(n).__mappend__)(line)  #619 (line in Coconut source)
    return line  #619 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indented)  #618 (line in Coconut source)


@_coconut_tco  #622 (line in Coconut source)
def lblock(width: int, doc: _coconut.typing.Union[Doc, str]) -> Doc:  #622 (line in Coconut source)
    """
    lblock :: HasChars a => Int -> Doc a -> Doc a
    -- doc in a column of that width, on the left of it
    """  #626 (line in Coconut source)
    return _coconut_tail_call_of(_block)(ident, width, doc)  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lblock)  #622 (line in Coconut source)


@_coconut_tco  #630 (line in Coconut source)
def rblock(width: int, doc: _coconut.typing.Union[Doc, str]) -> Doc:  #630 (line in Coconut source)
    """
    rblock :: HasChars a => Int -> Doc a -> Doc a
    -- doc on the right of a column
    """  #634 (line in Coconut source)
    return _coconut_tail_call_of(_block)(lambda line: _indented(width - realLength(str(line)), line), width, doc)  #635 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rblock)  #630 (line in Coconut source)


@_coconut_tco  #638 (line in Coconut source)
def cblock(width: int, doc: _coconut.typing.Union[Doc, str]) -> Doc:  #638 (line in Coconut source)
    """
    cblock :: HasChars a => Int -> Doc a -> Doc a
    -- doc in the center of a column
    """  #642 (line in Coconut source)
    return _coconut_tail_call_of(_block)(lambda line: _indented((width - realLength(str(line))) // 2, line), width, doc)  #643 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cblock)  #638 (line in Coconut source)


def vfill(s: str) -> Doc:  #646 (line in Coconut source)
    """
    vfill :: HasChars a => a -> Doc a
    -- s, on each line of the blocks next to it, as the borders of a table are
    """  #650 (line in Coconut source)
    return VFill(realLength(s), s)  #651 (line in Coconut source)


# Rendering: a Doc is first made into a tuple of items, with marks where styles
# and links start and end, and then each item is laid out in turn.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vfill)  #646 (line in Coconut source)


class _Group(_coconut.NamedTuple("_Group", [("kind", 'str'), ("prefix", 'str'), ("items", 'T.Any')])):  #658 (line in Coconut source)
    __slots__ = ()  #658 (line in Coconut source)
    _coconut_is_data = True  #658 (line in Coconut source)
    __match_args__ = ('kind', 'prefix', 'items')  #658 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #658 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #658 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #658 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #658 (line in Coconut source)
    def __eq__(self, other):  #658 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #658 (line in Coconut source)
    def __hash__(self):  #658 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #658 (line in Coconut source)
    if not TYPE_CHECKING:  #658 (line in Coconut source)
        kind: str  #658 (line in Coconut source)
        prefix: str  #658 (line in Coconut source)
        items: T.Any  #658 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #658 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #658 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #658 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #658 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #658 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kind, prefix, items,) = _coconut.data_field_getters(3)  #658 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #658 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kind', 'prefix', 'items'))  #658 (line in Coconut source)
class _StyleOpen(_coconut.NamedTuple("_StyleOpen", [("style", 'StyleReq')])):  #659 (line in Coconut source)
    __slots__ = ()  #659 (line in Coconut source)
    _coconut_is_data = True  #659 (line in Coconut source)
    __match_args__ = ('style',)  #659 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #659 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #659 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #659 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #659 (line in Coconut source)
    def __eq__(self, other):  #659 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #659 (line in Coconut source)
    def __hash__(self):  #659 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #659 (line in Coconut source)
    if not TYPE_CHECKING:  #659 (line in Coconut source)
        style: StyleReq  #659 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #659 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #659 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #659 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #659 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #659 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (style,) = _coconut.data_field_getters(1)  #659 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #659 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('style',))  #659 (line in Coconut source)
class _StyleClose(_coconut.collections.namedtuple("_StyleClose", ())):  #660 (line in Coconut source)
    __slots__ = ()  #660 (line in Coconut source)
    _coconut_is_data = True  #660 (line in Coconut source)
    __match_args__ = ()  #660 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #660 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #660 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #660 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #660 (line in Coconut source)
    def __eq__(self, other):  #660 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #660 (line in Coconut source)
    def __hash__(self):  #660 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #660 (line in Coconut source)
    if not TYPE_CHECKING:  #660 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #660 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #660 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #660 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #660 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #660 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #660 (line in Coconut source)

class _LinkOpen(_coconut.NamedTuple("_LinkOpen", [("target", 'str')])):  #661 (line in Coconut source)
    __slots__ = ()  #661 (line in Coconut source)
    _coconut_is_data = True  #661 (line in Coconut source)
    __match_args__ = ('target',)  #661 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #661 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #661 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #661 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #661 (line in Coconut source)
    def __eq__(self, other):  #661 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #661 (line in Coconut source)
    def __hash__(self):  #661 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #661 (line in Coconut source)
    if not TYPE_CHECKING:  #661 (line in Coconut source)
        target: str  #661 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #661 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #661 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #661 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #661 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #661 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (target,) = _coconut.data_field_getters(1)  #661 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #661 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('target',))  #661 (line in Coconut source)
class _LinkClose(_coconut.collections.namedtuple("_LinkClose", ())):  #662 (line in Coconut source)
    __slots__ = ()  #662 (line in Coconut source)
    _coconut_is_data = True  #662 (line in Coconut source)
    __match_args__ = ()  #662 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #662 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #662 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #662 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #662 (line in Coconut source)
    def __eq__(self, other):  #662 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #662 (line in Coconut source)
    def __hash__(self):  #662 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #662 (line in Coconut source)
    if not TYPE_CHECKING:  #662 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #662 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #662 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #662 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #662 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #662 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #662 (line in Coconut source)


if TYPE_CHECKING:  #664 (line in Coconut source)
    _Item = _coconut.TypeAliasType("_Item", '_coconut.typing.Union[Doc, _Group, _StyleOpen, _StyleClose, _LinkOpen, _LinkClose]')  # type: _coconut.typing.TypeAlias  #664 (line in Coconut source)
else:  #664 (line in Coconut source)
    _Item = _coconut_type_alias('_Item', '_coconut.typing.Union[Doc, _Group, _StyleOpen, _StyleClose, _LinkOpen, _LinkClose]', _coconut.globals())  #664 (line in Coconut source)



def _flat(doc: Doc, linked: bool=False) -> _coconut.typing.Sequence[_Item]:  #667 (line in Coconut source)
    return tuple(flatten(  #667 (line in Coconut source)
        (_flat_part(part, linked) for part in _parts(doc))))  #668 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flat)  #667 (line in Coconut source)


if TYPE_CHECKING:  #672 (line in Coconut source)
    @_coconut_tco  #672 (line in Coconut source)
    def _flat_part(part: Doc, linked: bool) -> _coconut.typing.Sequence[_Item]:  #672 (line in Coconut source)
        """A part of a Doc as items, where linked is whether it's inside of a link."""  #672 (line in Coconut source)

        if _coconut.isinstance(part, Empty):  #675 (line in Coconut source)
            return ()  #675 (line in Coconut source)
        if _coconut.isinstance(part, Prefixed):  #676 (line in Coconut source)
            prefix = part.prefix  #676 (line in Coconut source)
            _coconut_case_doc_9 = part.doc  #676 (line in Coconut source)
            return _group("prefixed", prefix, _flat(_coconut_case_doc_9, linked))  #676 (line in Coconut source)
        if _coconut.isinstance(part, BeforeNonBlank):  #677 (line in Coconut source)
            _coconut_case_doc_10 = part.doc  #677 (line in Coconut source)
            return _group("before", "", _flat(_coconut_case_doc_10, linked))  #677 (line in Coconut source)
        if _coconut.isinstance(part, Flush):  #678 (line in Coconut source)
            _coconut_case_doc_11 = part.doc  #678 (line in Coconut source)
            return _group("flush", "", _flat(_coconut_case_doc_11, linked))  #678 (line in Coconut source)
        if _coconut.isinstance(part, AfterBreak):  #679 (line in Coconut source)
            s = part.text  #679 (line in Coconut source)
            return _group("after", "", _flat(literal(s), linked))  #679 (line in Coconut source)
        if _coconut.isinstance(part, Styled):  #680 (line in Coconut source)
            style = part.style  #680 (line in Coconut source)
            _coconut_case_doc_12 = part.doc  #680 (line in Coconut source)
            return (_StyleOpen(style), *_flat(_coconut_case_doc_12, linked), _StyleClose())  #681 (line in Coconut source)
        if _coconut.isinstance(part, Linked) and _coconut.isinstance(linked, _coconut.bool) and linked is True:  #682 (line in Coconut source)
            _coconut_case_doc_13 = part.doc  #682 (line in Coconut source)
            return _flat(_coconut_case_doc_13, True)  #682 (line in Coconut source)
        if _coconut.isinstance(part, Linked):  #683 (line in Coconut source)
            target = part.target  #683 (line in Coconut source)
            _coconut_case_doc_14 = part.doc  #683 (line in Coconut source)
            return (_LinkOpen(target), *_flat(_coconut_case_doc_14, True), _LinkClose())  #683 (line in Coconut source)
        return (part,)  #684 (line in Coconut source)


else:  #672 (line in Coconut source)
    @_coconut_tco  #672 (line in Coconut source)
    @_coconut_match_params('0 part, linked', {"part": 'Doc', "linked": 'bool', "return": '_coconut.typing.Sequence[_Item]'})  #672 (line in Coconut source)
    def _flat_part(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #672 (line in Coconut source)
        """A part of a Doc as items, where linked is whether it's inside of a link."""  #672 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #672 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #672 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #672 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #672 (line in Coconut source)
        if not _coconut_match_check_9:  #675 (line in Coconut source)
            if _coconut_match_args_len == 2:  #675 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0]  #675 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_76, Empty):  #675 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_data_fields(_coconut_match_temp_76, Empty, 'Empty', 0)  #675 (line in Coconut source)
                    if _coconut_match_temp_77 is not None:  #675 (line in Coconut source)
                        if not _coconut_match_kwargs:  #675 (line in Coconut source)
                            _coconut_match_check_9 = True  #675 (line in Coconut source)
            if _coconut_match_check_9:  #675 (line in Coconut source)

                return ()  #675 (line in Coconut source)

        if not _coconut_match_check_9:  #676 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #676 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("linked" in _coconut_match_kwargs)):  #676 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[0]  #676 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("linked")  #676 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_78, Prefixed):  #676 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_data_fields(_coconut_match_temp_78, Prefixed, 'Prefixed', 2)  #676 (line in Coconut source)
                    _coconut_match_set_name_linked = _coconut_match_temp_79  #676 (line in Coconut source)
                    if _coconut_match_temp_80 is not None:  #676 (line in Coconut source)
                        _coconut_match_set_name_prefix = _coconut_match_temp_80[0]  #676 (line in Coconut source)
                        _coconut_match_set_name_doc = _coconut_match_temp_80[1]  #676 (line in Coconut source)
                        if not _coconut_match_kwargs:  #676 (line in Coconut source)
                            _coconut_match_check_9 = True  #676 (line in Coconut source)
            if _coconut_match_check_9:  #676 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #676 (line in Coconut source)
                doc = _coconut_match_set_name_doc  #676 (line in Coconut source)
                linked = _coconut_match_set_name_linked  #676 (line in Coconut source)

                return _coconut_tail_call_of(_group)("prefixed", prefix, _flat(doc, linked))  #676 (line in Coconut source)

        if not _coconut_match_check_9:  #677 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #677 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("linked" in _coconut_match_kwargs)):  #677 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[0]  #677 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("linked")  #677 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_81, BeforeNonBlank):  #677 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_match_data_fields(_coconut_match_temp_81, BeforeNonBlank, 'BeforeNonBlank', 1)  #677 (line in Coconut source)
                    _coconut_match_set_name_linked = _coconut_match_temp_82  #677 (line in Coconut source)
                    if _coconut_match_temp_83 is not None:  #677 (line in Coconut source)
                        _coconut_match_set_name_doc = _coconut_match_temp_83[0]  #677 (line in Coconut source)
                        if not _coconut_match_kwargs:  #677 (line in Coconut source)
                            _coconut_match_check_9 = True  #677 (line in Coconut source)
            if _coconut_match_check_9:  #677 (line in Coconut source)
                doc = _coconut_match_set_name_doc  #677 (line in Coconut source)
                linked = _coconut_match_set_name_linked  #677 (line in Coconut source)

                return _coconut_tail_call_of(_group)("before", "", _flat(doc, linked))  #677 (line in Coconut source)

        if not _coconut_match_check_9:  #678 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #678 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("linked" in _coconut_match_kwargs)):  #678 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[0]  #678 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("linked")  #678 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_84, Flush):  #678 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_match_data_fields(_coconut_match_temp_84, Flush, 'Flush', 1)  #678 (line in Coconut source)
                    _coconut_match_set_name_linked = _coconut_match_temp_85  #678 (line in Coconut source)
                    if _coconut_match_temp_86 is not None:  #678 (line in Coconut source)
                        _coconut_match_set_name_doc = _coconut_match_temp_86[0]  #678 (line in Coconut source)
                        if not _coconut_match_kwargs:  #678 (line in Coconut source)
                            _coconut_match_check_9 = True  #678 (line in Coconut source)
            if _coconut_match_check_9:  #678 (line in Coconut source)
                doc = _coconut_match_set_name_doc  #678 (line in Coconut source)
                linked = _coconut_match_set_name_linked  #678 (line in Coconut source)

                return _coconut_tail_call_of(_group)("flush", "", _flat(doc, linked))  #678 (line in Coconut source)

        if not _coconut_match_check_9:  #679 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #679 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("linked" in _coconut_match_kwargs)):  #679 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[0]  #679 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("linked")  #679 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_87, AfterBreak):  #679 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_data_fields(_coconut_match_temp_87, AfterBreak, 'AfterBreak', 1)  #679 (line in Coconut source)
                    _coconut_match_set_name_linked = _coconut_match_temp_88  #679 (line in Coconut source)
                    if _coconut_match_temp_89 is not None:  #679 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_89[0]  #679 (line in Coconut source)
                        if not _coconut_match_kwargs:  #679 (line in Coconut source)
                            _coconut_match_check_9 = True  #679 (line in Coconut source)
            if _coconut_match_check_9:  #679 (line in Coconut source)
                s = _coconut_match_set_name_s  #679 (line in Coconut source)
                linked = _coconut_match_set_name_linked  #679 (line in Coconut source)

                return _coconut_tail_call_of(_group)("after", "", _flat(literal(s), linked))  #679 (line in Coconut source)

        if not _coconut_match_check_9:  #680 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #680 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("linked" in _coconut_match_kwargs)):  #680 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[0]  #680 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("linked")  #680 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_90, Styled):  #680 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_data_fields(_coconut_match_temp_90, Styled, 'Styled', 2)  #680 (line in Coconut source)
                    _coconut_match_set_name_linked = _coconut_match_temp_91  #680 (line in Coconut source)
                    if _coconut_match_temp_92 is not None:  #680 (line in Coconut source)
                        _coconut_match_set_name_style = _coconut_match_temp_92[0]  #680 (line in Coconut source)
                        _coconut_match_set_name_doc = _coconut_match_temp_92[1]  #680 (line in Coconut source)
                        if not _coconut_match_kwargs:  #680 (line in Coconut source)
                            _coconut_match_check_9 = True  #680 (line in Coconut source)
            if _coconut_match_check_9:  #680 (line in Coconut source)
                style = _coconut_match_set_name_style  #680 (line in Coconut source)
                doc = _coconut_match_set_name_doc  #680 (line in Coconut source)
                linked = _coconut_match_set_name_linked  #680 (line in Coconut source)

                return (_StyleOpen(style), *_flat(doc, linked), _StyleClose())  #681 (line in Coconut source)

        if not _coconut_match_check_9:  #682 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #682 (line in Coconut source)
            if _coconut_match_args_len == 2:  #682 (line in Coconut source)
                if _coconut_match_args[1] is True:  #682 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_args[0]  #682 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_93, Linked):  #682 (line in Coconut source)
                        _coconut_match_temp_94 = _coconut_match_data_fields(_coconut_match_temp_93, Linked, 'Linked', 2)  #682 (line in Coconut source)
                        if _coconut_match_temp_94 is not None:  #682 (line in Coconut source)
                            _coconut_match_set_name_doc = _coconut_match_temp_94[1]  #682 (line in Coconut source)
                            if not _coconut_match_kwargs:  #682 (line in Coconut source)
                                _coconut_match_check_9 = True  #682 (line in Coconut source)
            if _coconut_match_check_9:  #682 (line in Coconut source)
                doc = _coconut_match_set_name_doc  #682 (line in Coconut source)

                return _coconut_tail_call_of(_flat)(doc, True)  #682 (line in Coconut source)

        if not _coconut_match_check_9:  #683 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #683 (line in Coconut source)
            if _coconut_match_args_len == 2:  #683 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[0]  #683 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_95, Linked):  #683 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_match_data_fields(_coconut_match_temp_95, Linked, 'Linked', 2)  #683 (line in Coconut source)
                    if _coconut_match_temp_96 is not None:  #683 (line in Coconut source)
                        _coconut_match_set_name_target = _coconut_match_temp_96[0]  #683 (line in Coconut source)
                        _coconut_match_set_name_doc = _coconut_match_temp_96[1]  #683 (line in Coconut source)
                        if not _coconut_match_kwargs:  #683 (line in Coconut source)
                            _coconut_match_check_9 = True  #683 (line in Coconut source)
            if _coconut_match_check_9:  #683 (line in Coconut source)
                target = _coconut_match_set_name_target  #683 (line in Coconut source)
                doc = _coconut_match_set_name_doc  #683 (line in Coconut source)

                return (_LinkOpen(target), *_flat(doc, True), _LinkClose())  #683 (line in Coconut source)

        if not _coconut_match_check_9:  #684 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #684 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("part" not in _coconut_match_kwargs):  #684 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_args[0]  #684 (line in Coconut source)
                if not _coconut_match_kwargs:  #684 (line in Coconut source)
                    _coconut_match_check_9 = True  #684 (line in Coconut source)
            if _coconut_match_check_9:  #684 (line in Coconut source)
                part = _coconut_match_set_name_part  #684 (line in Coconut source)

                return (part,)  #684 (line in Coconut source)



        if _coconut_match_check_9 is False:  #672 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _flat_part', _coconut_match_args, _coconut_match_kwargs)  #672 (line in Coconut source)




def _group(kind: str, prefix: str, items: _coconut.typing.Sequence[_Item]) -> _coconut.typing.Sequence[_Item]:  #687 (line in Coconut source)
    return (_Group(kind, prefix, items),) if items else ()  #688 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_group)  #687 (line in Coconut source)


if TYPE_CHECKING:  #691 (line in Coconut source)
    @_coconut_tco  #691 (line in Coconut source)
    def _merge_breaks(x: T.Any, y: T.Any) -> Maybe[Doc]:  #691 (line in Coconut source)
        """What a break is, together with the one after it, if that's one break."""  #691 (line in Coconut source)

        _coconut_case_item_3 = x  #694 (line in Coconut source)
        _coconut_case_item_4 = y  #694 (line in Coconut source)
        if _coconut.bool():  #694 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, BlankLines)  #694 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, BlankLines)  #694 (line in Coconut source)
            m = _coconut_case_item_3.lines  #694 (line in Coconut source)
            n = _coconut_case_item_4.lines  #694 (line in Coconut source)
            return Just(BlankLines(max(m, n)))  #694 (line in Coconut source)
        _coconut_case_item_5 = x  #695 (line in Coconut source)
        if _coconut.bool():  #695 (line in Coconut source)
            _coconut_case_y_0 = _coconut_sentinel  #695 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, BlankLines)  #695 (line in Coconut source)
            _coconut_case_x_1 = _coconut_case_item_5  #695 (line in Coconut source)
            if _is_breakable(_coconut_case_y_0):  #695 (line in Coconut source)
                return Just(_coconut_case_x_1)  #695 (line in Coconut source)
        _coconut_case_item_6 = x  #696 (line in Coconut source)
        _coconut_case_item_7 = y  #696 (line in Coconut source)
        if _coconut.bool():  #696 (line in Coconut source)
            _coconut_case_y_1 = _coconut_sentinel  #696 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, NewLine)  #696 (line in Coconut source)
            _coconut_case_x_2 = _coconut_case_item_6  #696 (line in Coconut source)
            return Just(_coconut_case_x_2)  #696 (line in Coconut source)
        _coconut_case_item_8 = x  #699 (line in Coconut source)
        _coconut_case_item_9 = y  #699 (line in Coconut source)
        if _coconut.bool():  #699 (line in Coconut source)
            _coconut_case_y_2 = _coconut_sentinel  #699 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, CarriageReturn)  #699 (line in Coconut source)
            _coconut_case_x_3 = _coconut_case_item_8  #699 (line in Coconut source)
            return Just(_coconut_case_x_3)  #700 (line in Coconut source)
        _coconut_case_item_10 = y  #701 (line in Coconut source)
        if _coconut.bool():  #701 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #701 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, BlankLines)  #701 (line in Coconut source)
            _coconut_case_y_3 = _coconut_case_item_10  #701 (line in Coconut source)
            if _is_breakable(_coconut_case_x_4):  #701 (line in Coconut source)
                return Just(_coconut_case_y_3)  #701 (line in Coconut source)
        _coconut_case_item_11 = x  #702 (line in Coconut source)
        if _coconut.bool():  #702 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, BreakingSpace)  #702 (line in Coconut source)
            _coconut_case_y_4 = y  #702 (line in Coconut source)
            if _is_breakable(_coconut_case_y_4):  #702 (line in Coconut source)
                return Just(_coconut_case_y_4)  #702 (line in Coconut source)
        return nothing  #703 (line in Coconut source)


else:  #691 (line in Coconut source)
    @_coconut_tco  #691 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'Maybe[Doc]'})  #691 (line in Coconut source)
    def _merge_breaks(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #691 (line in Coconut source)
        """What a break is, together with the one after it, if that's one break."""  #691 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #691 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #691 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #691 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #691 (line in Coconut source)
        if not _coconut_match_check_10:  #694 (line in Coconut source)
            if _coconut_match_args_len == 2:  #694 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[0]  #694 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[1]  #694 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_97, BlankLines)) and (_coconut.isinstance(_coconut_match_temp_98, BlankLines)):  #694 (line in Coconut source)
                    _coconut_match_temp_99 = _coconut_match_data_fields(_coconut_match_temp_97, BlankLines, 'BlankLines', 1)  #694 (line in Coconut source)
                    _coconut_match_temp_100 = _coconut_match_data_fields(_coconut_match_temp_98, BlankLines, 'BlankLines', 1)  #694 (line in Coconut source)
                    if (_coconut_match_temp_99 is not None) and (_coconut_match_temp_100 is not None):  #694 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_99[0]  #694 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_100[0]  #694 (line in Coconut source)
                        if not _coconut_match_kwargs:  #694 (line in Coconut source)
                            _coconut_match_check_10 = True  #694 (line in Coconut source)
            if _coconut_match_check_10:  #694 (line in Coconut source)
                m = _coconut_match_set_name_m  #694 (line in Coconut source)
                n = _coconut_match_set_name_n  #694 (line in Coconut source)

                return _coconut_tail_call_of(Just)(BlankLines(max(m, n)))  #694 (line in Coconut source)

        if not _coconut_match_check_10:  #695 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #695 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #695 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #695 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #695 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_101, BlankLines):  #695 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_101  #695 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_102  #695 (line in Coconut source)
                    if not _coconut_match_kwargs:  #695 (line in Coconut source)
                        _coconut_match_check_10 = True  #695 (line in Coconut source)
            if _coconut_match_check_10:  #695 (line in Coconut source)
                x = _coconut_match_set_name_x  #695 (line in Coconut source)
                y = _coconut_match_set_name_y  #695 (line in Coconut source)
                if _is_breakable(y):  #695 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(x)  #695 (line in Coconut source)
                else:  #695 (line in Coconut source)
                    _coconut_match_check_10 = False  #695 (line in Coconut source)

        if not _coconut_match_check_10:  #696 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #696 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #696 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #696 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #696 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_103, NewLine):  #696 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_103  #696 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_104, (BreakingSpace, CarriageReturn)):  #696 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_104  #696 (line in Coconut source)
                        if not _coconut_match_kwargs:  #696 (line in Coconut source)
                            _coconut_match_check_10 = True  #696 (line in Coconut source)
            if _coconut_match_check_10:  #696 (line in Coconut source)
                x = _coconut_match_set_name_x  #696 (line in Coconut source)
                y = _coconut_match_set_name_y  #696 (line in Coconut source)

                return _coconut_tail_call_of(Just)(  #696 (line in Coconut source)
                    x)  #697 (line in Coconut source)

        if not _coconut_match_check_10:  #699 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #699 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #699 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #699 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #699 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_105, CarriageReturn):  #699 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_105  #699 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_106, (BreakingSpace, CarriageReturn)):  #699 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_106  #699 (line in Coconut source)
                        if not _coconut_match_kwargs:  #699 (line in Coconut source)
                            _coconut_match_check_10 = True  #699 (line in Coconut source)
            if _coconut_match_check_10:  #699 (line in Coconut source)
                x = _coconut_match_set_name_x  #699 (line in Coconut source)
                y = _coconut_match_set_name_y  #699 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #700 (line in Coconut source)

        if not _coconut_match_check_10:  #701 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #701 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #701 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #701 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #701 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_107  #701 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_108, BlankLines):  #701 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_108  #701 (line in Coconut source)
                    if not _coconut_match_kwargs:  #701 (line in Coconut source)
                        _coconut_match_check_10 = True  #701 (line in Coconut source)
            if _coconut_match_check_10:  #701 (line in Coconut source)
                x = _coconut_match_set_name_x  #701 (line in Coconut source)
                y = _coconut_match_set_name_y  #701 (line in Coconut source)
                if _is_breakable(x):  #701 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(y)  #701 (line in Coconut source)
                else:  #701 (line in Coconut source)
                    _coconut_match_check_10 = False  #701 (line in Coconut source)

        if not _coconut_match_check_10:  #702 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #702 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #702 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], BreakingSpace):  #702 (line in Coconut source)
                    _coconut_match_temp_109 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #702 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_109  #702 (line in Coconut source)
                    if not _coconut_match_kwargs:  #702 (line in Coconut source)
                        _coconut_match_check_10 = True  #702 (line in Coconut source)
            if _coconut_match_check_10:  #702 (line in Coconut source)
                y = _coconut_match_set_name_y  #702 (line in Coconut source)
                if _is_breakable(y):  #702 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(y)  #702 (line in Coconut source)
                else:  #702 (line in Coconut source)
                    _coconut_match_check_10 = False  #702 (line in Coconut source)

        if not _coconut_match_check_10:  #703 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #703 (line in Coconut source)
            if _coconut_match_args_len == 2:  #703 (line in Coconut source)
                if not _coconut_match_kwargs:  #703 (line in Coconut source)
                    _coconut_match_check_10 = True  #703 (line in Coconut source)
            if _coconut_match_check_10:  #703 (line in Coconut source)

                return nothing  #703 (line in Coconut source)



        if _coconut_match_check_10 is False:  #691 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _merge_breaks', _coconut_match_args, _coconut_match_kwargs)  #691 (line in Coconut source)




@_coconut_tco  #706 (line in Coconut source)
def _normalized(items: _coconut.typing.Sequence[_Item]) -> _coconut.typing.Sequence[_Item]:  #706 (line in Coconut source)
    """Items without breaks that others make unnecessary."""  #707 (line in Coconut source)

    def add(acc: T.Any, item: _Item) -> T.Any:  #709 (line in Coconut source)
        """(acc is a linked list, backwards)"""  #710 (line in Coconut source)
        if acc is None:  #711 (line in Coconut source)
            return (item, None)  #712 (line in Coconut source)
        _coconut_case_match_to_1 = _merge_breaks(acc[0], item)  #713 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #714 (line in Coconut source)
        if TYPE_CHECKING:  #714 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #714 (line in Coconut source)
            _coconut_match_set_name_merged = _coconut_sentinel  #714 (line in Coconut source)
            merged = _coconut_sentinel  #714 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #714 (line in Coconut source)
            _coconut_match_temp_110 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #714 (line in Coconut source)
            if _coconut_match_temp_110 is not None:  #714 (line in Coconut source)
                _coconut_match_set_name_merged = _coconut_match_temp_110[0]  #714 (line in Coconut source)
                _coconut_case_match_check_1 = True  #714 (line in Coconut source)
        if _coconut_case_match_check_1:  #714 (line in Coconut source)
            merged = _coconut_match_set_name_merged  #714 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #714 (line in Coconut source)
            return (merged, acc[1])  #715 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #716 (line in Coconut source)
            if TYPE_CHECKING:  #716 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #716 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #716 (line in Coconut source)
                _coconut_match_temp_111 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #716 (line in Coconut source)
                if _coconut_match_temp_111 is not None:  #716 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #716 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #716 (line in Coconut source)
                return (item, acc)  #717 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #713 (line in Coconut source)
            if TYPE_CHECKING:  #713 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #713 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #713 (line in Coconut source)
                    _coconut.match_already_handled()  #713 (line in Coconut source)
                else:  #713 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #713 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #713 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(add, None, lambda: {"T": lambda: T, "_Item": lambda: _Item})  #709 (line in Coconut source)


    backwards = reduce(add, items, None)  #719 (line in Coconut source)
    last = (  #720 (line in Coconut source)
        None if backwards is None else  #721 (line in Coconut source)
        backwards[1] if (_coconut.isinstance)(backwards[0], BreakingSpace) else  #722 (line in Coconut source)
        (CarriageReturn(), backwards[1]) if _is_break(backwards[0]) else  #723 (line in Coconut source)
        backwards)  #724 (line in Coconut source)
    return _coconut_tail_call_of(_unlinked)(last)  #726 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_normalized)  #706 (line in Coconut source)


def _unlinked(linked: T.Any) -> T.Tuple[T.Any, ...]:  #729 (line in Coconut source)
    """A linked list that was built backwards, as a tuple."""  #730 (line in Coconut source)
    return (  #731 (line in Coconut source)
        (tuple)(  #736 (line in Coconut source)
        [_coconut_obj[0] for _coconut_obj in  #735 (line in Coconut source)
        (takewhile)(lambda node: node is not None,  #734 (line in Coconut source)
        (iterate)(_coconut.operator.itemgetter((1)), linked))])  #733 (line in Coconut source)
        )[::-1]  #737 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unlinked)  #729 (line in Coconut source)


def _is_breakable(item: T.Any) -> bool:  #740 (line in Coconut source)
    return (_coconut.isinstance)(item, (BreakingSpace, CarriageReturn, NewLine, BlankLines))  #741 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_breakable)  #740 (line in Coconut source)


def _is_mark(item: T.Any) -> bool:  #744 (line in Coconut source)
    return (_coconut.isinstance)(item, (_StyleOpen, _StyleClose, _LinkOpen, _LinkClose))  #745 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_mark)  #744 (line in Coconut source)


if TYPE_CHECKING:  #748 (line in Coconut source)
    @_coconut_tco  #748 (line in Coconut source)
    def _starts_blank(item: T.Any) -> bool:  #748 (line in Coconut source)

        if _coconut.isinstance(item, Text):  #750 (line in Coconut source)
            _coconut_case_s_3 = item.text  #750 (line in Coconut source)
            return _blank_start(_coconut_case_s_3)  #750 (line in Coconut source)
        if _coconut.isinstance(item, CookedText):  #751 (line in Coconut source)
            _coconut_case_s_4 = item.cooked  #751 (line in Coconut source)
            return _blank_start(str(_coconut_case_s_4))  #751 (line in Coconut source)
        if _coconut.isinstance(item, Block):  #752 (line in Coconut source)
            _coconut_case_n_4 = item.width  #752 (line in Coconut source)
            lines = item.lines  #752 (line in Coconut source)
            return _coconut_case_n_4 > 0 and all((_blank_start(str(line)) for line in lines))  #752 (line in Coconut source)
        if _coconut.isinstance(item, VFill):  #753 (line in Coconut source)
            _coconut_case_n_5 = item.width  #753 (line in Coconut source)
            _coconut_case_s_5 = item.text  #753 (line in Coconut source)
            return _coconut_case_n_5 > 0 and _blank_start(_coconut_case_s_5)  #753 (line in Coconut source)
        if _coconut.isinstance(item, _Group):  #754 (line in Coconut source)
            items = item.items  #754 (line in Coconut source)
            return _starts_blank(items[0])  #754 (line in Coconut source)
        return True  #755 (line in Coconut source)


else:  #748 (line in Coconut source)
    @_coconut_tco  #748 (line in Coconut source)
    @_coconut_match_params('1 item', {"item": 'T.Any', "return": 'bool'})  #748 (line in Coconut source)
    def _starts_blank(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #748 (line in Coconut source)

        def _coconut_mock_2(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #748 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #748 (line in Coconut source)
        while True:  #748 (line in Coconut source)
            _coconut_match_check_11 = False  # type: _coconut.bool  #748 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #748 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #748 (line in Coconut source)
            if not _coconut_match_check_11:  #750 (line in Coconut source)
                if _coconut_match_args_len == 1:  #750 (line in Coconut source)
                    _coconut_match_temp_112 = _coconut_match_args[0]  #750 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_112, Text):  #750 (line in Coconut source)
                        _coconut_match_temp_113 = _coconut_match_data_fields(_coconut_match_temp_112, Text, 'Text', 2)  #750 (line in Coconut source)
                        if _coconut_match_temp_113 is not None:  #750 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_113[1]  #750 (line in Coconut source)
                            if not _coconut_match_kwargs:  #750 (line in Coconut source)
                                _coconut_match_check_11 = True  #750 (line in Coconut source)
                if _coconut_match_check_11:  #750 (line in Coconut source)
                    s = _coconut_match_set_name_s  #750 (line in Coconut source)

                    return _coconut_tail_call_of(_blank_start)(s)  #750 (line in Coconut source)

            if not _coconut_match_check_11:  #751 (line in Coconut source)
                if _coconut_match_args_len == 1:  #751 (line in Coconut source)
                    _coconut_match_temp_114 = _coconut_match_args[0]  #751 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_114, CookedText):  #751 (line in Coconut source)
                        _coconut_match_temp_115 = _coconut_match_data_fields(_coconut_match_temp_114, CookedText, 'CookedText', 2)  #751 (line in Coconut source)
                        if _coconut_match_temp_115 is not None:  #751 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_115[1]  #751 (line in Coconut source)
                            if not _coconut_match_kwargs:  #751 (line in Coconut source)
                                _coconut_match_check_11 = True  #751 (line in Coconut source)
                if _coconut_match_check_11:  #751 (line in Coconut source)
                    s = _coconut_match_set_name_s  #751 (line in Coconut source)

                    return _coconut_tail_call_of(_blank_start)(str(s))  #751 (line in Coconut source)

            if not _coconut_match_check_11:  #752 (line in Coconut source)
                if _coconut_match_args_len == 1:  #752 (line in Coconut source)
                    _coconut_match_temp_116 = _coconut_match_args[0]  #752 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_116, Block):  #752 (line in Coconut source)
                        _coconut_match_temp_117 = _coconut_match_data_fields(_coconut_match_temp_116, Block, 'Block', 2)  #752 (line in Coconut source)
                        if _coconut_match_temp_117 is not None:  #752 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_117[0]  #752 (line in Coconut source)
                            _coconut_match_set_name_lines = _coconut_match_temp_117[1]  #752 (line in Coconut source)
                            if not _coconut_match_kwargs:  #752 (line in Coconut source)
                                _coconut_match_check_11 = True  #752 (line in Coconut source)
                if _coconut_match_check_11:  #752 (line in Coconut source)
                    n = _coconut_match_set_name_n  #752 (line in Coconut source)
                    lines = _coconut_match_set_name_lines  #752 (line in Coconut source)

                    return n > 0 and all((_blank_start(str(line)) for line in lines))  #752 (line in Coconut source)

            if not _coconut_match_check_11:  #753 (line in Coconut source)
                if _coconut_match_args_len == 1:  #753 (line in Coconut source)
                    _coconut_match_temp_118 = _coconut_match_args[0]  #753 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_118, VFill):  #753 (line in Coconut source)
                        _coconut_match_temp_119 = _coconut_match_data_fields(_coconut_match_temp_118, VFill, 'VFill', 2)  #753 (line in Coconut source)
                        if _coconut_match_temp_119 is not None:  #753 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_119[0]  #753 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_119[1]  #753 (line in Coconut source)
                            if not _coconut_match_kwargs:  #753 (line in Coconut source)
                                _coconut_match_check_11 = True  #753 (line in Coconut source)
                if _coconut_match_check_11:  #753 (line in Coconut source)
                    n = _coconut_match_set_name_n  #753 (line in Coconut source)
                    s = _coconut_match_set_name_s  #753 (line in Coconut source)

                    if TYPE_CHECKING:  #753 (line in Coconut source)
                        return n > 0 and _blank_start(s)  #753 (line in Coconut source)
                    else:  #753 (line in Coconut source)
                        _coconut_tail_operand_0 = n > 0  #753 (line in Coconut source)
                        if not _coconut_tail_operand_0:  #753 (line in Coconut source)
                            return _coconut_tail_operand_0  #753 (line in Coconut source)
                        return _coconut_tail_call_of(_blank_start)(s)  #753 (line in Coconut source)


            if not _coconut_match_check_11:  #754 (line in Coconut source)
                if _coconut_match_args_len == 1:  #754 (line in Coconut source)
                    _coconut_match_temp_120 = _coconut_match_args[0]  #754 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_120, _Group):  #754 (line in Coconut source)
                        _coconut_match_temp_121 = _coconut_match_temp_120 if _coconut_type(_coconut_match_temp_120) is _Group and _coconut.len(_coconut_match_temp_120) == 3 else _coconut_match_data_fields(_coconut_match_temp_120, _Group, '_Group', 3)  #754 (line in Coconut source)
                        if _coconut_match_temp_121 is not None:  #754 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_121[2]  #754 (line in Coconut source)
                            if not _coconut_match_kwargs:  #754 (line in Coconut source)
                                _coconut_match_check_11 = True  #754 (line in Coconut source)
                if _coconut_match_check_11:  #754 (line in Coconut source)
                    items = _coconut_match_set_name_items  #754 (line in Coconut source)

                    try:  #754 (line in Coconut source)
                        _coconut_tre_check_0 = _starts_blank is _coconut_recursive_func_4  #754 (line in Coconut source)
                    except _coconut.NameError:  #754 (line in Coconut source)
                        _coconut_tre_check_0 = False  #754 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #754 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(items[0])  #754 (line in Coconut source)
                        continue  #754 (line in Coconut source)
                    else:  #754 (line in Coconut source)
                        return _coconut_tail_call_of(_starts_blank)(items[0])  #754 (line in Coconut source)


            if not _coconut_match_check_11:  #755 (line in Coconut source)
                if _coconut_match_args_len == 1:  #755 (line in Coconut source)
                    if not _coconut_match_kwargs:  #755 (line in Coconut source)
                        _coconut_match_check_11 = True  #755 (line in Coconut source)
                if _coconut_match_check_11:  #755 (line in Coconut source)

                    return True  #755 (line in Coconut source)



            if _coconut_match_check_11 is False:  #748 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _starts_blank', _coconut_match_args, _coconut_match_kwargs)  #748 (line in Coconut source)
            return None  #748 (line in Coconut source)

    _coconut_recursive_func_4 = _starts_blank  #748 (line in Coconut source)



@_coconut_tco  #758 (line in Coconut source)
def _blank_start(s: str) -> bool:  #758 (line in Coconut source)
    return _coconut_tail_call_of(s[:1].isspace)()  #758 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_blank_start)  #758 (line in Coconut source)


if TYPE_CHECKING:  #761 (line in Coconut source)
    def _item_width(item: T.Any) -> int:  #761 (line in Coconut source)

        if (_coconut.isinstance(item, Text) or _coconut.isinstance(item, Block) or _coconut.isinstance(item, VFill) or _coconut.isinstance(item, CookedText)):  #763 (line in Coconut source)
            n = _coconut_sentinel  #763 (line in Coconut source)
            return n  #763 (line in Coconut source)
        return 0  #764 (line in Coconut source)


else:  #761 (line in Coconut source)
    @_coconut_match_params('1 item', {"item": 'T.Any', "return": 'int'})  #761 (line in Coconut source)
    def _item_width(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #761 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #761 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #761 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #761 (line in Coconut source)
        if not _coconut_match_check_12:  #763 (line in Coconut source)
            if _coconut_match_args_len == 1:  #763 (line in Coconut source)
                _coconut_match_temp_122 = _coconut_match_args[0]  #763 (line in Coconut source)
                if not _coconut_match_kwargs:  #763 (line in Coconut source)
                    _coconut_match_check_12 = True  #763 (line in Coconut source)
            if _coconut_match_check_12:  #763 (line in Coconut source)
                _coconut_match_check_12 = False  #763 (line in Coconut source)
                if not _coconut_match_check_12:  #763 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_122, Text):  #763 (line in Coconut source)
                        _coconut_match_temp_123 = _coconut_match_data_fields(_coconut_match_temp_122, Text, 'Text', 2)  #763 (line in Coconut source)
                        if _coconut_match_temp_123 is not None:  #763 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_123[0]  #763 (line in Coconut source)
                            _coconut_match_check_12 = True  #763 (line in Coconut source)
                    if _coconut_match_check_12:  #763 (line in Coconut source)
                        n = _coconut_match_set_name_n  #763 (line in Coconut source)

                if not _coconut_match_check_12:  #763 (line in Coconut source)
                    _coconut_match_temp_124 = _coconut_match_temp_122  #763 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_124, Block):  #763 (line in Coconut source)
                        _coconut_match_temp_125 = _coconut_match_data_fields(_coconut_match_temp_124, Block, 'Block', 2)  #763 (line in Coconut source)
                        if _coconut_match_temp_125 is not None:  #763 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_125[0]  #763 (line in Coconut source)
                            _coconut_match_check_12 = True  #763 (line in Coconut source)
                    if _coconut_match_check_12:  #763 (line in Coconut source)
                        n = _coconut_match_set_name_n  #763 (line in Coconut source)

                if not _coconut_match_check_12:  #763 (line in Coconut source)
                    _coconut_match_temp_126 = _coconut_match_temp_122  #763 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_126, VFill):  #763 (line in Coconut source)
                        _coconut_match_temp_127 = _coconut_match_data_fields(_coconut_match_temp_126, VFill, 'VFill', 2)  #763 (line in Coconut source)
                        if _coconut_match_temp_127 is not None:  #763 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_127[0]  #763 (line in Coconut source)
                            _coconut_match_check_12 = True  #763 (line in Coconut source)
                    if _coconut_match_check_12:  #763 (line in Coconut source)
                        n = _coconut_match_set_name_n  #763 (line in Coconut source)

                if not _coconut_match_check_12:  #763 (line in Coconut source)
                    _coconut_match_temp_128 = _coconut_match_temp_122  #763 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_128, CookedText):  #763 (line in Coconut source)
                        _coconut_match_temp_129 = _coconut_match_data_fields(_coconut_match_temp_128, CookedText, 'CookedText', 2)  #763 (line in Coconut source)
                        if _coconut_match_temp_129 is not None:  #763 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_129[0]  #763 (line in Coconut source)
                            _coconut_match_check_12 = True  #763 (line in Coconut source)
                    if _coconut_match_check_12:  #763 (line in Coconut source)
                        n = _coconut_match_set_name_n  #763 (line in Coconut source)

            if _coconut_match_check_12:  #763 (line in Coconut source)

                return n  #763 (line in Coconut source)

        if not _coconut_match_check_12:  #764 (line in Coconut source)
            if _coconut_match_args_len == 1:  #764 (line in Coconut source)
                if not _coconut_match_kwargs:  #764 (line in Coconut source)
                    _coconut_match_check_12 = True  #764 (line in Coconut source)
            if _coconut_match_check_12:  #764 (line in Coconut source)

                return 0  #764 (line in Coconut source)



        if _coconut_match_check_12 is False:  #761 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _item_width', _coconut_match_args, _coconut_match_kwargs)  #761 (line in Coconut source)




@_coconut_tco  #767 (line in Coconut source)
def _width_to_break(items: _coconut.typing.Sequence[_Item], i: int, total: int=0) -> int:  #767 (line in Coconut source)
    """How wide the items from the ith are, up to where a line could be broken."""  #768 (line in Coconut source)
    while True:  #767 (line in Coconut source)
        if i == len(items) or _is_breakable(items[i]):  #770 (line in Coconut source)
            return total  #770 (line in Coconut source)
        try:  #771 (line in Coconut source)
            _coconut_tre_check_0 = _width_to_break is _coconut_recursive_func_5  #771 (line in Coconut source)
        except _coconut.NameError:  #771 (line in Coconut source)
            _coconut_tre_check_0 = False  #771 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #771 (line in Coconut source)
            (items, i, total,) = (items, i + 1, total + _item_width(items[i]),)  #771 (line in Coconut source)
            continue  #771 (line in Coconut source)
        else:  #771 (line in Coconut source)
            return _coconut_tail_call_of(_width_to_break)(items, i + 1, total + _item_width(items[i]))  #771 (line in Coconut source)
        return None  #767 (line in Coconut source)


_coconut_recursive_func_5 = _width_to_break  #767 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_width_to_break)  #767 (line in Coconut source)


class _State(_coconut.NamedTuple("_State", [("output", 'T.Any'), ("column", 'int'), ("newlines", 'int'), ("fonts", '_coconut.typing.Sequence[Font]'), ("target", 'Link'), ("prefix", 'str'), ("use_prefix", 'bool')])):  #775 (line in Coconut source)
    """
    What's been laid out so far (a linked list, backwards), the column that's
    been reached and how many newlines come just before it, and what's around
    the next item.
    """  #788 (line in Coconut source)
    __slots__ = ()  #775 (line in Coconut source)
    _coconut_is_data = True  #775 (line in Coconut source)
    __match_args__ = ('output', 'column', 'newlines', 'fonts', 'target', 'prefix', 'use_prefix')  #775 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #775 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #775 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #775 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #775 (line in Coconut source)
    def __eq__(self, other):  #775 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #775 (line in Coconut source)
    def __hash__(self):  #775 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #775 (line in Coconut source)
    if not TYPE_CHECKING:  #775 (line in Coconut source)
        output: T.Any  #775 (line in Coconut source)
        column: int  #775 (line in Coconut source)
        newlines: int  #775 (line in Coconut source)
        fonts: _coconut.typing.Sequence[Font]  #775 (line in Coconut source)
        target: Link  #775 (line in Coconut source)
        prefix: str  #775 (line in Coconut source)
        use_prefix: bool  #775 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #775 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #775 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #775 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #775 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #775 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (output, column, newlines, fonts, target, prefix, use_prefix,) = _coconut.data_field_getters(7)  #775 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #775 (line in Coconut source)

    def font(self) -> Font:  #789 (line in Coconut source)
        return self.fonts[-1] if self.fonts else baseFont  #789 (line in Coconut source)


    def line_prefix(self) -> str:  #791 (line in Coconut source)
        return self.prefix if self.use_prefix else ""  #791 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('output', 'column', 'newlines', 'fonts', 'target', 'prefix', 'use_prefix'))  #791 (line in Coconut source)

@_coconut_tco  #794 (line in Coconut source)
def _plain(s: str) -> Attr:  #794 (line in Coconut source)
    return _coconut_tail_call_of(Attr)(nothing, baseFont, s)  #794 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #794 (line in Coconut source)


@_coconut_tco  #797 (line in Coconut source)
def _newline(st: _State) -> _State:  #797 (line in Coconut source)
    before = st.line_prefix().rstrip() if st.column == 0 else ""  #798 (line in Coconut source)
    output = (_plain(before), st.output) if before else st.output  #799 (line in Coconut source)
    return _coconut_tail_call_of(st._replace)(  #800 (line in Coconut source)
        output=(_plain("\n"), output), column=0, newlines=st.newlines + 1)  #801 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_newline)  #797 (line in Coconut source)


def _newlines(st: _State, n: int) -> _State:  #805 (line in Coconut source)
    return (_coconut_iter_getitem(((iterate)(_newline, st)), (max(0, n))))  #806 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_newlines)  #805 (line in Coconut source)


@_coconut_tco  #810 (line in Coconut source)
def _put(st: _State, width: int, attrs: _coconut.typing.Sequence[Attr], styled: bool) -> _State:  #810 (line in Coconut source)
    """Put text on the line, after the prefix if it's the first to be there."""  #811 (line in Coconut source)
    prefix = st.line_prefix()  #812 (line in Coconut source)
    starts = st.column == 0 and (prefix != "" or styled)  #813 (line in Coconut source)
    pieces = (_plain(prefix), *attrs) if starts else attrs  #814 (line in Coconut source)
    return _coconut_tail_call_of(st._replace)(  #815 (line in Coconut source)
        output=reduce(lambda acc, attr: (attr, acc), pieces, st.output),  #816 (line in Coconut source)
        column=st.column + width + (realLength(st.prefix) if starts else 0),  #817 (line in Coconut source)
        newlines=0)  #818 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put)  #810 (line in Coconut source)


@_coconut_tco  #822 (line in Coconut source)
def _put_text(st: _State, width: int, s: str) -> _State:  #822 (line in Coconut source)
    return _coconut_tail_call_of(_put)(st, width, (Attr(st.target, st.font(), s),), st.font() != baseFont)  #823 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_text)  #822 (line in Coconut source)


@_coconut_tco  #826 (line in Coconut source)
def _lay_out(limit: Maybe[int], items: _coconut.typing.Sequence[_Item], i: int, st: _State) -> _State:  #826 (line in Coconut source)
    """Lay out the items from the ith (in one match, as it's an interpreter's loop)."""  #827 (line in Coconut source)
    if i == len(items):  #828 (line in Coconut source)
        return st  #829 (line in Coconut source)
    go = _coconut_partial(_lay_out, limit, items)  #830 (line in Coconut source)
    _coconut_case_match_to_2 = items[i]  #831 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #832 (line in Coconut source)
    if TYPE_CHECKING:  #832 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #832 (line in Coconut source)
        _coconut_match_set_name_n = _coconut_sentinel  #832 (line in Coconut source)
        _coconut_match_set_name_s = _coconut_sentinel  #832 (line in Coconut source)
        n = _coconut_sentinel  #832 (line in Coconut source)
        s = _coconut_sentinel  #832 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Text):  #832 (line in Coconut source)
        _coconut_match_temp_130 = _coconut_match_data_fields(_coconut_case_match_to_2, Text, 'Text', 2)  #832 (line in Coconut source)
        if _coconut_match_temp_130 is not None:  #832 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_match_temp_130[0]  #832 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_match_temp_130[1]  #832 (line in Coconut source)
            _coconut_case_match_check_2 = True  #832 (line in Coconut source)
    if _coconut_case_match_check_2:  #832 (line in Coconut source)
        n = _coconut_match_set_name_n  #832 (line in Coconut source)
        s = _coconut_match_set_name_s  #832 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #832 (line in Coconut source)
        return _coconut_tail_call_of(go)(i + 1, _put_text(st, n, s))  #833 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #834 (line in Coconut source)
        if TYPE_CHECKING:  #834 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #834 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #834 (line in Coconut source)
            _coconut_match_set_name_attrs = _coconut_sentinel  #834 (line in Coconut source)
            n = _coconut_sentinel  #834 (line in Coconut source)
            attrs = _coconut_sentinel  #834 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, CookedText):  #834 (line in Coconut source)
            _coconut_match_temp_131 = _coconut_match_data_fields(_coconut_case_match_to_2, CookedText, 'CookedText', 2)  #834 (line in Coconut source)
            if _coconut_match_temp_131 is not None:  #834 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_131[0]  #834 (line in Coconut source)
                _coconut_match_temp_132 = _coconut_match_temp_131[1]  #834 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_132, Attributed if TYPE_CHECKING or _coconut_type(Attributed) is _coconut_type else _coconut_checkable(Attributed)):  #834 (line in Coconut source)
                    _coconut_match_temp_133 = _coconut_match_fields(_coconut_match_temp_132, Attributed, 'Attributed', 1)  # type: _coconut_matched_fields  #834 (line in Coconut source)
                    if _coconut_match_temp_133 is not None:  #834 (line in Coconut source)
                        _coconut_match_set_name_attrs = _coconut_match_temp_133[0]  #834 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #834 (line in Coconut source)
        if _coconut_case_match_check_2:  #834 (line in Coconut source)
            n = _coconut_match_set_name_n  #834 (line in Coconut source)
            attrs = _coconut_match_set_name_attrs  #834 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #834 (line in Coconut source)
            return _coconut_tail_call_of(go)(i + 1, _put(st, n, attrs, False))  #835 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #836 (line in Coconut source)
        if TYPE_CHECKING:  #836 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #836 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, BreakingSpace):  #836 (line in Coconut source)
            _coconut_match_temp_134 = _coconut_match_data_fields(_coconut_case_match_to_2, BreakingSpace, 'BreakingSpace', 0)  #836 (line in Coconut source)
            if _coconut_match_temp_134 is not None:  #836 (line in Coconut source)
                _coconut_case_match_check_2 = True  #836 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #836 (line in Coconut source)
            after = next((j for j in range(i, len(items)) if (  #837 (line in Coconut source)
                not (_coconut.isinstance)(items[j], BreakingSpace)))  #838 (line in Coconut source)
                , len(items))  #839 (line in Coconut source)
            wanted = st.column + 1 + _width_to_break(items, after)  #840 (line in Coconut source)
            return _coconut_tail_call_of(go)(  #841 (line in Coconut source)
                after,  #842 (line in Coconut source)
                _newline(st) if (isinstance)(limit, Just) and wanted > limit.x else  #843 (line in Coconut source)
                _put_text(st, 1, " ") if st.column > 0 else  #844 (line in Coconut source)
                st)  #845 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #847 (line in Coconut source)
        if TYPE_CHECKING:  #847 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #847 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, CarriageReturn):  #847 (line in Coconut source)
            _coconut_match_temp_135 = _coconut_match_data_fields(_coconut_case_match_to_2, CarriageReturn, 'CarriageReturn', 0)  #847 (line in Coconut source)
            if _coconut_match_temp_135 is not None:  #847 (line in Coconut source)
                _coconut_case_match_check_2 = True  #847 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #847 (line in Coconut source)
            return _coconut_tail_call_of(go)(i + 1, st if st.newlines > 0 else _newline(st))  #848 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #849 (line in Coconut source)
        if TYPE_CHECKING:  #849 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #849 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, NewLine):  #849 (line in Coconut source)
            _coconut_match_temp_136 = _coconut_match_data_fields(_coconut_case_match_to_2, NewLine, 'NewLine', 0)  #849 (line in Coconut source)
            if _coconut_match_temp_136 is not None:  #849 (line in Coconut source)
                _coconut_case_match_check_2 = True  #849 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #849 (line in Coconut source)
            return _coconut_tail_call_of(go)(i + 1, _newline(st))  #850 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #851 (line in Coconut source)
        if TYPE_CHECKING:  #851 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #851 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #851 (line in Coconut source)
            n = _coconut_sentinel  #851 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, BlankLines):  #851 (line in Coconut source)
            _coconut_match_temp_137 = _coconut_match_data_fields(_coconut_case_match_to_2, BlankLines, 'BlankLines', 1)  #851 (line in Coconut source)
            if _coconut_match_temp_137 is not None:  #851 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_137[0]  #851 (line in Coconut source)
                _coconut_case_match_check_2 = True  #851 (line in Coconut source)
        if _coconut_case_match_check_2:  #851 (line in Coconut source)
            n = _coconut_match_set_name_n  #851 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #851 (line in Coconut source)
            return _coconut_tail_call_of(go)(i + 1, _newlines(st, 1 + n - st.newlines))  #852 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #853 (line in Coconut source)
        if TYPE_CHECKING:  #853 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #853 (line in Coconut source)
            _coconut_match_set_name_style = _coconut_sentinel  #853 (line in Coconut source)
            style = _coconut_sentinel  #853 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _StyleOpen):  #853 (line in Coconut source)
            _coconut_match_temp_138 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _StyleOpen and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _StyleOpen, '_StyleOpen', 1)  #853 (line in Coconut source)
            if _coconut_match_temp_138 is not None:  #853 (line in Coconut source)
                _coconut_match_set_name_style = _coconut_match_temp_138[0]  #853 (line in Coconut source)
                _coconut_case_match_check_2 = True  #853 (line in Coconut source)
        if _coconut_case_match_check_2:  #853 (line in Coconut source)
            style = _coconut_match_set_name_style  #853 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #853 (line in Coconut source)
            return _coconut_tail_call_of(go)(i + 1, st._replace(fonts=(*st.fonts, (_coconut_op_U7e_U3e)(st.font(), style))))  #854 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #855 (line in Coconut source)
        if TYPE_CHECKING:  #855 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #855 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _StyleClose):  #855 (line in Coconut source)
            _coconut_match_temp_139 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _StyleClose and _coconut.len(_coconut_case_match_to_2) == 0 else _coconut_match_data_fields(_coconut_case_match_to_2, _StyleClose, '_StyleClose', 0)  #855 (line in Coconut source)
            if _coconut_match_temp_139 is not None:  #855 (line in Coconut source)
                _coconut_case_match_check_2 = True  #855 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #855 (line in Coconut source)
            return _coconut_tail_call_of(go)(i + 1, st._replace(fonts=st.fonts[:-1]))  #856 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #857 (line in Coconut source)
        if TYPE_CHECKING:  #857 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #857 (line in Coconut source)
            _coconut_match_set_name_target = _coconut_sentinel  #857 (line in Coconut source)
            target = _coconut_sentinel  #857 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _LinkOpen):  #857 (line in Coconut source)
            _coconut_match_temp_140 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _LinkOpen and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _LinkOpen, '_LinkOpen', 1)  #857 (line in Coconut source)
            if _coconut_match_temp_140 is not None:  #857 (line in Coconut source)
                _coconut_match_set_name_target = _coconut_match_temp_140[0]  #857 (line in Coconut source)
                _coconut_case_match_check_2 = True  #857 (line in Coconut source)
        if _coconut_case_match_check_2:  #857 (line in Coconut source)
            target = _coconut_match_set_name_target  #857 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #857 (line in Coconut source)
            return _coconut_tail_call_of(go)(i + 1, st._replace(target=Just(target)))  #858 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #859 (line in Coconut source)
        if TYPE_CHECKING:  #859 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #859 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _LinkClose):  #859 (line in Coconut source)
            _coconut_match_temp_141 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _LinkClose and _coconut.len(_coconut_case_match_to_2) == 0 else _coconut_match_data_fields(_coconut_case_match_to_2, _LinkClose, '_LinkClose', 0)  #859 (line in Coconut source)
            if _coconut_match_temp_141 is not None:  #859 (line in Coconut source)
                _coconut_case_match_check_2 = True  #859 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #859 (line in Coconut source)
            return _coconut_tail_call_of(go)(i + 1, st._replace(target=nothing))  #860 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #861 (line in Coconut source)
        if TYPE_CHECKING:  #861 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #861 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #861 (line in Coconut source)
            inner = _coconut_sentinel  #861 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Group):  #861 (line in Coconut source)
            _coconut_match_temp_142 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Group and _coconut.len(_coconut_case_match_to_2) == 3 else _coconut_match_data_fields(_coconut_case_match_to_2, _Group, '_Group', 3)  #861 (line in Coconut source)
            if (_coconut_match_temp_142 is not None) and (_coconut_match_temp_142[0] == "after"):  #861 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_142[2]  #861 (line in Coconut source)
                _coconut_case_match_check_2 = True  #861 (line in Coconut source)
        if _coconut_case_match_check_2:  #861 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #861 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #861 (line in Coconut source)
            return _coconut_tail_call_of(go)(i + 1, _lay_out(limit, inner, 0, st) if st.newlines > 0 else st)  #862 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #863 (line in Coconut source)
        if not TYPE_CHECKING:  #863 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_2, _Group)  #863 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #863 (line in Coconut source)
            if TYPE_CHECKING:  #863 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #863 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_sentinel  #863 (line in Coconut source)
                inner = _coconut_sentinel  #863 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Group):  #863 (line in Coconut source)
                _coconut_match_temp_143 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Group and _coconut.len(_coconut_case_match_to_2) == 3 else _coconut_match_data_fields(_coconut_case_match_to_2, _Group, '_Group', 3)  #863 (line in Coconut source)
                if (_coconut_match_temp_143 is not None) and (_coconut_match_temp_143[0] == "before"):  #863 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_143[2]  #863 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #863 (line in Coconut source)
            if _coconut_case_match_check_2:  #863 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #863 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #863 (line in Coconut source)
            following = next(  #864 (line in Coconut source)
                (item for item in items[i + 1:] if not _is_mark(item)), None)  #865 (line in Coconut source)
            shown = following is not None and not _starts_blank(following)  #867 (line in Coconut source)
            return _coconut_tail_call_of(go)(i + 1, _lay_out(limit, _normalized(inner), 0, st) if shown else st)  #868 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #869 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #869 (line in Coconut source)
            if TYPE_CHECKING:  #869 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #869 (line in Coconut source)
                _coconut_match_set_name_group = _coconut_sentinel  #869 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_sentinel  #869 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_sentinel  #869 (line in Coconut source)
                group = _coconut_sentinel  #869 (line in Coconut source)
                prefix = _coconut_sentinel  #869 (line in Coconut source)
                inner = _coconut_sentinel  #869 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Group):  #869 (line in Coconut source)
                _coconut_match_set_name_group = _coconut_case_match_to_2  #869 (line in Coconut source)
                _coconut_match_temp_144 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Group and _coconut.len(_coconut_case_match_to_2) == 3 else _coconut_match_data_fields(_coconut_case_match_to_2, _Group, '_Group', 3)  #869 (line in Coconut source)
                if _coconut_match_temp_144 is not None:  #869 (line in Coconut source)
                    _coconut_match_set_name_prefix = _coconut_match_temp_144[1]  #869 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_144[2]  #869 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #869 (line in Coconut source)
            if _coconut_case_match_check_2:  #869 (line in Coconut source)
                group = _coconut_match_set_name_group  #869 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #869 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #869 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #869 (line in Coconut source)
            # (one that's flush has no prefix, and uses none)
            changed = st._replace(  #871 (line in Coconut source)
                prefix=st.prefix + prefix,  #872 (line in Coconut source)
                use_prefix=st.use_prefix and group.kind != "flush")  #873 (line in Coconut source)
            done = _lay_out(limit, _normalized(inner), 0, changed)  #875 (line in Coconut source)
            return _coconut_tail_call_of(go)(  #876 (line in Coconut source)
                i + 1, done._replace(prefix=st.prefix, use_prefix=st.use_prefix))  #877 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #879 (line in Coconut source)
        blocks = tuple(takewhile((_coconut_complex_partial(isinstance, {1: (Block, VFill)}, 2, ())), items[i:]))  #880 (line in Coconut source)
        lines = (  #881 (line in Coconut source)
            (_intersperse)(CarriageReturn(),  #885 (line in Coconut source)
            (map)(lambda line: CookedText(realLength(str(line)), line),  #884 (line in Coconut source)
            (filter)(str,  #883 (line in Coconut source)
            _beside(st, blocks)))))  #882 (line in Coconut source)
        over = max(0, st.column - realLength(st.prefix))  #887 (line in Coconut source)
        filled = _lay_out(  #888 (line in Coconut source)
            limit, lines, 0, st._replace(prefix=st.prefix + " " * over))  #889 (line in Coconut source)
        return _coconut_tail_call_of(go)(i + len(blocks), filled._replace(prefix=st.prefix))  #891 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lay_out)  #826 (line in Coconut source)


def _intersperse(between: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> T.Tuple[T.Any, ...]:  #894 (line in Coconut source)
    return ((tuple)(  #899 (line in Coconut source)
        _coconut_iter_getitem(((flatten)(  #897 (line in Coconut source)
        (map)(_coconut_partial((_coconut_comma_op), between),  #896 (line in Coconut source)
        xs))), (_coconut.slice(1, None)))))  #895 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_intersperse)  #894 (line in Coconut source)


def _beside(st: _State, blocks: _coconut.typing.Sequence[T.Any]) -> _coconut.typing.Sequence[Attributed]:  #903 (line in Coconut source)
    """The lines of blocks that are next to each other."""  #904 (line in Coconut source)
    tall = maximum([len(b.lines) if (_coconut.isinstance)(b, Block) else 1 for b in blocks])  #905 (line in Coconut source)

    if TYPE_CHECKING:  #907 (line in Coconut source)
        def lines(block: T.Any) -> _coconut.typing.Sequence[Attributed]:  #907 (line in Coconut source)

            if _coconut.isinstance(block, Block):  #909 (line in Coconut source)
                ls = block.lines  #909 (line in Coconut source)
                return (*ls, *([_fromList(()),] * (tall - len(ls))))  #909 (line in Coconut source)
            return [_singleton(Attr(st.target, st.font(), block.text)),] * tall  #910 (line in Coconut source)

    else:  #907 (line in Coconut source)
        @_coconut_match_params('0 block', {"block": 'T.Any', "return": '_coconut.typing.Sequence[Attributed]'}, closure={"T": lambda: T, "_coconut": lambda: _coconut, "Attributed": lambda: Attributed})  #907 (line in Coconut source)
        def lines(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #907 (line in Coconut source)

            _coconut_match_check_13 = False  # type: _coconut.bool  #907 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #907 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #907 (line in Coconut source)
            if not _coconut_match_check_13:  #909 (line in Coconut source)
                if _coconut_match_args_len == 1:  #909 (line in Coconut source)
                    _coconut_match_temp_145 = _coconut_match_args[0]  #909 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_145, Block):  #909 (line in Coconut source)
                        _coconut_match_temp_146 = _coconut_match_data_fields(_coconut_match_temp_145, Block, 'Block', 2)  #909 (line in Coconut source)
                        if _coconut_match_temp_146 is not None:  #909 (line in Coconut source)
                            _coconut_match_set_name_ls = _coconut_match_temp_146[1]  #909 (line in Coconut source)
                            if not _coconut_match_kwargs:  #909 (line in Coconut source)
                                _coconut_match_check_13 = True  #909 (line in Coconut source)
                if _coconut_match_check_13:  #909 (line in Coconut source)
                    ls = _coconut_match_set_name_ls  #909 (line in Coconut source)

                    return (*ls, *([_fromList(()),] * (tall - len(ls))))  #909 (line in Coconut source)

            if not _coconut_match_check_13:  #910 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("block" in _coconut_match_kwargs)):  #910 (line in Coconut source)
                    _coconut_match_temp_147 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("block")  #910 (line in Coconut source)
                    _coconut_match_set_name_block = _coconut_match_temp_147  #910 (line in Coconut source)
                    if not _coconut_match_kwargs:  #910 (line in Coconut source)
                        _coconut_match_check_13 = True  #910 (line in Coconut source)
                if _coconut_match_check_13:  #910 (line in Coconut source)
                    block = _coconut_match_set_name_block  #910 (line in Coconut source)

                    return [_singleton(Attr(st.target, st.font(), block.text)),] * tall  #910 (line in Coconut source)


            if _coconut_match_check_13 is False:  #907 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def lines', _coconut_match_args, _coconut_match_kwargs)  #907 (line in Coconut source)




    def merge(x: (_coconut.typing.Tuple[int, _coconut.typing.Sequence[Attributed]]), y: (_coconut.typing.Tuple[int, _coconut.typing.Sequence[Attributed]])) -> (_coconut.typing.Tuple[int, _coconut.typing.Sequence[Attributed]]):  #912 (line in Coconut source)
        return (x[0] + y[0], [  #913 (line in Coconut source)
                left.__mappend__(_spaces(x[0] - realLength(str(left)))).__mappend__(right)  #915 (line in Coconut source)
                for left, right in zip(x[1], y[1])])  #916 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(merge, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "Attributed": lambda: Attributed})  #912 (line in Coconut source)


    return reduce(merge, [(b.width, lines(b)) for b in blocks])[1]  #920 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_beside)  #903 (line in Coconut source)


@_coconut_tco  #923 (line in Coconut source)
def _output(limit: Maybe[int], doc: Doc) -> T.Tuple[Attr, ...]:  #923 (line in Coconut source)
    _coconut_where_start_0 = _State(None, 0, 2, (), nothing, "", True)  #925 (line in Coconut source)


    return _coconut_tail_call_of(_unlinked)(_lay_out(limit, _normalized(_flat(doc)), 0, _coconut_where_start_0).output)  #924 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_output)  #923 (line in Coconut source)


def render(limit: Maybe[int], doc: _coconut.typing.Union[Doc, str]) -> str:  #928 (line in Coconut source)
    """
    render :: HasChars a => Maybe Int -> Doc a -> a
    -- doc as text, with lines broken at spaces so that they're no longer than
    --  the limit, if there is one
    """  #933 (line in Coconut source)
    return "".join([attr.text for attr in _output(limit, _doc(doc))])  #934 (line in Coconut source)


#: renderPlain :: HasChars a => Maybe Int -> Doc a -> a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(render)  #928 (line in Coconut source)


renderPlain = render  #938 (line in Coconut source)


def renderANSI(limit: Maybe[int], doc: _coconut.typing.Union[Doc, str]) -> str:  #941 (line in Coconut source)
    """
    renderANSI :: HasChars a => Maybe Int -> Doc a -> Text
    -- doc as text for a terminal, with its styles and links
    """  #945 (line in Coconut source)

    def add(acc: (_coconut.typing.Tuple[Link, Font, T.Any]), attr: Attr) -> (_coconut.typing.Tuple[Link, Font, T.Any]):  #947 (line in Coconut source)
        target, font, out = acc  #948 (line in Coconut source)
        switch = (  #949 (line in Coconut source)
            (renderFont(attr.font) if attr.font != font else "")  #950 (line in Coconut source)
            + (renderOSC8(attr.link) if attr.link != target else ""))  #951 (line in Coconut source)
        return attr.link, attr.font, (switch + attr.text, out)  #953 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(add, None, lambda: {"_coconut": lambda: _coconut, "Link": lambda: Link, "Font": lambda: Font, "T": lambda: T, "Attr": lambda: Attr})  #947 (line in Coconut source)


    _, _, pieces = reduce(  #955 (line in Coconut source)
        add, filter(((lambda _coconut_obj: _coconut_obj.text) if TYPE_CHECKING else _coconut.operator.attrgetter("text")), _output(limit, _doc(doc))), (nothing, baseFont, None))  #956 (line in Coconut source)
    return "".join(_unlinked(pieces)) + renderFont(baseFont) + renderOSC8(nothing)  #958 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderANSI)  #941 (line in Coconut source)


__all__ = ["_coconut_op_U3c_U2b_U3e", "_coconut_op_U24_U24", "_coconut_op_U24_U2b_U24",  #961 (line in Coconut source)
    "charWidth",  #965 (line in Coconut source)
    "realLength",  #966 (line in Coconut source)
    "realLengthNarrowContext",  #967 (line in Coconut source)
    "realLengthWideContext",  #968 (line in Coconut source)
    "isSkinToneModifier",  #969 (line in Coconut source)
    "isEmojiVariation",  #970 (line in Coconut source)
    "isZWJ",  #971 (line in Coconut source)
    "Attributed",  #972 (line in Coconut source)
    "Doc",  #973 (line in Coconut source)
    "Text",  #974 (line in Coconut source)
    "Block",  #975 (line in Coconut source)
    "VFill",  #976 (line in Coconut source)
    "CookedText",  #977 (line in Coconut source)
    "Prefixed",  #978 (line in Coconut source)
    "BeforeNonBlank",  #979 (line in Coconut source)
    "Flush",  #980 (line in Coconut source)
    "BreakingSpace",  #981 (line in Coconut source)
    "AfterBreak",  #982 (line in Coconut source)
    "CarriageReturn",  #983 (line in Coconut source)
    "NewLine",  #984 (line in Coconut source)
    "BlankLines",  #985 (line in Coconut source)
    "Concat",  #986 (line in Coconut source)
    "Styled",  #987 (line in Coconut source)
    "Linked",  #988 (line in Coconut source)
    "Empty",  #989 (line in Coconut source)
    "empty",  #990 (line in Coconut source)
    "space",  #991 (line in Coconut source)
    "cr",  #992 (line in Coconut source)
    "blankline",  #993 (line in Coconut source)
    "blanklines",  #994 (line in Coconut source)
    "literal",  #995 (line in Coconut source)
    "text",  #996 (line in Coconut source)
    "char",  #997 (line in Coconut source)
    "isEmpty",  #998 (line in Coconut source)
    "prefixed",  #999 (line in Coconut source)
    "flush",  #1000 (line in Coconut source)
    "nest",  #1001 (line in Coconut source)
    "hang",  #1002 (line in Coconut source)
    "beforeNonBlank",  #1003 (line in Coconut source)
    "afterBreak",  #1004 (line in Coconut source)
    "hcat",  #1005 (line in Coconut source)
    "hsep",  #1006 (line in Coconut source)
    "vcat",  #1007 (line in Coconut source)
    "vsep",  #1008 (line in Coconut source)
    "nestle",  #1009 (line in Coconut source)
    "chomp",  #1010 (line in Coconut source)
    "nowrap",  #1011 (line in Coconut source)
    "inside",  #1012 (line in Coconut source)
    "braces",  #1013 (line in Coconut source)
    "brackets",  #1014 (line in Coconut source)
    "parens",  #1015 (line in Coconut source)
    "quotes",  #1016 (line in Coconut source)
    "doubleQuotes",  #1017 (line in Coconut source)
    "bold",  #1018 (line in Coconut source)
    "italic",  #1019 (line in Coconut source)
    "underlined",  #1020 (line in Coconut source)
    "strikeout",  #1021 (line in Coconut source)
    "Color",  #1022 (line in Coconut source)
    "black",  #1023 (line in Coconut source)
    "red",  #1024 (line in Coconut source)
    "green",  #1025 (line in Coconut source)
    "yellow",  #1026 (line in Coconut source)
    "blue",  #1027 (line in Coconut source)
    "magenta",  #1028 (line in Coconut source)
    "cyan",  #1029 (line in Coconut source)
    "white",  #1030 (line in Coconut source)
    "fg",  #1031 (line in Coconut source)
    "bg",  #1032 (line in Coconut source)
    "link",  #1033 (line in Coconut source)
    "offset",  #1034 (line in Coconut source)
    "minOffset",  #1035 (line in Coconut source)
    "updateColumn",  #1036 (line in Coconut source)
    "height",  #1037 (line in Coconut source)
    "lblock",  #1038 (line in Coconut source)
    "rblock",  #1039 (line in Coconut source)
    "cblock",  #1040 (line in Coconut source)
    "vfill",  #1041 (line in Coconut source)
    "render",  #1042 (line in Coconut source)
    "renderPlain",  #1043 (line in Coconut source)
    "renderANSI"]  #1044 (line in Coconut source)
