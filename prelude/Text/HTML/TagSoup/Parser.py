#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc7e8ea2c

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Text/HTML/TagSoup/Parser.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.HTML.TagSoup.Parser (from the tagsoup package): parsing a page into its tags.

Parsing is in two steps, as in Haskell. First a state machine, which is the tokenizer of HTML 5,
goes through the text; each of its states is a function from where it is to some symbols, the
next state, and where that one starts. Then the symbols are put together into tags.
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



import re as _re  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.show import show  #12 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Options import ParseOptions  #13 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Options import parseOptions  #13 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Options import parseOptionsEntities  #13 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Options import parseOptionsFast  #13 (line in Coconut source)
from prelude.Text.StringLike import castString  #19 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import Attribute  #20 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import Position  #20 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import Tag  #20 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import TagClose  #20 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import TagComment  #20 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import TagOpen  #20 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import TagPosition  #20 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import TagText  #20 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import TagWarning  #20 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import isTagWarning  #20 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import nullPosition  #20 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import positionString  #20 (line in Coconut source)


class _coconut_union__Symbol(_coconut.union_base):  #36 (line in Coconut source)
    """What the state machine gives, for the text between two of these to be put together."""  #37 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    if TYPE_CHECKING:  #36 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Chars], _coconut.typing.Type[_Tag], _coconut.typing.Type[_TagShut], _coconut.typing.Type[_AttName], _coconut.typing.Type[_AttVal], _coconut.typing.Type[_TagEnd], _coconut.typing.Type[_TagEndClose], _coconut.typing.Type[_Comment], _coconut.typing.Type[_CommentEnd], _coconut.typing.Type[_Entity], _coconut.typing.Type[_Character], _coconut.typing.Type[_Warn]], ...]]'  #36 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Symbol]]'  #36 (line in Coconut source)
    else:  #36 (line in Coconut source)
        _coconut_union_variants = ('_Chars', '_Tag', '_TagShut', '_AttName', '_AttVal', '_TagEnd', '_TagEndClose', '_Comment', '_CommentEnd', '_Entity', '_Character', '_Warn')  #36 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Symbol = _coconut.class_named(_coconut_py_str('_Symbol'))(_coconut_union__Symbol)  #36 (line in Coconut source)
class _Chars(_coconut_union__Symbol, _coconut.NamedTuple("_Chars", [("text", 'str')]), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('text',)  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        text: str  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #38 (line in Coconut source)
class _Tag(_coconut_union__Symbol, _coconut.collections.namedtuple("_Tag", ()), _coconut.union_variant):  # <  #39 (line in Coconut source)
    __slots__ = ()  # <  #39 (line in Coconut source)
    _coconut_is_data = True  # <  #39 (line in Coconut source)
    __match_args__ = ()  # <  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # <  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # <  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # <  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # <  #39 (line in Coconut source)
    def __eq__(self, other):  # <  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # <  #39 (line in Coconut source)
    def __hash__(self):  # <  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # <  #39 (line in Coconut source)
    if not TYPE_CHECKING:  # <  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # <  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # <  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # <  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # <  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # <  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # <  #39 (line in Coconut source)

class _TagShut(_coconut_union__Symbol, _coconut.collections.namedtuple("_TagShut", ()), _coconut.union_variant):  # </  #40 (line in Coconut source)
    __slots__ = ()  # </  #40 (line in Coconut source)
    _coconut_is_data = True  # </  #40 (line in Coconut source)
    __match_args__ = ()  # </  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # </  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # </  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # </  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # </  #40 (line in Coconut source)
    def __eq__(self, other):  # </  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # </  #40 (line in Coconut source)
    def __hash__(self):  # </  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # </  #40 (line in Coconut source)
    if not TYPE_CHECKING:  # </  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # </  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # </  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # </  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # </  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # </  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # </  #40 (line in Coconut source)

class _AttName(_coconut_union__Symbol, _coconut.collections.namedtuple("_AttName", ()), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ()  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)

class _AttVal(_coconut_union__Symbol, _coconut.collections.namedtuple("_AttVal", ()), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ()  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)

class _TagEnd(_coconut_union__Symbol, _coconut.collections.namedtuple("_TagEnd", ()), _coconut.union_variant):  # >  #43 (line in Coconut source)
    __slots__ = ()  # >  #43 (line in Coconut source)
    _coconut_is_data = True  # >  #43 (line in Coconut source)
    __match_args__ = ()  # >  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # >  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # >  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # >  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # >  #43 (line in Coconut source)
    def __eq__(self, other):  # >  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # >  #43 (line in Coconut source)
    def __hash__(self):  # >  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # >  #43 (line in Coconut source)
    if not TYPE_CHECKING:  # >  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # >  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # >  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # >  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # >  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # >  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # >  #43 (line in Coconut source)

class _TagEndClose(_coconut_union__Symbol, _coconut.collections.namedtuple("_TagEndClose", ()), _coconut.union_variant):  # />  #44 (line in Coconut source)
    __slots__ = ()  # />  #44 (line in Coconut source)
    _coconut_is_data = True  # />  #44 (line in Coconut source)
    __match_args__ = ()  # />  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # />  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # />  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # />  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # />  #44 (line in Coconut source)
    def __eq__(self, other):  # />  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # />  #44 (line in Coconut source)
    def __hash__(self):  # />  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # />  #44 (line in Coconut source)
    if not TYPE_CHECKING:  # />  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # />  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # />  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # />  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # />  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # />  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # />  #44 (line in Coconut source)

class _Comment(_coconut_union__Symbol, _coconut.collections.namedtuple("_Comment", ()), _coconut.union_variant):  # <!--  #45 (line in Coconut source)
    __slots__ = ()  # <!--  #45 (line in Coconut source)
    _coconut_is_data = True  # <!--  #45 (line in Coconut source)
    __match_args__ = ()  # <!--  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # <!--  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # <!--  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # <!--  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # <!--  #45 (line in Coconut source)
    def __eq__(self, other):  # <!--  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # <!--  #45 (line in Coconut source)
    def __hash__(self):  # <!--  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # <!--  #45 (line in Coconut source)
    if not TYPE_CHECKING:  # <!--  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # <!--  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # <!--  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # <!--  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # <!--  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # <!--  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # <!--  #45 (line in Coconut source)

class _CommentEnd(_coconut_union__Symbol, _coconut.collections.namedtuple("_CommentEnd", ()), _coconut.union_variant):  # -->  #46 (line in Coconut source)
    __slots__ = ()  # -->  #46 (line in Coconut source)
    _coconut_is_data = True  # -->  #46 (line in Coconut source)
    __match_args__ = ()  # -->  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # -->  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # -->  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # -->  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # -->  #46 (line in Coconut source)
    def __eq__(self, other):  # -->  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # -->  #46 (line in Coconut source)
    def __hash__(self):  # -->  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # -->  #46 (line in Coconut source)
    if not TYPE_CHECKING:  # -->  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # -->  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # -->  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # -->  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # -->  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # -->  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # -->  #46 (line in Coconut source)

class _Entity(_coconut_union__Symbol, _coconut.NamedTuple("_Entity", [("name", 'str'), ("ended", 'bool')]), _coconut.union_variant):  # &name;  #47 (line in Coconut source)
    __slots__ = ()  # &name;  #47 (line in Coconut source)
    _coconut_is_data = True  # &name;  #47 (line in Coconut source)
    __match_args__ = ('name', 'ended')  # &name;  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # &name;  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # &name;  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # &name;  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # &name;  #47 (line in Coconut source)
    def __eq__(self, other):  # &name;  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # &name;  #47 (line in Coconut source)
    def __hash__(self):  # &name;  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # &name;  #47 (line in Coconut source)
    if not TYPE_CHECKING:  # &name;  #47 (line in Coconut source)
        name: str  # &name;  #47 (line in Coconut source)
        ended: bool  # &name;  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # &name;  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # &name;  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # &name;  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # &name;  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # &name;  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, ended,) = _coconut.data_field_getters(2)  # &name;  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # &name;  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'ended'))  # &name;  #47 (line in Coconut source)
class _Character(_coconut_union__Symbol, _coconut.NamedTuple("_Character", [("char", 'str')]), _coconut.union_variant):  # &#65;  #48 (line in Coconut source)
    __slots__ = ()  # &#65;  #48 (line in Coconut source)
    _coconut_is_data = True  # &#65;  #48 (line in Coconut source)
    __match_args__ = ('char',)  # &#65;  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # &#65;  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # &#65;  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # &#65;  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # &#65;  #48 (line in Coconut source)
    def __eq__(self, other):  # &#65;  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # &#65;  #48 (line in Coconut source)
    def __hash__(self):  # &#65;  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # &#65;  #48 (line in Coconut source)
    if not TYPE_CHECKING:  # &#65;  #48 (line in Coconut source)
        char: str  # &#65;  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # &#65;  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # &#65;  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # &#65;  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # &#65;  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # &#65;  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (char,) = _coconut.data_field_getters(1)  # &#65;  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # &#65;  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('char',))  # &#65;  #48 (line in Coconut source)
class _Warn(_coconut_union__Symbol, _coconut.NamedTuple("_Warn", [("text", 'str')]), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('text',)  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        text: str  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #49 (line in Coconut source)


#: where a symbol is, and it
if TYPE_CHECKING:  #36 (line in Coconut source)
    _Symbol: _coconut.typing.TypeAlias = _Chars | _Tag | _TagShut | _AttName | _AttVal | _TagEnd | _TagEndClose | _Comment | _CommentEnd | _Entity | _Character | _Warn  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    _coconut_union__Symbol.__union_variants__ = (_Chars, _Tag, _TagShut, _AttName, _AttVal, _TagEnd, _TagEndClose, _Comment, _CommentEnd, _Entity, _Character, _Warn)  #36 (line in Coconut source)
    _coconut_union__Symbol.__union__ = _coconut_union__Symbol  #36 (line in Coconut source)
    _Symbol = _coconut_union__Symbol  #36 (line in Coconut source)

if TYPE_CHECKING:  #53 (line in Coconut source)
    _Symbols = _coconut.TypeAliasType("_Symbols", 'T.List[(_coconut.typing.Tuple[int, _Symbol])]')  # type: _coconut.typing.TypeAlias  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    _Symbols = _coconut_type_alias('_Symbols', 'T.List[(_coconut.typing.Tuple[int, _Symbol])]', _coconut.globals())  #53 (line in Coconut source)


#: a state of the machine, which is None at the end
if TYPE_CHECKING:  #56 (line in Coconut source)
    _State = _coconut.TypeAliasType("_State", '_coconut.typing.Callable[[int], (_coconut.typing.Tuple[_Symbols, _Next])]')  # type: _coconut.typing.TypeAlias  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    _State = _coconut_type_alias('_State', '_coconut.typing.Callable[[int], (_coconut.typing.Tuple[_Symbols, _Next])]', _coconut.globals())  #56 (line in Coconut source)

if TYPE_CHECKING:  #57 (line in Coconut source)
    _Next = _coconut.TypeAliasType("_Next", '(_coconut.typing.Tuple[T.Any, int])')  # type: _coconut.typing.TypeAlias  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    _Next = _coconut_type_alias('_Next', '(_coconut.typing.Tuple[T.Any, int])', _coconut.globals())  #57 (line in Coconut source)



def _seen(at: int, text: str) -> (_coconut.typing.Tuple[int, _Symbol]):  #60 (line in Coconut source)
    return (at, _Warn("Unexpected " + show(text)))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seen)  #60 (line in Coconut source)


def _want(at: int, text: str) -> (_coconut.typing.Tuple[int, _Symbol]):  #63 (line in Coconut source)
    return (at, _Warn("Expected " + show(text)))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_want)  #63 (line in Coconut source)


def _symbols(text: str) -> _Symbols:  #66 (line in Coconut source)
    """All of a page's symbols."""  #67 (line in Coconut source)
    if TYPE_CHECKING:  #68 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(None if state is None else state(i)) for [state, i] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #69 (line in Coconut source)
    else:  #68 (line in Coconut source)
        @_coconut_tco  #68 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #68 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #68 (line in Coconut source)
            if TYPE_CHECKING:  #68 (line in Coconut source)
                _coconut_match_set_name_state = _coconut.unmatched  #68 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #68 (line in Coconut source)
                state = _coconut.unmatched  #69 (line in Coconut source)
                i = _coconut.unmatched  #69 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #69 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #68 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #68 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((state, i))', _coconut_match_args, _coconut_match_kwargs)  #68 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #68 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #68 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((state, i))', _coconut_match_args, _coconut_match_kwargs)  #68 (line in Coconut source)
            _coconut_match_set_name_state = _coconut_match_temp_0[0]  #68 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_0[1]  #68 (line in Coconut source)
            if _coconut_match_kwargs:  #68 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((state, i))', _coconut_match_args, _coconut_match_kwargs)  #68 (line in Coconut source)
            state = _coconut_match_set_name_state  #68 (line in Coconut source)
            i = _coconut_match_set_name_i  #68 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #68 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((state, i))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #68 (line in Coconut source)
            if state is None:  #69 (line in Coconut source)
                return None  #68 (line in Coconut source)
            return _coconut_tail_call_of(state)(i)  #69 (line in Coconut source)

    steps = unfold(  #68 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(None if state is None else state(i)) for [state, i] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), (_coconut_partial(_text, text), 0))  #69 (line in Coconut source)
    return list(flatten(steps))  #71 (line in Coconut source)


# The kinds of tags, which end differently:
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_symbols)  #66 (line in Coconut source)


_NORMAL, _XML, _DECLARATION, _SCRIPT = range(4)  #75 (line in Coconut source)

_plain = _re.compile(r"[^&<]+")  #77 (line in Coconut source)
_white = _re.compile(r"[ \t\n\f\r]*")  #78 (line in Coconut source)
_script = _re.compile(r"script(?=[ \t\n\f\r/>?]|\Z)", _re.IGNORECASE)  #79 (line in Coconut source)
_script_end = _re.compile(r"</script(?=[ \t\n\f\r/>?]|\Z)", _re.IGNORECASE)  #80 (line in Coconut source)
_names = [_re.compile(pattern) for pattern in (r"[^ \t\n\f\r/>]*", r"[^ \t\n\f\r/>?]*")]  #81 (line in Coconut source)
_attribute_names = [  #82 (line in Coconut source)
    _re.compile(pattern)  #83 (line in Coconut source)
    for pattern in (r"[^ \t\n\f\r/=>\"'<]*", r"[^ \t\n\f\r/=>\"'<?]*")]  #84 (line in Coconut source)
_unquoted = [  #86 (line in Coconut source)
    _re.compile(pattern)  #87 (line in Coconut source)
    for pattern in (r"[^ \t\n\f\r&>\"'<=]*", r"[^ \t\n\f\r&>\"'<=?]*")]  #88 (line in Coconut source)
_quoted = {'"': _re.compile(r'[^"&]*'), "'": _re.compile(r"[^'&]*")}  #90 (line in Coconut source)
_number = _re.compile(r"#(?:[xX]([0-9a-fA-F]+)|([0-9]+))(;?)")  #91 (line in Coconut source)
_entity = _re.compile(r"([^\W\d_][\w:-]*)(;?)")  #92 (line in Coconut source)


def _run(pattern: T.Any, text: str, i: int) -> str:  #95 (line in Coconut source)
    return pattern.match(text, i)[0]  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #95 (line in Coconut source)


def _chars(at: int, text: str) -> _Symbols:  #98 (line in Coconut source)
    return [(at, _Chars(text)),] if text else []  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chars)  #98 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def _text(text: str, i: int) -> (_coconut.typing.Tuple[_Symbols, _Next]):  #101 (line in Coconut source)
    """Outside of any tag."""  #102 (line in Coconut source)
    found = _plain.match(text, i)  #103 (line in Coconut source)
    if found:  #104 (line in Coconut source)
        return (_chars(i, found[0]), (_coconut_partial(_text, text), found.end()))  #105 (line in Coconut source)
    if i >= len(text):  #106 (line in Coconut source)
        return ([], (None, i))  #107 (line in Coconut source)
    if text[i] == "&":  #110 (line in Coconut source)
        return _coconut_tail_call_of(_reference)(text, _coconut_partial(_text, text), False, "", i + 1)  #109 (line in Coconut source)
    return _coconut_tail_call_of(_tag_open)(text, i)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #101 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def _tag_open(text: str, i: int) -> (_coconut.typing.Tuple[_Symbols, _Next]):  #115 (line in Coconut source)
    """At a <."""  #116 (line in Coconut source)
    start, char = i + 1, text[i + 1:i + 2]  #117 (line in Coconut source)
    if char == "!":  #118 (line in Coconut source)
        return _coconut_tail_call_of(_declaration)(text, i)  #119 (line in Coconut source)
    if char == "/":  #120 (line in Coconut source)
        return _coconut_tail_call_of(_close)(text, i)  #121 (line in Coconut source)
    if char.isalpha():  #122 (line in Coconut source)
        kind = _SCRIPT if _script.match(text, start) else _NORMAL  #123 (line in Coconut source)
        return ([(i, _Tag()),], (_coconut_partial(_tag_name, text, kind), start))  #124 (line in Coconut source)
    if char == ">":  #125 (line in Coconut source)
        return ([_seen(i, "<>"), (i, _Chars("<>"))], (_coconut_partial(_text, text), start + 1))  #126 (line in Coconut source)
    if char == "?" and text[start + 1:start + 2].isalpha():  #127 (line in Coconut source)
        return ([(i, _Tag()), (i, _Chars("?"))], (_coconut_partial(_tag_name, text, _XML), start + 1))  #128 (line in Coconut source)
    if char == "?":  #129 (line in Coconut source)
        return ([_seen(i, "<?"), (i, _Chars("<?"))], (_coconut_partial(_text, text), start + 1))  #130 (line in Coconut source)
    return ([_seen(i, "<"), (i, _Chars("<"))], (_coconut_partial(_text, text), start))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tag_open)  #115 (line in Coconut source)


def _close(text: str, i: int) -> (_coconut.typing.Tuple[_Symbols, _Next]):  #134 (line in Coconut source)
    """At a </."""  #135 (line in Coconut source)
    start, char = i + 2, text[i + 2:i + 3]  #136 (line in Coconut source)
    if char.isalpha() or char in ("?", "!"):  #137 (line in Coconut source)
        return ([(i, _TagShut()),], (_coconut_partial(_tag_name, text, _NORMAL), start))  #138 (line in Coconut source)
    if char == ">":  #139 (line in Coconut source)
        return ([_seen(i, "</>"), (i, _Chars("</>"))], (_coconut_partial(_text, text), start + 1))  #140 (line in Coconut source)
    if not char:  #141 (line in Coconut source)
        return ([(i, _Chars("</")),], (_coconut_partial(_text, text), start))  #142 (line in Coconut source)
    return ([_want(i, "tag name"),], (_coconut_partial(_bogus_comment, text), start))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_close)  #134 (line in Coconut source)


def _declaration(text: str, i: int) -> (_coconut.typing.Tuple[_Symbols, _Next]):  #146 (line in Coconut source)
    """At a <!."""  #147 (line in Coconut source)
    start = i + 2  #148 (line in Coconut source)
    if text.startswith("--", start):  #149 (line in Coconut source)
        return ([(i, _Comment()),], (_coconut_partial(_comment_start, text), start + 2))  #150 (line in Coconut source)
    if text[start:start + 1].isalpha():  #151 (line in Coconut source)
        return ([(i, _Tag()), (i, _Chars("!"))], (_coconut_partial(_tag_name, text, _DECLARATION), start))  #152 (line in Coconut source)
    if text.startswith("[CDATA[", start):  #153 (line in Coconut source)
        return ([], (_coconut_partial(_cdata, text), start + 7))  #154 (line in Coconut source)
    return ([_want(i, "tag name"),], (_coconut_partial(_bogus_comment, text), start))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_declaration)  #146 (line in Coconut source)


def _cdata(text: str, i: int) -> (_coconut.typing.Tuple[_Symbols, _Next]):  #158 (line in Coconut source)
    end = text.find("]]>", i)  #159 (line in Coconut source)
    return (  #160 (line in Coconut source)
        (_chars(i, text[i:]), (None, len(text))) if end < 0  #161 (line in Coconut source)
        else (_chars(i, text[i:end]), (_coconut_partial(_text, text), end + 3)))  #162 (line in Coconut source)


# In a tag. What these states share is what ends a tag, or the part of it that they're in:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cdata)  #158 (line in Coconut source)


def _missing_end(kind: int, i: int) -> (_coconut.typing.Tuple[_Symbols, _Next]):  #169 (line in Coconut source)
    return ([_want(i, "?>" if kind == _XML else ">"),], (None, i))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_missing_end)  #169 (line in Coconut source)


def _end(text: str, kind: int, i: int) -> (_coconut.typing.Tuple[_Symbols, _Next]):  #174 (line in Coconut source)
    """After a >."""  #175 (line in Coconut source)
    if kind == _XML:  #176 (line in Coconut source)
        return ([_want(i, "?>"), (i, _TagEnd())], (_coconut_partial(_text, text), i))  #177 (line in Coconut source)
    if kind != _SCRIPT:  #178 (line in Coconut source)
        return ([(i, _TagEnd()),], (_coconut_partial(_text, text), i))  #179 (line in Coconut source)
    # (nothing in a script is a tag, other than its end)
    found = _script_end.search(text, i)  #181 (line in Coconut source)
    end = found.start() if found else len(text)  #182 (line in Coconut source)
    return ([(i, _TagEnd()), *_chars(i, text[i:end])], (_coconut_partial(_text, text), end))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_end)  #174 (line in Coconut source)


def _xml_end(text: str, i: int) -> (_coconut.typing.Tuple[_Symbols, _Next]):  #186 (line in Coconut source)
    """After a ? in <?...?>."""  #187 (line in Coconut source)
    if text.startswith(">", i):  #188 (line in Coconut source)
        return ([(i, _TagEnd()),], (_coconut_partial(_text, text), i + 1))  #189 (line in Coconut source)
    return ([_seen(i, "?"),], (_coconut_partial(_before_name, text, _XML), i))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_xml_end)  #186 (line in Coconut source)


def _self_closing(text: str, kind: int, i: int) -> (_coconut.typing.Tuple[_Symbols, _Next]):  #193 (line in Coconut source)
    """After a /."""  #194 (line in Coconut source)
    if kind != _XML and text.startswith(">", i):  #195 (line in Coconut source)
        return ([(i, _TagEndClose()),], (_coconut_partial(_text, text), i + 1))  #196 (line in Coconut source)
    if kind != _XML and i >= len(text):  #197 (line in Coconut source)
        return ([_want(i, ">"),], (None, i))  #198 (line in Coconut source)
    return ([_seen(i, "/"),], (_coconut_partial(_before_name, text, kind), i))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_self_closing)  #193 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def _ending(text: str, kind: int, i: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[_Symbols, _Next])]:  #202 (line in Coconut source)
    """What comes after a part of a tag, if what ends it is what ends the tag."""  #203 (line in Coconut source)
    char = text[i:i + 1]  #204 (line in Coconut source)
    if char == "/":  #205 (line in Coconut source)
        return _coconut_tail_call_of(_self_closing)(text, kind, i + 1)  #206 (line in Coconut source)
    if char == ">":  #207 (line in Coconut source)
        return _coconut_tail_call_of(_end)(text, kind, i + 1)  #208 (line in Coconut source)
    if char == "?" and kind == _XML:  #209 (line in Coconut source)
        return _coconut_tail_call_of(_xml_end)(text, i + 1)  #210 (line in Coconut source)
    if char:  #211 (line in Coconut source)
        return None  #211 (line in Coconut source)
    return _coconut_tail_call_of(_missing_end)(kind, i)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ending)  #202 (line in Coconut source)


def _after(  #214 (line in Coconut source)
    before: _Symbols,  #215 (line in Coconut source)
    step: (_coconut.typing.Tuple[_Symbols, _Next])) -> (  #216 (line in Coconut source)
    _coconut.typing.Tuple[_Symbols, _Next]):  #217 (line in Coconut source)
    return ([*before, *step[0]], step[1])  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #214 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def _tag_name(text: str, kind: int, i: int) -> (_coconut.typing.Tuple[_Symbols, _Next]):  #220 (line in Coconut source)
    name = _run(_names[kind == _XML], text, i)  #221 (line in Coconut source)
    end = i + len(name)  #222 (line in Coconut source)
    return _coconut_tail_call_of(_after)(  #223 (line in Coconut source)
        _chars(i, name),  #224 (line in Coconut source)
        (([], (_coconut_partial(_before_name, text, kind), end + 1)) if (__coconut_none_coalesce_0__ := _ending(text, kind, end)) is None else __coconut_none_coalesce_0__))  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tag_name)  #220 (line in Coconut source)


def _new_name(text: str, kind: int, i: int) -> (_coconut.typing.Tuple[_Symbols, _Next]):  #229 (line in Coconut source)
    """At the first character of an attribute's name, whatever it is."""  #230 (line in Coconut source)
    return (  #231 (line in Coconut source)
        [(i, _AttName()), (i, _Chars(text[i]))], (_coconut_partial(_attribute_name, text, kind), i + 1))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_name)  #229 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def _before_name(text: str, kind: int, start: int) -> (_coconut.typing.Tuple[_Symbols, _Next]):  #236 (line in Coconut source)
    i = start + len(_run(_white, text, start))  #237 (line in Coconut source)
    char = text[i:i + 1]  #238 (line in Coconut source)
    if kind != _NORMAL and char in ("'", '"'):  #239 (line in Coconut source)
        return _coconut_tail_call_of(_before_value)(text, kind, i)  #240 (line in Coconut source)
    if char and char in "\"'<=":  #241 (line in Coconut source)
        return _coconut_tail_call_of(_after)([_seen(i, char),], _new_name(text, kind, i))  #242 (line in Coconut source)
    if (__coconut_none_coalesce_1__ := _ending(text, kind, i)) is None:  #243 (line in Coconut source)
        return _coconut_tail_call_of(_new_name)(text, kind, i)  #243 (line in Coconut source)
    return __coconut_none_coalesce_1__  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_before_name)  #236 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def _attribute_name(text: str, kind: int, i: int) -> (_coconut.typing.Tuple[_Symbols, _Next]):  #246 (line in Coconut source)
    name = _run(_attribute_names[kind == _XML], text, i)  #247 (line in Coconut source)
    end = i + len(name)  #248 (line in Coconut source)
    char = text[end:end + 1]  #249 (line in Coconut source)
    return _coconut_tail_call_of(_after)(_chars(i, name), (  #250 (line in Coconut source)
        ([], (_coconut_partial(_before_value, text, kind), end + 1)) if char == "="  #251 (line in Coconut source)
        else (  #252 (line in Coconut source)
            [_seen(end, char), (end, _Chars(char))],  #253 (line in Coconut source)
            (_coconut_partial(_attribute_name, text, kind), end + 1)  #254 (line in Coconut source)
        ) if char and char in "\"'<"  #255 (line in Coconut source)
        else (([], (_coconut_partial(_after_name, text, kind), end + 1)) if (__coconut_none_coalesce_2__ := _ending(text, kind, end)) is None else __coconut_none_coalesce_2__)))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attribute_name)  #246 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def _after_name(text: str, kind: int, start: int) -> (_coconut.typing.Tuple[_Symbols, _Next]):  #260 (line in Coconut source)
    i = start + len(_run(_white, text, start))  #261 (line in Coconut source)
    char = text[i:i + 1]  #262 (line in Coconut source)
    if char == "=":  #263 (line in Coconut source)
        return ([], (_coconut_partial(_before_value, text, kind), i + 1))  #264 (line in Coconut source)
    if kind != _NORMAL and char in ("'", '"'):  #265 (line in Coconut source)
        return _coconut_tail_call_of(_after)([(i, _AttVal()),], _before_value(text, kind, i))  #266 (line in Coconut source)
    if char and char in "\"'<":  #267 (line in Coconut source)
        return _coconut_tail_call_of(_after)([_seen(i, char),], _new_name(text, kind, i))  #268 (line in Coconut source)
    if (__coconut_none_coalesce_3__ := _ending(text, kind, i)) is None:  #269 (line in Coconut source)
        return _coconut_tail_call_of(_new_name)(text, kind, i)  #269 (line in Coconut source)
    return __coconut_none_coalesce_3__  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_name)  #260 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def _before_value(text: str, kind: int, start: int) -> (_coconut.typing.Tuple[_Symbols, _Next]):  #272 (line in Coconut source)
    i = start + len(_run(_white, text, start))  #273 (line in Coconut source)
    char = text[i:i + 1]  #274 (line in Coconut source)
    if char in _quoted:  #275 (line in Coconut source)
        return ([(i, _AttVal()),], (_coconut_partial(_quoted_value, text, kind, char), i + 1))  #276 (line in Coconut source)
    if char == ">":  #277 (line in Coconut source)
        return _coconut_tail_call_of(_after)([_seen(i, "="),], _end(text, kind, i + 1))  #278 (line in Coconut source)
    if char == "?" and kind == _XML:  #279 (line in Coconut source)
        return _coconut_tail_call_of(_xml_end)(text, i + 1)  #280 (line in Coconut source)
    if not char:  #281 (line in Coconut source)
        return _coconut_tail_call_of(_missing_end)(kind, i)  #282 (line in Coconut source)
    if char == "&":  #283 (line in Coconut source)
        return ([(i, _AttVal()),], (_coconut_partial(_unquoted_value, text, kind), i))  #284 (line in Coconut source)
    warnings = [_seen(i, char),] if char in "<=" else []  #285 (line in Coconut source)
    return (  #286 (line in Coconut source)
        [*warnings, (i, _AttVal()), (i, _Chars(char))],  #287 (line in Coconut source)
        (_coconut_partial(_unquoted_value, text, kind), i + 1))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_before_value)  #272 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def _quoted_value(text: str, kind: int, quote: str, i: int) -> (_coconut.typing.Tuple[_Symbols, _Next]):  #292 (line in Coconut source)
    value = _run(_quoted[quote], text, i)  #293 (line in Coconut source)
    end = i + len(value)  #294 (line in Coconut source)
    return _coconut_tail_call_of(_after)(_chars(i, value), (  #295 (line in Coconut source)
        ([_want(end, quote),], (None, end)) if end >= len(text)  #296 (line in Coconut source)
        else ([], (_coconut_partial(_after_value, text, kind), end + 1)) if text[end] == quote  #297 (line in Coconut source)
        else _reference(text, _coconut_partial(_quoted_value, text, kind, quote), True, quote, end + 1)))  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quoted_value)  #292 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def _unquoted_value(text: str, kind: int, i: int) -> (_coconut.typing.Tuple[_Symbols, _Next]):  #302 (line in Coconut source)
    value = _run(_unquoted[kind == _XML], text, i)  #303 (line in Coconut source)
    end = i + len(value)  #304 (line in Coconut source)
    char = text[end:end + 1]  #305 (line in Coconut source)
    return _coconut_tail_call_of(_after)(_chars(i, value), (  #306 (line in Coconut source)
        _reference(text, _coconut_partial(_unquoted_value, text, kind), True, "", end + 1) if char == "&"  #307 (line in Coconut source)
        else (  #308 (line in Coconut source)
            [_seen(end, char), (end, _Chars(char))],  #309 (line in Coconut source)
            (_coconut_partial(_unquoted_value, text, kind), end + 1)  #310 (line in Coconut source)
        ) if char and char in "\"'<="  #311 (line in Coconut source)
        else (([], (_coconut_partial(_before_name, text, kind), end + 1)) if (__coconut_none_coalesce_4__ := _ending(text, kind, end)) is None else __coconut_none_coalesce_4__)))  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unquoted_value)  #302 (line in Coconut source)


def _after_value(text: str, kind: int, i: int) -> (_coconut.typing.Tuple[_Symbols, _Next]):  #316 (line in Coconut source)
    """After a value's quote."""  #317 (line in Coconut source)
    char = text[i:i + 1]  #318 (line in Coconut source)
    if not char:  #319 (line in Coconut source)
        return ([], (None, i))  #320 (line in Coconut source)
    if char in " \t\n\f\r":  #321 (line in Coconut source)
        return ([], (_coconut_partial(_before_name, text, kind), i + 1))  #322 (line in Coconut source)
    return (([_seen(i, char),], (_coconut_partial(_before_name, text, kind), i)) if (__coconut_none_coalesce_5__ := _ending(text, kind, i)) is None else __coconut_none_coalesce_5__)  #323 (line in Coconut source)


# Comments:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_value)  #316 (line in Coconut source)


def _bogus_comment(text: str, i: int) -> (_coconut.typing.Tuple[_Symbols, _Next]):  #329 (line in Coconut source)
    """What's after a </ or a <!, if it can't be there."""  #330 (line in Coconut source)
    found = text.find(">", i)  #331 (line in Coconut source)
    end = found if found >= 0 else len(text)  #332 (line in Coconut source)
    return (  #333 (line in Coconut source)
        [(i - 2, _Comment()), *_chars(i, text[i:end]), (end, _CommentEnd())],  #334 (line in Coconut source)
        (_coconut_partial(_text, text), end + 1))  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bogus_comment)  #329 (line in Coconut source)


def _comment_ends(text: str, i: int, char: str) -> _coconut.typing.Optional[(_coconut.typing.Tuple[_Symbols, _Next])]:  #339 (line in Coconut source)
    """What a comment's > does, or the end of the page."""  #340 (line in Coconut source)
    if char == ">":  #341 (line in Coconut source)
        return ([(i, _CommentEnd()),], (_coconut_partial(_text, text), i + 1))  #342 (line in Coconut source)
    return None if char else ([_want(i, "-->"), (i, _CommentEnd())], (None, i))  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comment_ends)  #339 (line in Coconut source)


@_coconut_tco  #346 (line in Coconut source)
def _comment_start(text: str, i: int) -> (_coconut.typing.Tuple[_Symbols, _Next]):  #346 (line in Coconut source)
    char = text[i:i + 1]  #347 (line in Coconut source)
    if char == "-":  #348 (line in Coconut source)
        return ([], (_coconut_partial(_comment_start_dash, text), i + 1))  #349 (line in Coconut source)
    ends = _comment_ends(text, i, char)  #350 (line in Coconut source)
    if ends is not None:  #353 (line in Coconut source)
        return _coconut_tail_call_of(_after)([_seen(i, "<!-->"),] if char else [], ends)  #352 (line in Coconut source)
    return ([], (_coconut_partial(_comment, text), i))  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comment_start)  #346 (line in Coconut source)


@_coconut_tco  #358 (line in Coconut source)
def _comment_start_dash(text: str, i: int) -> (_coconut.typing.Tuple[_Symbols, _Next]):  #358 (line in Coconut source)
    char = text[i:i + 1]  #359 (line in Coconut source)
    if char == "-":  #360 (line in Coconut source)
        return ([], (_coconut_partial(_comment_end, text), i + 1))  #361 (line in Coconut source)
    ends = _comment_ends(text, i, char)  #362 (line in Coconut source)
    if ends is not None:  #363 (line in Coconut source)
        return _coconut_tail_call_of(_after)([_seen(i, "<!--->"),] if char else [], ends)  #364 (line in Coconut source)
    return ([(i, _Chars("-" + char)),], (_coconut_partial(_comment, text), i + 1))  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comment_start_dash)  #358 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def _comment(text: str, i: int) -> (_coconut.typing.Tuple[_Symbols, _Next]):  #368 (line in Coconut source)
    found = text.find("-", i)  #369 (line in Coconut source)
    if found < 0:  #370 (line in Coconut source)
        return _coconut_tail_call_of(_after)(  #371 (line in Coconut source)
            _chars(i, text[i:]), T.cast(T.Any, _comment_ends(text, len(text), "")))  #372 (line in Coconut source)
    return (_chars(i, text[i:found]), (_coconut_partial(_comment_end_dash, text), found + 1))  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comment)  #368 (line in Coconut source)


def _comment_end_dash(text: str, i: int) -> (_coconut.typing.Tuple[_Symbols, _Next]):  #377 (line in Coconut source)
    char = text[i:i + 1]  #378 (line in Coconut source)
    if char == "-":  #379 (line in Coconut source)
        return ([], (_coconut_partial(_comment_end, text), i + 1))  #380 (line in Coconut source)
    if not char:  #381 (line in Coconut source)
        return T.cast(T.Any, _comment_ends(text, i, char))  #382 (line in Coconut source)
    return ([(i, _Chars("-" + char)),], (_coconut_partial(_comment, text), i + 1))  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comment_end_dash)  #377 (line in Coconut source)


def _comment_end(text: str, i: int) -> (_coconut.typing.Tuple[_Symbols, _Next]):  #386 (line in Coconut source)
    """After a --."""  #387 (line in Coconut source)
    char = text[i:i + 1]  #388 (line in Coconut source)
    if char == "-":  #389 (line in Coconut source)
        return ([_want(i, "-->"), (i, _Chars("-"))], (_coconut_partial(_comment_end, text), i + 1))  #390 (line in Coconut source)
    if char == "!":  #391 (line in Coconut source)
        return ([_seen(i, "!"),], (_coconut_partial(_comment_end_bang, text), i + 1))  #392 (line in Coconut source)
    ends = _comment_ends(text, i, char)  #393 (line in Coconut source)
    if ends is not None:  #394 (line in Coconut source)
        return ends  #395 (line in Coconut source)
    following = _comment_end_space if char in " \t\n\f\r" else _comment  #396 (line in Coconut source)
    return ([_seen(i, "--"), (i, _Chars("--" + char))], (_coconut_partial(following, text), i + 1))  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comment_end)  #386 (line in Coconut source)


def _comment_end_bang(text: str, i: int) -> (_coconut.typing.Tuple[_Symbols, _Next]):  #400 (line in Coconut source)
    char = text[i:i + 1]  #401 (line in Coconut source)
    if char == "-":  #402 (line in Coconut source)
        return ([(i, _Chars("--!")),], (_coconut_partial(_comment_end_dash, text), i + 1))  #403 (line in Coconut source)
    return ((  #404 (line in Coconut source)
        [(i, _Chars("--!" + char)),], (_coconut_partial(_comment, text), i + 1)) if  #405 (line in Coconut source)
        (__coconut_none_coalesce_6__ := _comment_ends(text, i, char)) is None else __coconut_none_coalesce_6__)  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comment_end_bang)  #400 (line in Coconut source)


@_coconut_tco  #409 (line in Coconut source)
def _comment_end_space(text: str, i: int) -> (_coconut.typing.Tuple[_Symbols, _Next]):  #409 (line in Coconut source)
    spaces = _run(_white, text, i)  #410 (line in Coconut source)
    end = i + len(spaces)  #411 (line in Coconut source)
    char = text[end:end + 1]  #412 (line in Coconut source)
    return _coconut_tail_call_of(_after)(_chars(i, spaces), (  #413 (line in Coconut source)
        ([], (_coconut_partial(_comment_end_dash, text), end + 1)) if char == "-"  #414 (line in Coconut source)
        else (([], (_coconut_partial(_comment, text), end)) if (__coconut_none_coalesce_7__ := _comment_ends(text, end, char)) is None else __coconut_none_coalesce_7__)))  #415 (line in Coconut source)


# Entities:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comment_end_space)  #409 (line in Coconut source)


def _reference(  #422 (line in Coconut source)
    text: str,  #423 (line in Coconut source)
    resume: T.Any,  #424 (line in Coconut source)
    in_attribute: bool,  #425 (line in Coconut source)
    quote: str,  #426 (line in Coconut source)
    i: int) -> (  #427 (line in Coconut source)
    _coconut.typing.Tuple[_Symbols, _Next]):  #428 (line in Coconut source)
    """After an &, in something that resume goes on with."""  #429 (line in Coconut source)
    at, char = i - 1, text[i:i + 1]  #430 (line in Coconut source)
    if not char or char in "\t\n\f <&" or char == quote:  #431 (line in Coconut source)
        return ([(at, _Chars("&")),], (resume, i))  #432 (line in Coconut source)
    number = _number.match(text, i)  #433 (line in Coconut source)
    if number:  #434 (line in Coconut source)
        code = int(number[1], 16) if number[1] else int(number[2])  #435 (line in Coconut source)
        found = (at, _Character(chr(code) if code < 0x110000 else "?"))  #436 (line in Coconut source)
        return (  #437 (line in Coconut source)
            [found,] if number[3] else [found, _want(at, ";")], (resume, number.end()))  #438 (line in Coconut source)
    name = _entity.match(text, i)  #440 (line in Coconut source)
    if name:  #441 (line in Coconut source)
        return ([  #442 (line in Coconut source)
                (at, _Entity(name[1], bool(name[2]))),  #444 (line in Coconut source)
                *([] if name[2] or in_attribute else [_want(at, ";"),])],  #445 (line in Coconut source)
            (resume, name.end()))  #447 (line in Coconut source)
    return ([_seen(at, "&"), (at, _Chars("&"))], (resume, i))  #449 (line in Coconut source)


# Putting symbols together. Whatever's wrong inside of something comes after it:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reference)  #422 (line in Coconut source)


class _Reader(_coconut.NamedTuple("_Reader", [("options", 'ParseOptions'), ("symbols", '_Symbols'), ("position", '_coconut.typing.Callable[[int], _coconut.typing.Sequence[Tag[str]]]')])):  #455 (line in Coconut source)
    """What tags are made from; position gives the TagPosition for a place, if they're wanted."""  #456 (line in Coconut source)

    __slots__ = ()  #455 (line in Coconut source)
    _coconut_is_data = True  #455 (line in Coconut source)
    __match_args__ = ('options', 'symbols', 'position')  #455 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #455 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #455 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #455 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #455 (line in Coconut source)
    def __eq__(self, other):  #455 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #455 (line in Coconut source)
    def __hash__(self):  #455 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #455 (line in Coconut source)
    if not TYPE_CHECKING:  #455 (line in Coconut source)
        options: ParseOptions  #455 (line in Coconut source)
        symbols: _Symbols  #455 (line in Coconut source)
        position: _coconut.typing.Callable[[int], _coconut.typing.Sequence[Tag[str]]]  #455 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #455 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #455 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #455 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #455 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #455 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (options, symbols, position,) = _coconut.data_field_getters(3)  #455 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #455 (line in Coconut source)

    def at(self, i: int) -> (_coconut.typing.Tuple[int, _coconut.typing.Optional[_Symbol]]):  #458 (line in Coconut source)
        return (self.symbols[i] if i < len(self.symbols) else (0, None))  #459 (line in Coconut source)


    def warning(self, at: int, text: str) -> T.List[Tag[str]]:  #462 (line in Coconut source)
        return [*self.position(at), TagWarning(text)] if self.options.optTagWarning else []  #463 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('options', 'symbols', 'position'))  #463 (line in Coconut source)

if TYPE_CHECKING:  #466 (line in Coconut source)
    _Linked = _coconut.TypeAliasType("_Linked", 'T.Any')  # type: _coconut.typing.TypeAlias  #466 (line in Coconut source)
else:  #466 (line in Coconut source)
    _Linked = _coconut_type_alias('_Linked', 'T.Any', _coconut.globals())  #466 (line in Coconut source)



def _in_order(linked: _Linked) -> T.List[T.Any]:  #469 (line in Coconut source)
    return [*unfold(lambda cell: cell or None, linked),][::-1]  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #469 (line in Coconut source)


@_coconut_tco  #474 (line in Coconut source)
def _characters(  #474 (line in Coconut source)
    reader: _Reader,  #475 (line in Coconut source)
    i: int,  #476 (line in Coconut source)
    in_attribute: bool,  #477 (line in Coconut source)
    found: _Linked=(),  #478 (line in Coconut source)
    warnings: _Linked=()) -> (  #479 (line in Coconut source)
    _coconut.typing.Tuple[str, T.List[Tag[str]], int]):  #480 (line in Coconut source)
    """The text from here on, what's wrong in it, and where the symbol after it is."""  #481 (line in Coconut source)
    while True:  #474 (line in Coconut source)
        at, symbol = reader.at(i)  #482 (line in Coconut source)
        _coconut_case_match_to_0 = symbol  #483 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #484 (line in Coconut source)
        if TYPE_CHECKING:  #484 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #484 (line in Coconut source)
            _coconut_match_set_name_text = _coconut.unmatched  #484 (line in Coconut source)
            text = _coconut.unmatched  #484 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Chars):  #484 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Chars and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Chars, '_Chars', 1)  #484 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #484 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_1[0]  #484 (line in Coconut source)
                _coconut_case_match_check_0 = True  #484 (line in Coconut source)
        if _coconut_case_match_check_0:  #484 (line in Coconut source)
            text = _coconut_match_set_name_text  #484 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #484 (line in Coconut source)
            try:  #485 (line in Coconut source)
                _coconut_tre_check_0 = _characters is _coconut_recursive_func_0  #485 (line in Coconut source)
            except _coconut.NameError:  #485 (line in Coconut source)
                _coconut_tre_check_0 = False  #485 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #485 (line in Coconut source)
                (reader, i, in_attribute, found, warnings,) = (reader, i + 1, in_attribute, (text, found), warnings,)  #485 (line in Coconut source)
                continue  #485 (line in Coconut source)
            else:  #485 (line in Coconut source)
                return _coconut_tail_call_of(_characters)(reader, i + 1, in_attribute, (text, found), warnings)  #485 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #486 (line in Coconut source)
            if TYPE_CHECKING:  #486 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #486 (line in Coconut source)
                _coconut_match_set_name_message = _coconut.unmatched  #486 (line in Coconut source)
                message = _coconut.unmatched  #486 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Warn):  #486 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Warn and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Warn, '_Warn', 1)  #486 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #486 (line in Coconut source)
                    _coconut_match_set_name_message = _coconut_match_temp_2[0]  #486 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #486 (line in Coconut source)
            if _coconut_case_match_check_0:  #486 (line in Coconut source)
                message = _coconut_match_set_name_message  #486 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #486 (line in Coconut source)
                try:  #487 (line in Coconut source)
                    _coconut_tre_check_0 = _characters is _coconut_recursive_func_0  #487 (line in Coconut source)
                except _coconut.NameError:  #487 (line in Coconut source)
                    _coconut_tre_check_0 = False  #487 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #487 (line in Coconut source)
                    (reader, i, in_attribute, found, warnings,) = (  #487 (line in Coconut source)
                        reader,  #488 (line in Coconut source)
                        i + 1,  #489 (line in Coconut source)
                        in_attribute,  #490 (line in Coconut source)
                        found,  #491 (line in Coconut source)
                        (reader.warning(at, message), warnings),)  #492 (line in Coconut source)
                    continue  #487 (line in Coconut source)
                else:  #487 (line in Coconut source)
                    return _coconut_tail_call_of(_characters)(  #487 (line in Coconut source)
                        reader,  #488 (line in Coconut source)
                        i + 1,  #489 (line in Coconut source)
                        in_attribute,  #490 (line in Coconut source)
                        found,  #491 (line in Coconut source)
                        (reader.warning(at, message), warnings))  #492 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #494 (line in Coconut source)
            if TYPE_CHECKING:  #494 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #494 (line in Coconut source)
                _coconut_match_set_name_char = _coconut.unmatched  #494 (line in Coconut source)
                char = _coconut.unmatched  #494 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Character):  #494 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Character and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Character, '_Character', 1)  #494 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #494 (line in Coconut source)
                    _coconut_match_set_name_char = _coconut_match_temp_3[0]  #494 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #494 (line in Coconut source)
            if _coconut_case_match_check_0:  #494 (line in Coconut source)
                char = _coconut_match_set_name_char  #494 (line in Coconut source)
            if _coconut_case_match_check_0 and not (in_attribute):  #494 (line in Coconut source)
                _coconut_case_match_check_0 = False  #494 (line in Coconut source)

            if _coconut_case_match_check_0 is True:  #494 (line in Coconut source)
                if TYPE_CHECKING:  #494 (line in Coconut source)
                    assert in_attribute  #494 (line in Coconut source)
                try:  #495 (line in Coconut source)
                    _coconut_tre_check_0 = _characters is _coconut_recursive_func_0  #495 (line in Coconut source)
                except _coconut.NameError:  #495 (line in Coconut source)
                    _coconut_tre_check_0 = False  #495 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #495 (line in Coconut source)
                    (reader, i, in_attribute, found, warnings,) = (reader, i + 1, in_attribute, (char, found), warnings,)  #495 (line in Coconut source)
                    continue  #495 (line in Coconut source)
                else:  #495 (line in Coconut source)
                    return _coconut_tail_call_of(_characters)(reader, i + 1, in_attribute, (char, found), warnings)  #495 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #496 (line in Coconut source)
            if TYPE_CHECKING:  #496 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #496 (line in Coconut source)
                _coconut_match_set_name_name = _coconut.unmatched  #496 (line in Coconut source)
                _coconut_match_set_name_ended = _coconut.unmatched  #496 (line in Coconut source)
                name = _coconut.unmatched  #496 (line in Coconut source)
                ended = _coconut.unmatched  #496 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Entity):  #496 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Entity and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, _Entity, '_Entity', 2)  #496 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #496 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_4[0]  #496 (line in Coconut source)
                    _coconut_match_set_name_ended = _coconut_match_temp_4[1]  #496 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #496 (line in Coconut source)
            if _coconut_case_match_check_0:  #496 (line in Coconut source)
                name = _coconut_match_set_name_name  #496 (line in Coconut source)
                ended = _coconut_match_set_name_ended  #496 (line in Coconut source)
            if _coconut_case_match_check_0 and not (in_attribute):  #496 (line in Coconut source)
                _coconut_case_match_check_0 = False  #496 (line in Coconut source)

            if _coconut_case_match_check_0 is True:  #496 (line in Coconut source)
                if TYPE_CHECKING:  #496 (line in Coconut source)
                    assert in_attribute  #496 (line in Coconut source)
                meant, wrong = reader.options.optEntityAttrib(name, ended)  #497 (line in Coconut source)
                placed = [  #498 (line in Coconut source)
                    tag for warning in wrong if reader.options.optTagWarning  #499 (line in Coconut source)
                    for tag in [*reader.position(at), warning]]  #500 (line in Coconut source)
                try:  #502 (line in Coconut source)
                    _coconut_tre_check_0 = _characters is _coconut_recursive_func_0  #502 (line in Coconut source)
                except _coconut.NameError:  #502 (line in Coconut source)
                    _coconut_tre_check_0 = False  #502 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #502 (line in Coconut source)
                    (reader, i, in_attribute, found, warnings,) = (  #502 (line in Coconut source)
                        reader, i + 1, in_attribute, (meant, found), (placed, warnings),)  #503 (line in Coconut source)
                    continue  #502 (line in Coconut source)
                else:  #502 (line in Coconut source)
                    return _coconut_tail_call_of(_characters)(  #502 (line in Coconut source)
                        reader, i + 1, in_attribute, (meant, found), (placed, warnings))  #503 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #505 (line in Coconut source)
            return ("".join(_in_order(found)), list(flatten(_in_order(warnings))), i)  #506 (line in Coconut source)
        return None  #474 (line in Coconut source)

_coconut_recursive_func_0 = _characters  #474 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_characters)  #474 (line in Coconut source)


@_coconut_tco  #509 (line in Coconut source)
def _attributes(  #509 (line in Coconut source)
    reader: _Reader,  #510 (line in Coconut source)
    i: int,  #511 (line in Coconut source)
    found: _Linked=(),  #512 (line in Coconut source)
    warnings: _Linked=()) -> (  #513 (line in Coconut source)
    _coconut.typing.Tuple[T.List[Attribute[str]], T.List[Tag[str]], int]):  #514 (line in Coconut source)
    while True:  #509 (line in Coconut source)
        _, symbol = reader.at(i)  #515 (line in Coconut source)
        if (_coconut.isinstance)(symbol, _AttName):  #516 (line in Coconut source)
            name, wrong, after_name = _characters(reader, i + 1, False)  #517 (line in Coconut source)
            has_value = (_coconut.isinstance)(reader.at(after_name)[1], _AttVal)  #518 (line in Coconut source)
            value, wrong_value, after = (  #519 (line in Coconut source)
                _characters(reader, after_name + 1, True)  #520 (line in Coconut source)
                if has_value  #521 (line in Coconut source)
                else ("", [], after_name))  #522 (line in Coconut source)
            try:  #524 (line in Coconut source)
                _coconut_tre_check_0 = _attributes is _coconut_recursive_func_1  #524 (line in Coconut source)
            except _coconut.NameError:  #524 (line in Coconut source)
                _coconut_tre_check_0 = False  #524 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #524 (line in Coconut source)
                (reader, i, found, warnings,) = (  #524 (line in Coconut source)
                    reader, after, ((name, value), found), (wrong_value, (wrong, warnings)),)  #525 (line in Coconut source)
                continue  #524 (line in Coconut source)
            else:  #524 (line in Coconut source)
                return _coconut_tail_call_of(_attributes)(  #524 (line in Coconut source)
                    reader, after, ((name, value), found), (wrong_value, (wrong, warnings)))  #525 (line in Coconut source)

        if (_coconut.isinstance)(symbol, _AttVal):  #527 (line in Coconut source)
            lone, odd, after_lone = _characters(reader, i + 1, True)  #528 (line in Coconut source)
            try:  #529 (line in Coconut source)
                _coconut_tre_check_0 = _attributes is _coconut_recursive_func_1  #529 (line in Coconut source)
            except _coconut.NameError:  #529 (line in Coconut source)
                _coconut_tre_check_0 = False  #529 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #529 (line in Coconut source)
                (reader, i, found, warnings,) = (reader, after_lone, (("", lone), found), (odd, warnings),)  #529 (line in Coconut source)
                continue  #529 (line in Coconut source)
            else:  #529 (line in Coconut source)
                return _coconut_tail_call_of(_attributes)(reader, after_lone, (("", lone), found), (odd, warnings))  #529 (line in Coconut source)

        return (_in_order(found), list(flatten(_in_order(warnings))), i)  #530 (line in Coconut source)
        return None  #509 (line in Coconut source)


_coconut_recursive_func_1 = _attributes  #509 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attributes)  #509 (line in Coconut source)


if TYPE_CHECKING:  #533 (line in Coconut source)
    def _tag_at(reader: _Reader, i: int, at: int, symbol: _coconut.typing.Optional[_Symbol]) -> (_coconut.typing.Tuple[T.List[Tag[str]], int]):  #533 (line in Coconut source)
        """The tags that a symbol begins, and where the symbol after them is."""  #533 (line in Coconut source)

        if _coconut.isinstance(symbol, _Chars):  #536 (line in Coconut source)
            _coconut_case_text_0, _coconut_case_warnings_0, _coconut_case_after_0 = _characters(reader, i, False)  #537 (line in Coconut source)
            return ([*reader.position(at), TagText(_coconut_case_text_0), *_coconut_case_warnings_0], _coconut_case_after_0)  #538 (line in Coconut source)
        if _coconut.isinstance(symbol, _Tag):  #539 (line in Coconut source)
            _coconut_case_name_0, _coconut_case_wrong_0, _coconut_case_after_name_0 = _characters(reader, i + 1, False)  #540 (line in Coconut source)
            _coconut_case_attributes_0, _coconut_case_warnings_1, _coconut_case_after_1 = _attributes(reader, _coconut_case_after_name_0)  #541 (line in Coconut source)
            _coconut_case_closed_0 = (  #542 (line in Coconut source)
                [*reader.position(at), TagClose(_coconut_case_name_0)]  #543 (line in Coconut source)
                if (_coconut.isinstance)(reader.at(_coconut_case_after_1)[1], _TagEndClose)  #544 (line in Coconut source)
                else [])  #545 (line in Coconut source)
            return ([  #547 (line in Coconut source)
                    *reader.position(at),  #549 (line in Coconut source)
                    TagOpen(_coconut_case_name_0, _coconut_case_attributes_0), *_coconut_case_closed_0, *_coconut_case_wrong_0, *_coconut_case_warnings_1], _coconut_case_after_1 + 1)  #550 (line in Coconut source)
        if _coconut.isinstance(symbol, _TagShut):  #557 (line in Coconut source)
            _coconut_case_name_1, _coconut_case_wrong_1, _coconut_case_after_name_1 = _characters(reader, i + 1, False)  #558 (line in Coconut source)
            _coconut_case_attributes_1, _coconut_case_warnings_2, _coconut_case_after_2 = _attributes(reader, _coconut_case_after_name_1)  #559 (line in Coconut source)
            odd = (  #560 (line in Coconut source)
                reader.warning(at, "Unexpected attributes in close tag")  #561 (line in Coconut source)
                if  #562 (line in Coconut source)
                _coconut_case_attributes_1 else [])  #563 (line in Coconut source)
            _coconut_case_closed_1 = (_coconut.isinstance)(reader.at(_coconut_case_after_2)[1], _TagEndClose)  #565 (line in Coconut source)
            odder = (  #566 (line in Coconut source)
                reader.warning(at, "Unexpected self-closing in close tag") if _coconut_case_closed_1 else [])  #567 (line in Coconut source)
            return (  #569 (line in Coconut source)
                [*reader.position(at), TagClose(_coconut_case_name_1), *odd, *odder, *_coconut_case_wrong_1, *_coconut_case_warnings_2], _coconut_case_after_2 + 1)  #570 (line in Coconut source)
        if _coconut.isinstance(symbol, _Comment):  #573 (line in Coconut source)
            _coconut_case_text_1, _coconut_case_warnings_3, _coconut_case_after_3 = _characters(reader, i + 1, False)  #574 (line in Coconut source)
            return ([*reader.position(at), TagComment(_coconut_case_text_1), *_coconut_case_warnings_3], _coconut_case_after_3 + 1)  #575 (line in Coconut source)
        if _coconut.isinstance(symbol, _Entity):  #576 (line in Coconut source)
            _coconut_case_name_2 = symbol.name  #576 (line in Coconut source)
            ended = symbol.ended  #576 (line in Coconut source)
            tags = reader.options.optEntityData(_coconut_case_name_2, ended)  #577 (line in Coconut source)
            wanted = [  #578 (line in Coconut source)
                tag for tag in tags if reader.options.optTagWarning or not isTagWarning(tag)]  #579 (line in Coconut source)
            return (  #581 (line in Coconut source)
                [placed for tag in wanted for placed in [*reader.position(at), tag]], i + 1)  #582 (line in Coconut source)
        if _coconut.isinstance(symbol, _Character):  #584 (line in Coconut source)
            char = symbol.char  #584 (line in Coconut source)
            return ([*reader.position(at), TagText(char)], i + 1)  #585 (line in Coconut source)
        if _coconut.isinstance(symbol, _Warn):  #587 (line in Coconut source)
            _coconut_case_text_2 = symbol.text  #587 (line in Coconut source)
            return (reader.warning(at, _coconut_case_text_2), i + 1)  #587 (line in Coconut source)
        return ([], i + 1)  #588 (line in Coconut source)


else:  #533 (line in Coconut source)
    @_coconut_match_params('4 reader, i, at, symbol', {"reader": '_Reader', "i": 'int', "at": 'int', "symbol": '_coconut.typing.Optional[_Symbol]', "return": '(_coconut.typing.Tuple[T.List[Tag[str]], int])'})  #533 (line in Coconut source)
    def _tag_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #533 (line in Coconut source)
        """The tags that a symbol begins, and where the symbol after them is."""  #533 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #533 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #533 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #533 (line in Coconut source)
        if not _coconut_match_check_0:  #536 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("reader" not in _coconut_match_kwargs) and ("i" not in _coconut_match_kwargs) and ("at" not in _coconut_match_kwargs):  #536 (line in Coconut source)
                _coconut_match_set_name_reader = _coconut_match_args[0]  #536 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_args[1]  #536 (line in Coconut source)
                _coconut_match_set_name_at = _coconut_match_args[2]  #536 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[3]  #536 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, _Chars):  #536 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is _Chars and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, _Chars, '_Chars', 1)  #536 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #536 (line in Coconut source)
                        if not _coconut_match_kwargs:  #536 (line in Coconut source)
                            _coconut_match_check_0 = True  #536 (line in Coconut source)
            if _coconut_match_check_0:  #536 (line in Coconut source)
                reader = _coconut_match_set_name_reader  #536 (line in Coconut source)
                i = _coconut_match_set_name_i  #536 (line in Coconut source)
                at = _coconut_match_set_name_at  #536 (line in Coconut source)

                text, warnings, after = _characters(reader, i, False)  #537 (line in Coconut source)
                return ([*reader.position(at), TagText(text), *warnings], after)  #538 (line in Coconut source)

        if not _coconut_match_check_0:  #539 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("reader" not in _coconut_match_kwargs) and ("i" not in _coconut_match_kwargs) and ("at" not in _coconut_match_kwargs):  #539 (line in Coconut source)
                _coconut_match_set_name_reader = _coconut_match_args[0]  #539 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_args[1]  #539 (line in Coconut source)
                _coconut_match_set_name_at = _coconut_match_args[2]  #539 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[3]  #539 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, _Tag):  #539 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is _Tag and _coconut.len(_coconut_match_temp_7) == 0 else _coconut_match_data_fields(_coconut_match_temp_7, _Tag, '_Tag', 0)  #539 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #539 (line in Coconut source)
                        if not _coconut_match_kwargs:  #539 (line in Coconut source)
                            _coconut_match_check_0 = True  #539 (line in Coconut source)
            if _coconut_match_check_0:  #539 (line in Coconut source)
                reader = _coconut_match_set_name_reader  #539 (line in Coconut source)
                i = _coconut_match_set_name_i  #539 (line in Coconut source)
                at = _coconut_match_set_name_at  #539 (line in Coconut source)

                name, wrong, after_name = _characters(reader, i + 1, False)  #540 (line in Coconut source)
                attributes, warnings, after = _attributes(reader, after_name)  #541 (line in Coconut source)
                closed = (  #542 (line in Coconut source)
                    [*reader.position(at), TagClose(name)]  #543 (line in Coconut source)
                    if (_coconut.isinstance)(reader.at(after)[1], _TagEndClose)  #544 (line in Coconut source)
                    else [])  #545 (line in Coconut source)
                return ([*reader.position(at),  #549 (line in Coconut source)
                        TagOpen(name, attributes),  #550 (line in Coconut source)
                        *closed,  #551 (line in Coconut source)
                        *wrong,  #552 (line in Coconut source)
                        *warnings],  #553 (line in Coconut source)
                    after + 1)  #555 (line in Coconut source)

        if not _coconut_match_check_0:  #557 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("reader" not in _coconut_match_kwargs) and ("i" not in _coconut_match_kwargs) and ("at" not in _coconut_match_kwargs):  #557 (line in Coconut source)
                _coconut_match_set_name_reader = _coconut_match_args[0]  #557 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_args[1]  #557 (line in Coconut source)
                _coconut_match_set_name_at = _coconut_match_args[2]  #557 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[3]  #557 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, _TagShut):  #557 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is _TagShut and _coconut.len(_coconut_match_temp_9) == 0 else _coconut_match_data_fields(_coconut_match_temp_9, _TagShut, '_TagShut', 0)  #557 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #557 (line in Coconut source)
                        if not _coconut_match_kwargs:  #557 (line in Coconut source)
                            _coconut_match_check_0 = True  #557 (line in Coconut source)
            if _coconut_match_check_0:  #557 (line in Coconut source)
                reader = _coconut_match_set_name_reader  #557 (line in Coconut source)
                i = _coconut_match_set_name_i  #557 (line in Coconut source)
                at = _coconut_match_set_name_at  #557 (line in Coconut source)

                name, wrong, after_name = _characters(reader, i + 1, False)  #558 (line in Coconut source)
                attributes, warnings, after = _attributes(reader, after_name)  #559 (line in Coconut source)
                odd = (  #560 (line in Coconut source)
                    reader.warning(at, "Unexpected attributes in close tag")  #561 (line in Coconut source)
                    if attributes  #562 (line in Coconut source)
                    else [])  #563 (line in Coconut source)
                closed = (_coconut.isinstance)(reader.at(after)[1], _TagEndClose)  #565 (line in Coconut source)
                odder = (  #566 (line in Coconut source)
                    reader.warning(at, "Unexpected self-closing in close tag") if closed else [])  #567 (line in Coconut source)
                return ([*reader.position(at), TagClose(name), *odd, *odder, *wrong, *warnings],  #570 (line in Coconut source)
                    after + 1)  #571 (line in Coconut source)

        if not _coconut_match_check_0:  #573 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("reader" not in _coconut_match_kwargs) and ("i" not in _coconut_match_kwargs) and ("at" not in _coconut_match_kwargs):  #573 (line in Coconut source)
                _coconut_match_set_name_reader = _coconut_match_args[0]  #573 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_args[1]  #573 (line in Coconut source)
                _coconut_match_set_name_at = _coconut_match_args[2]  #573 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[3]  #573 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, _Comment):  #573 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is _Comment and _coconut.len(_coconut_match_temp_11) == 0 else _coconut_match_data_fields(_coconut_match_temp_11, _Comment, '_Comment', 0)  #573 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #573 (line in Coconut source)
                        if not _coconut_match_kwargs:  #573 (line in Coconut source)
                            _coconut_match_check_0 = True  #573 (line in Coconut source)
            if _coconut_match_check_0:  #573 (line in Coconut source)
                reader = _coconut_match_set_name_reader  #573 (line in Coconut source)
                i = _coconut_match_set_name_i  #573 (line in Coconut source)
                at = _coconut_match_set_name_at  #573 (line in Coconut source)

                text, warnings, after = _characters(reader, i + 1, False)  #574 (line in Coconut source)
                return ([*reader.position(at), TagComment(text), *warnings], after + 1)  #575 (line in Coconut source)

        if not _coconut_match_check_0:  #576 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("reader" not in _coconut_match_kwargs) and ("i" not in _coconut_match_kwargs) and ("at" not in _coconut_match_kwargs):  #576 (line in Coconut source)
                _coconut_match_set_name_reader = _coconut_match_args[0]  #576 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_args[1]  #576 (line in Coconut source)
                _coconut_match_set_name_at = _coconut_match_args[2]  #576 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[3]  #576 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, _Entity):  #576 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is _Entity and _coconut.len(_coconut_match_temp_13) == 2 else _coconut_match_data_fields(_coconut_match_temp_13, _Entity, '_Entity', 2)  #576 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #576 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_14[0]  #576 (line in Coconut source)
                        _coconut_match_set_name_ended = _coconut_match_temp_14[1]  #576 (line in Coconut source)
                        if not _coconut_match_kwargs:  #576 (line in Coconut source)
                            _coconut_match_check_0 = True  #576 (line in Coconut source)
            if _coconut_match_check_0:  #576 (line in Coconut source)
                reader = _coconut_match_set_name_reader  #576 (line in Coconut source)
                i = _coconut_match_set_name_i  #576 (line in Coconut source)
                at = _coconut_match_set_name_at  #576 (line in Coconut source)
                name = _coconut_match_set_name_name  #576 (line in Coconut source)
                ended = _coconut_match_set_name_ended  #576 (line in Coconut source)

                tags = reader.options.optEntityData(name, ended)  #577 (line in Coconut source)
                wanted = [  #578 (line in Coconut source)
                    tag for tag in tags if reader.options.optTagWarning or not isTagWarning(tag)]  #579 (line in Coconut source)
                return ([placed for tag in wanted for placed in [*reader.position(at), tag]], i + 1)  #582 (line in Coconut source)

        if not _coconut_match_check_0:  #584 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("reader" not in _coconut_match_kwargs) and ("i" not in _coconut_match_kwargs) and ("at" not in _coconut_match_kwargs):  #584 (line in Coconut source)
                _coconut_match_set_name_reader = _coconut_match_args[0]  #584 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_args[1]  #584 (line in Coconut source)
                _coconut_match_set_name_at = _coconut_match_args[2]  #584 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[3]  #584 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, _Character):  #584 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is _Character and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, _Character, '_Character', 1)  #584 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #584 (line in Coconut source)
                        _coconut_match_set_name_char = _coconut_match_temp_16[0]  #584 (line in Coconut source)
                        if not _coconut_match_kwargs:  #584 (line in Coconut source)
                            _coconut_match_check_0 = True  #584 (line in Coconut source)
            if _coconut_match_check_0:  #584 (line in Coconut source)
                reader = _coconut_match_set_name_reader  #584 (line in Coconut source)
                i = _coconut_match_set_name_i  #584 (line in Coconut source)
                at = _coconut_match_set_name_at  #584 (line in Coconut source)
                char = _coconut_match_set_name_char  #584 (line in Coconut source)

                return ([*reader.position(at), TagText(char)], i + 1)  #585 (line in Coconut source)

        if not _coconut_match_check_0:  #587 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("reader" not in _coconut_match_kwargs) and ("i" not in _coconut_match_kwargs) and ("at" not in _coconut_match_kwargs):  #587 (line in Coconut source)
                _coconut_match_set_name_reader = _coconut_match_args[0]  #587 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_args[1]  #587 (line in Coconut source)
                _coconut_match_set_name_at = _coconut_match_args[2]  #587 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[3]  #587 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, _Warn):  #587 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is _Warn and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, _Warn, '_Warn', 1)  #587 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #587 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_18[0]  #587 (line in Coconut source)
                        if not _coconut_match_kwargs:  #587 (line in Coconut source)
                            _coconut_match_check_0 = True  #587 (line in Coconut source)
            if _coconut_match_check_0:  #587 (line in Coconut source)
                reader = _coconut_match_set_name_reader  #587 (line in Coconut source)
                i = _coconut_match_set_name_i  #587 (line in Coconut source)
                at = _coconut_match_set_name_at  #587 (line in Coconut source)
                text = _coconut_match_set_name_text  #587 (line in Coconut source)

                return (reader.warning(at, text), i + 1)  #587 (line in Coconut source)

        if not _coconut_match_check_0:  #588 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("i" not in _coconut_match_kwargs):  #588 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_args[1]  #588 (line in Coconut source)
                if not _coconut_match_kwargs:  #588 (line in Coconut source)
                    _coconut_match_check_0 = True  #588 (line in Coconut source)
            if _coconut_match_check_0:  #588 (line in Coconut source)
                i = _coconut_match_set_name_i  #588 (line in Coconut source)

                return ([], i + 1)  #588 (line in Coconut source)



        if _coconut_match_check_0 is False:  #533 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tag_at', _coconut_match_args, _coconut_match_kwargs)  #533 (line in Coconut source)




class _Merging(_coconut.NamedTuple("_Merging", [("texts", 'T.Tuple[str, ...]'), ("position", 'T.Tuple[Tag[str], ...]'), ("waiting", 'T.Tuple[Tag[str], ...]')])):  #591 (line in Coconut source)
    """Some text that might go on, the position after it, and the warnings since it began."""  #596 (line in Coconut source)

    __slots__ = ()  #591 (line in Coconut source)
    _coconut_is_data = True  #591 (line in Coconut source)
    __match_args__ = ('texts', 'position', 'waiting')  #591 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #591 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #591 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #591 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #591 (line in Coconut source)
    def __eq__(self, other):  #591 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #591 (line in Coconut source)
    def __hash__(self):  #591 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #591 (line in Coconut source)
    if not TYPE_CHECKING:  #591 (line in Coconut source)
        texts: T.Tuple[str, ...]  #591 (line in Coconut source)
        position: T.Tuple[Tag[str], ...]  #591 (line in Coconut source)
        waiting: T.Tuple[Tag[str], ...]  #591 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #591 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #591 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #591 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #591 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #591 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (texts, position, waiting,) = _coconut.data_field_getters(3)  #591 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #591 (line in Coconut source)
    def __new__(cls,  #591 (line in Coconut source)
        texts: T.Tuple[str, ...]=(),  #592 (line in Coconut source)
        position: T.Tuple[Tag[str], ...]=(),  #593 (line in Coconut source)
        waiting: T.Tuple[Tag[str], ...]=()):  #594 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (texts, position, waiting))  #591 (line in Coconut source)
    if not TYPE_CHECKING:  #591 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #591 (line in Coconut source)
        _field_defaults = {"texts": __new__.__defaults__[0], "position": __new__.__defaults__[1], "waiting": __new__.__defaults__[2]}  #591 (line in Coconut source)

    def tags(self) -> T.List[Tag[str]]:  #598 (line in Coconut source)
        return [*([TagText("".join(self.texts)),] if self.texts else []),  #600 (line in Coconut source)
            *self.waiting,  #601 (line in Coconut source)
            *self.position]  #602 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('texts', 'position', 'waiting'))  #599 (line in Coconut source)

if TYPE_CHECKING:  #606 (line in Coconut source)
    def _merge(state: _Merging, tag: _coconut.typing.Optional[Tag[str]]) -> (_coconut.typing.Tuple[_Merging, T.List[Tag[str]]]):  #606 (line in Coconut source)
        """Puts text together with the text before it, and warnings that are between them after both."""  #606 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, TagText, 'TagText', 1)  # type: _coconut_matched_fields  #609 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, TagText, 'TagText', 1)  # type: _coconut_matched_fields  #612 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, TagWarning, 'TagWarning', 1)  # type: _coconut_matched_fields  #613 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, TagPosition, 'TagPosition', 2)  # type: _coconut_matched_fields  #615 (line in Coconut source)
        if _coconut.isinstance(tag, TagText):  #609 (line in Coconut source)
            _coconut_case_text_3 = _coconut.data_fields_tuple(_coconut.fields_of(TagText)(tag))[0]  #609 (line in Coconut source)
            if state.texts:  #609 (line in Coconut source)
                return (state._replace(texts=(*state.texts, _coconut_case_text_3), position=()), [])  #610 (line in Coconut source)
        if _coconut.isinstance(tag, TagText):  #612 (line in Coconut source)
            _coconut_case_text_4 = _coconut.data_fields_tuple(_coconut.fields_of(TagText)(tag))[0]  #612 (line in Coconut source)
            return (_Merging((_coconut_case_text_4,)), state.tags())  #612 (line in Coconut source)
        if _coconut.isinstance(tag, TagWarning):  #613 (line in Coconut source)
            _coconut_case_tag_0 = tag  #613 (line in Coconut source)
            if state.texts:  #613 (line in Coconut source)
                return (state._replace(position=(), waiting=(*state.waiting, *state.position, _coconut_case_tag_0)), [])  #614 (line in Coconut source)
        if _coconut.isinstance(tag, TagPosition):  #615 (line in Coconut source)
            _coconut_case_tag_1 = _coconut_sentinel  #615 (line in Coconut source)
            return (state._replace(position=(_coconut_case_tag_1,)), [])  #615 (line in Coconut source)
        if tag is None:  #616 (line in Coconut source)
            return (_Merging(), state.tags())  #616 (line in Coconut source)
        _coconut_case_tag_2 = _coconut_sentinel  #617 (line in Coconut source)
        return (_Merging(), [*state.tags(), _coconut_case_tag_2])  #617 (line in Coconut source)


else:  #606 (line in Coconut source)
    @_coconut_match_params('0 state, tag', {"state": '_Merging', "tag": '_coconut.typing.Optional[Tag[str]]', "return": '(_coconut.typing.Tuple[_Merging, T.List[Tag[str]]])'})  #606 (line in Coconut source)
    def _merge(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #606 (line in Coconut source)
        """Puts text together with the text before it, and warnings that are between them after both."""  #606 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #606 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #606 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #606 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #606 (line in Coconut source)
        if not TYPE_CHECKING:  #606 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_sentinel  #606 (line in Coconut source)
        if not _coconut_match_check_1:  #609 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs):  #609 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[0]  #609 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #609 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, TagText if TYPE_CHECKING or _coconut_type(TagText) is _coconut_type else _coconut_checkable(TagText)):  #609 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_20, TagText, 'TagText', 1)  # type: _coconut_matched_fields  #609 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #609 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_19[0]  #609 (line in Coconut source)
                        if not _coconut_match_kwargs:  #609 (line in Coconut source)
                            _coconut_match_check_1 = True  #609 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #609 (line in Coconut source)
                        _coconut_match_check_1 = None  #609 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_20, TagText, 'TagText', 1, ())  #609 (line in Coconut source)
            if _coconut_match_check_1:  #609 (line in Coconut source)
                state = _coconut_match_set_name_state  #609 (line in Coconut source)
                text = _coconut_match_set_name_text  #609 (line in Coconut source)
                if state.texts:  #609 (line in Coconut source)

                    return (state._replace(texts=(*state.texts, text), position=()), [])  #610 (line in Coconut source)
                else:  #609 (line in Coconut source)
                    _coconut_match_check_1 = False  #609 (line in Coconut source)

        if not _coconut_match_check_1:  #612 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs):  #612 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[0]  #612 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #612 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_19 is _coconut_match_temp_21 or _coconut.isinstance(_coconut_match_temp_21, TagText if TYPE_CHECKING or _coconut_type(TagText) is _coconut_type else _coconut_checkable(TagText))):  #612 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, TagText, 'TagText', 1) if TYPE_CHECKING or _coconut_match_temp_19 is not _coconut_match_temp_21 else _coconut_match_temp_21  # type: _coconut_matched_fields  #612 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #612 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_22[0]  #612 (line in Coconut source)
                        if not _coconut_match_kwargs:  #612 (line in Coconut source)
                            _coconut_match_check_1 = True  #612 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #612 (line in Coconut source)
                        _coconut_match_check_1 = None  #612 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_21, TagText, 'TagText', 1, ())  #612 (line in Coconut source)
            if _coconut_match_check_1:  #612 (line in Coconut source)
                state = _coconut_match_set_name_state  #612 (line in Coconut source)
                text = _coconut_match_set_name_text  #612 (line in Coconut source)

                return (_Merging((text,)), state.tags())  #612 (line in Coconut source)

        if not _coconut_match_check_1:  #613 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #613 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tag" in _coconut_match_kwargs)):  #613 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("state")  #613 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tag")  #613 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, TagWarning if TYPE_CHECKING or _coconut_type(TagWarning) is _coconut_type else _coconut_checkable(TagWarning)):  #613 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_23  #613 (line in Coconut source)
                    _coconut_match_set_name_tag = _coconut_match_temp_24  #613 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, TagWarning, 'TagWarning', 1)  # type: _coconut_matched_fields  #613 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #613 (line in Coconut source)
                        if not _coconut_match_kwargs:  #613 (line in Coconut source)
                            _coconut_match_check_1 = True  #613 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #613 (line in Coconut source)
                        _coconut_match_check_1 = None  #613 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_24, TagWarning, 'TagWarning', 1, ())  #613 (line in Coconut source)
            if _coconut_match_check_1:  #613 (line in Coconut source)
                state = _coconut_match_set_name_state  #613 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #613 (line in Coconut source)
                if state.texts:  #613 (line in Coconut source)

                    return (state._replace(position=(), waiting=(*state.waiting, *state.position, tag)), [])  #614 (line in Coconut source)
                else:  #613 (line in Coconut source)
                    _coconut_match_check_1 = False  #613 (line in Coconut source)

        if not _coconut_match_check_1:  #615 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #615 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tag" in _coconut_match_kwargs)):  #615 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("state")  #615 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tag")  #615 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, TagPosition if TYPE_CHECKING or _coconut_type(TagPosition) is _coconut_type else _coconut_checkable(TagPosition)):  #615 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_26  #615 (line in Coconut source)
                    _coconut_match_set_name_tag = _coconut_match_temp_27  #615 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, TagPosition, 'TagPosition', 2)  # type: _coconut_matched_fields  #615 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #615 (line in Coconut source)
                        if not _coconut_match_kwargs:  #615 (line in Coconut source)
                            _coconut_match_check_1 = True  #615 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #615 (line in Coconut source)
                        _coconut_match_check_1 = None  #615 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_27, TagPosition, 'TagPosition', 2, ())  #615 (line in Coconut source)
            if _coconut_match_check_1:  #615 (line in Coconut source)
                state = _coconut_match_set_name_state  #615 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #615 (line in Coconut source)

                return (state._replace(position=(tag,)), [])  #615 (line in Coconut source)

        if not _coconut_match_check_1:  #616 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #616 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs):  #616 (line in Coconut source)
                if _coconut_match_args[1] is None:  #616 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_args[0]  #616 (line in Coconut source)
                    if not _coconut_match_kwargs:  #616 (line in Coconut source)
                        _coconut_match_check_1 = True  #616 (line in Coconut source)
            if _coconut_match_check_1:  #616 (line in Coconut source)
                state = _coconut_match_set_name_state  #616 (line in Coconut source)

                return (_Merging(), state.tags())  #616 (line in Coconut source)

        if not _coconut_match_check_1:  #617 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #617 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tag" in _coconut_match_kwargs)):  #617 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("state")  #617 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tag")  #617 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_29  #617 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_match_temp_30  #617 (line in Coconut source)
                if not _coconut_match_kwargs:  #617 (line in Coconut source)
                    _coconut_match_check_1 = True  #617 (line in Coconut source)
            if _coconut_match_check_1:  #617 (line in Coconut source)
                state = _coconut_match_set_name_state  #617 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #617 (line in Coconut source)

                return (_Merging(), [*state.tags(), tag])  #617 (line in Coconut source)



        if not _coconut_match_check_1:  #606 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _merge', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #606 (line in Coconut source)




def _positions(text: str) -> _coconut.typing.Callable[[int], T.List[Tag[str]]]:  #620 (line in Coconut source)
    """Where a place in the text is, for places in the order that they're in, more or less."""  #621 (line in Coconut source)
    known: T.List[(_coconut.typing.Tuple[int, Position])] = [(0, nullPosition),]  #622 (line in Coconut source)

    def place(at: int) -> T.List[Tag[str]]:  #624 (line in Coconut source)
        last, position = known[0]  #625 (line in Coconut source)
        there = (  #626 (line in Coconut source)
            positionString(position, text[last:at])  #627 (line in Coconut source)
            if at >= last  #628 (line in Coconut source)
            else positionString(nullPosition, text[:at]))  #629 (line in Coconut source)
        known[0] = (at, there)  # NOQA (so that the next place only has to count from here)  #631 (line in Coconut source)
        return [TagPosition(there.row, there.column),]  #632 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(place, None, lambda: {"int": lambda: int, "T": lambda: T, "Tag": lambda: Tag, "str": lambda: str})  #624 (line in Coconut source)


    return place  #634 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_positions)  #620 (line in Coconut source)


def _parse(options: ParseOptions, text: str) -> T.List[Tag[str]]:  #637 (line in Coconut source)
    symbols = _symbols(text)  #638 (line in Coconut source)
    reader = _Reader(  #639 (line in Coconut source)
        options, symbols, _positions(text) if options.optTagPosition else const([]))  #640 (line in Coconut source)
    tags = list(flatten(unfold(  #642 (line in Coconut source)
        lambda i: _tag_at(reader, i, *symbols[i]) if i < len(symbols) else None, 0)))  #643 (line in Coconut source)
    if not options.optTagTextMerge:  #645 (line in Coconut source)
        return tags  #646 (line in Coconut source)
    merged = scan(lambda at, tag: _merge(at[0], tag), [*tags, None], (_Merging(), []))  #647 (line in Coconut source)
    return [tag for _, done in merged for tag in done]  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #637 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", 'str', 'bytes', infer_variance=True)  #651 (line in Coconut source)

def parseTagsOptions(options: ParseOptions, text: _coconut_typevar_S_0) -> T.List[Tag[_coconut_typevar_S_0]]:  #651 (line in Coconut source)
    """
    parseTagsOptions :: StringLike str => ParseOptions str -> str -> [Tag str]
    """  #654 (line in Coconut source)
    if (_coconut.isinstance)(text, str):  #655 (line in Coconut source)
        return T.cast(T.Any, _parse(options, text))  #656 (line in Coconut source)
    # (bytes that aren't UTF-8 stay as they are)
    tags = _parse(options, castString(str, text))  #658 (line in Coconut source)
    return T.cast(T.Any, [tag.__fmap__(_coconut_partial(castString, bytes)) for tag in tags])  #659 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTagsOptions)  #651 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", 'str', 'bytes', infer_variance=True)  #662 (line in Coconut source)

@_coconut_tco  #669 (line in Coconut source)
def parseTags(text: _coconut_typevar_S_1) -> T.List[Tag[_coconut_typevar_S_1]]:  #662 (line in Coconut source)
    """
    parseTags :: StringLike str => str -> [Tag str]
    -- the tags of any page at all, whether or not it's valid HTML:
    --  parseTags("<p class=a>1 &lt; 2") == [
    --      TagOpen("p", [("class", "a")]), TagText("1 < 2")
    --  ]
    """  #669 (line in Coconut source)
    return _coconut_tail_call_of(parseTagsOptions)(parseOptions, text)  #670 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTags)  #662 (line in Coconut source)


__all__ = [  #673 (line in Coconut source)
    "parseTags",  #674 (line in Coconut source)
    "parseTagsOptions",  #675 (line in Coconut source)
    "ParseOptions",  #676 (line in Coconut source)
    "parseOptions",  #677 (line in Coconut source)
    "parseOptionsFast",  #678 (line in Coconut source)
    "parseOptionsEntities"]  #679 (line in Coconut source)
