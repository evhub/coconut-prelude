#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd6f5a91f

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Text/RSS1/Syntax.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.RSS1.Syntax (the feed package): what's in an RSS 1.0 feed, whose items, images, and
so on each have a URI, and can have Dublin Core elements (see Text.DublinCore.Types) that
say who made them, when, and more. Text.RSS1.Import and .Export read and write them.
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



from prelude.base.deriving import Bounded  #7 (line in Coconut source)
from prelude.base.deriving import deriving  #7 (line in Coconut source)
from prelude.base.deriving import Enum  #7 (line in Coconut source)
from prelude.base.deriving import Ord  #7 (line in Coconut source)
from prelude.base.deriving import Read  #7 (line in Coconut source)
from prelude.base.feeds import Attr  #8 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Data.XML.Types import Element  #10 (line in Coconut source)
from prelude.Text.DublinCore.Types import DCItem  #11 (line in Coconut source)

#: type URIString = Text
if TYPE_CHECKING:  #14 (line in Coconut source)
    URIString = _coconut.TypeAliasType("URIString", 'str')  # type: _coconut.typing.TypeAlias  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    URIString = _coconut_type_alias('URIString', 'str', _coconut.globals())  #14 (line in Coconut source)

#: type TitleString = Text
if TYPE_CHECKING:  #16 (line in Coconut source)
    TitleString = _coconut.TypeAliasType("TitleString", 'str')  # type: _coconut.typing.TypeAlias  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    TitleString = _coconut_type_alias('TitleString', 'str', _coconut.globals())  #16 (line in Coconut source)

#: type TimeString = Text
if TYPE_CHECKING:  #18 (line in Coconut source)
    TimeString = _coconut.TypeAliasType("TimeString", 'str')  # type: _coconut.typing.TypeAlias  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    TimeString = _coconut_type_alias('TimeString', 'str', _coconut.globals())  #18 (line in Coconut source)

#: type TextString = Text
if TYPE_CHECKING:  #20 (line in Coconut source)
    TextString = _coconut.TypeAliasType("TextString", 'str')  # type: _coconut.typing.TypeAlias  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    TextString = _coconut_type_alias('TextString', 'str', _coconut.globals())  #20 (line in Coconut source)



@deriving(Ord, Read, Enum, Bounded)  #23 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('UpdatePeriod'))  #24 (line in Coconut source)
class _coconut_union_UpdatePeriod(_coconut.union_base):  #24 (line in Coconut source)
    """
    data UpdatePeriod = Update_Hourly | Update_Daily | Update_Weekly | Update_Monthly | Update_Yearly
    """  #27 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    if TYPE_CHECKING:  #24 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Update_Hourly], _coconut.typing.Type[Update_Daily], _coconut.typing.Type[Update_Weekly], _coconut.typing.Type[Update_Monthly], _coconut.typing.Type[Update_Yearly]], ...]]'  #24 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_UpdatePeriod]]'  #24 (line in Coconut source)
    else:  #24 (line in Coconut source)
        _coconut_union_variants = ('Update_Hourly', 'Update_Daily', 'Update_Weekly', 'Update_Monthly', 'Update_Yearly')  #24 (line in Coconut source)
class Update_Hourly(_coconut_union_UpdatePeriod, _coconut.collections.namedtuple("Update_Hourly", ()), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ()  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)

class Update_Daily(_coconut_union_UpdatePeriod, _coconut.collections.namedtuple("Update_Daily", ()), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ()  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)

class Update_Weekly(_coconut_union_UpdatePeriod, _coconut.collections.namedtuple("Update_Weekly", ()), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ()  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)

class Update_Monthly(_coconut_union_UpdatePeriod, _coconut.collections.namedtuple("Update_Monthly", ()), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ()  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)

class Update_Yearly(_coconut_union_UpdatePeriod, _coconut.collections.namedtuple("Update_Yearly", ()), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ()  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)



if TYPE_CHECKING:  #24 (line in Coconut source)
    UpdatePeriod: _coconut.typing.TypeAlias = Update_Hourly | Update_Daily | Update_Weekly | Update_Monthly | Update_Yearly  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    _coconut_union_UpdatePeriod.__union_variants__ = (Update_Hourly, Update_Daily, Update_Weekly, Update_Monthly, Update_Yearly)  #24 (line in Coconut source)
    _coconut_union_UpdatePeriod.__union__ = _coconut_union_UpdatePeriod  #24 (line in Coconut source)
    UpdatePeriod = _coconut_union_UpdatePeriod  #24 (line in Coconut source)

class Feed(_coconut.NamedTuple("Feed", [("feedVersion", 'str'), ("feedChannel", 'Channel'), ("feedImage", 'Maybe[Image]'), ("feedItems", '_coconut.typing.Sequence[Item]'), ("feedTextInput", 'Maybe[TextInputInfo]'), ("feedTopics", '_coconut.typing.Sequence[TaxonomyTopic]'), ("feedOther", '_coconut.typing.Sequence[Element]'), ("feedAttrs", '_coconut.typing.Sequence[Attr]')])):  #35 (line in Coconut source)
    """
    data Feed = Feed {
        feedVersion :: Text,
        feedChannel :: Channel,
        feedImage :: Maybe Image,
        feedItems :: [Item],
        feedTextInput :: Maybe TextInputInfo,
        feedTopics :: [TaxonomyTopic],
        feedOther :: [Element],
        feedAttrs :: [Attr]
    }
    """  #56 (line in Coconut source)


    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('feedVersion', 'feedChannel', 'feedImage', 'feedItems', 'feedTextInput', 'feedTopics', 'feedOther', 'feedAttrs')  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        feedVersion: str  #35 (line in Coconut source)
        feedChannel: Channel  #35 (line in Coconut source)
        feedImage: Maybe[Image]  #35 (line in Coconut source)
        feedItems: _coconut.typing.Sequence[Item]  #35 (line in Coconut source)
        feedTextInput: Maybe[TextInputInfo]  #35 (line in Coconut source)
        feedTopics: _coconut.typing.Sequence[TaxonomyTopic]  #35 (line in Coconut source)
        feedOther: _coconut.typing.Sequence[Element]  #35 (line in Coconut source)
        feedAttrs: _coconut.typing.Sequence[Attr]  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (feedVersion, feedChannel, feedImage, feedItems, feedTextInput, feedTopics, feedOther, feedAttrs,) = _coconut.data_field_getters(8)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    def __new__(cls,  #35 (line in Coconut source)
        feedVersion: str,  #36 (line in Coconut source)
        feedChannel: Channel,  #37 (line in Coconut source)
        feedImage: Maybe[Image]=nothing,  #38 (line in Coconut source)
        feedItems: _coconut.typing.Sequence[Item]=(),  #39 (line in Coconut source)
        feedTextInput: Maybe[TextInputInfo]=nothing,  #40 (line in Coconut source)
        feedTopics: _coconut.typing.Sequence[TaxonomyTopic]=(),  #41 (line in Coconut source)
        feedOther: _coconut.typing.Sequence[Element]=(),  #42 (line in Coconut source)
        feedAttrs: _coconut.typing.Sequence[Attr]=()):  #43 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (feedVersion, feedChannel, feedImage, feedItems, feedTextInput, feedTopics, feedOther, feedAttrs))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1], 4: __new__.__defaults__[2], 5: __new__.__defaults__[3], 6: __new__.__defaults__[4], 7: __new__.__defaults__[5]}  #35 (line in Coconut source)
        _field_defaults = {"feedImage": __new__.__defaults__[0], "feedItems": __new__.__defaults__[1], "feedTextInput": __new__.__defaults__[2], "feedTopics": __new__.__defaults__[3], "feedOther": __new__.__defaults__[4], "feedAttrs": __new__.__defaults__[5]}  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('feedVersion', 'feedChannel', 'feedImage', 'feedItems', 'feedTextInput', 'feedTopics', 'feedOther', 'feedAttrs'))  #35 (line in Coconut source)

class Channel(_coconut.NamedTuple("Channel", [("channelURI", 'str'), ("channelTitle", 'str'), ("channelLink", 'str'), ("channelDesc", 'str'), ("channelImageURI", 'Maybe[str]'), ("channelItemURIs", '_coconut.typing.Sequence[str]'), ("channelTextInputURI", 'Maybe[str]'), ("channelDC", '_coconut.typing.Sequence[DCItem]'), ("channelUpdatePeriod", 'Maybe[UpdatePeriod]'), ("channelUpdateFreq", 'Maybe[int]'), ("channelUpdateBase", 'Maybe[str]'), ("channelContent", '_coconut.typing.Sequence[ContentInfo]'), ("channelTopics", '_coconut.typing.Sequence[str]'), ("channelOther", '_coconut.typing.Sequence[Element]'), ("channelAttrs", '_coconut.typing.Sequence[Attr]')])):  #59 (line in Coconut source)
    """
    data Channel = Channel {
        channelURI :: URIString,
        channelTitle :: TitleString,
        channelLink :: URIString,
        channelDesc :: TextString,
        channelImageURI :: Maybe URIString,
        channelItemURIs :: [URIString],
        channelTextInputURI :: Maybe URIString,
        channelDC :: [DCItem],
        channelUpdatePeriod :: Maybe UpdatePeriod,
        channelUpdateFreq :: Maybe Integer,
        channelUpdateBase :: Maybe TimeString,  -- as "yyyy-mm-ddThh:mm"
        channelContent :: [ContentInfo],
        channelTopics :: [URIString],
        channelOther :: [Element],
        channelAttrs :: [Attr]
    }
    """  #94 (line in Coconut source)


    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('channelURI', 'channelTitle', 'channelLink', 'channelDesc', 'channelImageURI', 'channelItemURIs', 'channelTextInputURI', 'channelDC', 'channelUpdatePeriod', 'channelUpdateFreq', 'channelUpdateBase', 'channelContent', 'channelTopics', 'channelOther', 'channelAttrs')  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        channelURI: str  #59 (line in Coconut source)
        channelTitle: str  #59 (line in Coconut source)
        channelLink: str  #59 (line in Coconut source)
        channelDesc: str  #59 (line in Coconut source)
        channelImageURI: Maybe[str]  #59 (line in Coconut source)
        channelItemURIs: _coconut.typing.Sequence[str]  #59 (line in Coconut source)
        channelTextInputURI: Maybe[str]  #59 (line in Coconut source)
        channelDC: _coconut.typing.Sequence[DCItem]  #59 (line in Coconut source)
        channelUpdatePeriod: Maybe[UpdatePeriod]  #59 (line in Coconut source)
        channelUpdateFreq: Maybe[int]  #59 (line in Coconut source)
        channelUpdateBase: Maybe[str]  #59 (line in Coconut source)
        channelContent: _coconut.typing.Sequence[ContentInfo]  #59 (line in Coconut source)
        channelTopics: _coconut.typing.Sequence[str]  #59 (line in Coconut source)
        channelOther: _coconut.typing.Sequence[Element]  #59 (line in Coconut source)
        channelAttrs: _coconut.typing.Sequence[Attr]  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (channelURI, channelTitle, channelLink, channelDesc, channelImageURI, channelItemURIs, channelTextInputURI, channelDC, channelUpdatePeriod, channelUpdateFreq, channelUpdateBase, channelContent, channelTopics, channelOther, channelAttrs,) = _coconut.data_field_getters(15)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    def __new__(cls,  #59 (line in Coconut source)
        channelURI: str,  #60 (line in Coconut source)
        channelTitle: str,  #61 (line in Coconut source)
        channelLink: str,  #62 (line in Coconut source)
        channelDesc: str,  #63 (line in Coconut source)
        channelImageURI: Maybe[str]=nothing,  #64 (line in Coconut source)
        channelItemURIs: _coconut.typing.Sequence[str]=(),  #65 (line in Coconut source)
        channelTextInputURI: Maybe[str]=nothing,  #66 (line in Coconut source)
        channelDC: _coconut.typing.Sequence[DCItem]=(),  #67 (line in Coconut source)
        channelUpdatePeriod: Maybe[UpdatePeriod]=nothing,  #68 (line in Coconut source)
        channelUpdateFreq: Maybe[int]=nothing,  #69 (line in Coconut source)
        channelUpdateBase: Maybe[str]=nothing,  #70 (line in Coconut source)
        channelContent: _coconut.typing.Sequence[ContentInfo]=(),  #71 (line in Coconut source)
        channelTopics: _coconut.typing.Sequence[str]=(),  #72 (line in Coconut source)
        channelOther: _coconut.typing.Sequence[Element]=(),  #73 (line in Coconut source)
        channelAttrs: _coconut.typing.Sequence[Attr]=()):  #74 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (channelURI, channelTitle, channelLink, channelDesc, channelImageURI, channelItemURIs, channelTextInputURI, channelDC, channelUpdatePeriod, channelUpdateFreq, channelUpdateBase, channelContent, channelTopics, channelOther, channelAttrs))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        _coconut_data_defaults = {4: __new__.__defaults__[0], 5: __new__.__defaults__[1], 6: __new__.__defaults__[2], 7: __new__.__defaults__[3], 8: __new__.__defaults__[4], 9: __new__.__defaults__[5], 10: __new__.__defaults__[6], 11: __new__.__defaults__[7], 12: __new__.__defaults__[8], 13: __new__.__defaults__[9], 14: __new__.__defaults__[10]}  #59 (line in Coconut source)
        _field_defaults = {"channelImageURI": __new__.__defaults__[0], "channelItemURIs": __new__.__defaults__[1], "channelTextInputURI": __new__.__defaults__[2], "channelDC": __new__.__defaults__[3], "channelUpdatePeriod": __new__.__defaults__[4], "channelUpdateFreq": __new__.__defaults__[5], "channelUpdateBase": __new__.__defaults__[6], "channelContent": __new__.__defaults__[7], "channelTopics": __new__.__defaults__[8], "channelOther": __new__.__defaults__[9], "channelAttrs": __new__.__defaults__[10]}  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('channelURI', 'channelTitle', 'channelLink', 'channelDesc', 'channelImageURI', 'channelItemURIs', 'channelTextInputURI', 'channelDC', 'channelUpdatePeriod', 'channelUpdateFreq', 'channelUpdateBase', 'channelContent', 'channelTopics', 'channelOther', 'channelAttrs'))  #59 (line in Coconut source)

class Image(_coconut.NamedTuple("Image", [("imageURI", 'str'), ("imageTitle", 'str'), ("imageURL", 'str'), ("imageLink", 'str'), ("imageDC", '_coconut.typing.Sequence[DCItem]'), ("imageOther", '_coconut.typing.Sequence[Element]'), ("imageAttrs", '_coconut.typing.Sequence[Attr]')])):  #97 (line in Coconut source)
    """
    data Image = Image {
        imageURI :: URIString,
        imageTitle :: TextString,  -- the alternative text
        imageURL :: URIString,
        imageLink :: URIString,  -- what the image links to
        imageDC :: [DCItem],
        imageOther :: [Element],
        imageAttrs :: [Attr]
    }
    """  #116 (line in Coconut source)


    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('imageURI', 'imageTitle', 'imageURL', 'imageLink', 'imageDC', 'imageOther', 'imageAttrs')  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        imageURI: str  #97 (line in Coconut source)
        imageTitle: str  #97 (line in Coconut source)
        imageURL: str  #97 (line in Coconut source)
        imageLink: str  #97 (line in Coconut source)
        imageDC: _coconut.typing.Sequence[DCItem]  #97 (line in Coconut source)
        imageOther: _coconut.typing.Sequence[Element]  #97 (line in Coconut source)
        imageAttrs: _coconut.typing.Sequence[Attr]  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (imageURI, imageTitle, imageURL, imageLink, imageDC, imageOther, imageAttrs,) = _coconut.data_field_getters(7)  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)
    def __new__(cls,  #97 (line in Coconut source)
        imageURI: str,  #98 (line in Coconut source)
        imageTitle: str,  #99 (line in Coconut source)
        imageURL: str,  #100 (line in Coconut source)
        imageLink: str,  #101 (line in Coconut source)
        imageDC: _coconut.typing.Sequence[DCItem]=(),  #102 (line in Coconut source)
        imageOther: _coconut.typing.Sequence[Element]=(),  #103 (line in Coconut source)
        imageAttrs: _coconut.typing.Sequence[Attr]=()):  #104 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (imageURI, imageTitle, imageURL, imageLink, imageDC, imageOther, imageAttrs))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        _coconut_data_defaults = {4: __new__.__defaults__[0], 5: __new__.__defaults__[1], 6: __new__.__defaults__[2]}  #97 (line in Coconut source)
        _field_defaults = {"imageDC": __new__.__defaults__[0], "imageOther": __new__.__defaults__[1], "imageAttrs": __new__.__defaults__[2]}  #97 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('imageURI', 'imageTitle', 'imageURL', 'imageLink', 'imageDC', 'imageOther', 'imageAttrs'))  #97 (line in Coconut source)

class Item(_coconut.NamedTuple("Item", [("itemURI", 'str'), ("itemTitle", 'str'), ("itemLink", 'str'), ("itemDesc", 'Maybe[str]'), ("itemDC", '_coconut.typing.Sequence[DCItem]'), ("itemTopics", '_coconut.typing.Sequence[str]'), ("itemContent", '_coconut.typing.Sequence[ContentInfo]'), ("itemOther", '_coconut.typing.Sequence[Element]'), ("itemAttrs", '_coconut.typing.Sequence[Attr]')])):  #119 (line in Coconut source)
    """
    data Item = Item {
        itemURI :: URIString,
        itemTitle :: TextString,
        itemLink :: URIString,
        itemDesc :: Maybe TextString,
        itemDC :: [DCItem],
        itemTopics :: [URIString],
        itemContent :: [ContentInfo],
        itemOther :: [Element],
        itemAttrs :: [Attr]
    }
    """  #142 (line in Coconut source)


    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ('itemURI', 'itemTitle', 'itemLink', 'itemDesc', 'itemDC', 'itemTopics', 'itemContent', 'itemOther', 'itemAttrs')  #119 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        itemURI: str  #119 (line in Coconut source)
        itemTitle: str  #119 (line in Coconut source)
        itemLink: str  #119 (line in Coconut source)
        itemDesc: Maybe[str]  #119 (line in Coconut source)
        itemDC: _coconut.typing.Sequence[DCItem]  #119 (line in Coconut source)
        itemTopics: _coconut.typing.Sequence[str]  #119 (line in Coconut source)
        itemContent: _coconut.typing.Sequence[ContentInfo]  #119 (line in Coconut source)
        itemOther: _coconut.typing.Sequence[Element]  #119 (line in Coconut source)
        itemAttrs: _coconut.typing.Sequence[Attr]  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #119 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #119 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (itemURI, itemTitle, itemLink, itemDesc, itemDC, itemTopics, itemContent, itemOther, itemAttrs,) = _coconut.data_field_getters(9)  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)
    def __new__(cls,  #119 (line in Coconut source)
        itemURI: str,  #120 (line in Coconut source)
        itemTitle: str,  #121 (line in Coconut source)
        itemLink: str,  #122 (line in Coconut source)
        itemDesc: Maybe[str]=nothing,  #123 (line in Coconut source)
        itemDC: _coconut.typing.Sequence[DCItem]=(),  #124 (line in Coconut source)
        itemTopics: _coconut.typing.Sequence[str]=(),  #125 (line in Coconut source)
        itemContent: _coconut.typing.Sequence[ContentInfo]=(),  #126 (line in Coconut source)
        itemOther: _coconut.typing.Sequence[Element]=(),  #127 (line in Coconut source)
        itemAttrs: _coconut.typing.Sequence[Attr]=()):  #128 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (itemURI, itemTitle, itemLink, itemDesc, itemDC, itemTopics, itemContent, itemOther, itemAttrs))  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0], 4: __new__.__defaults__[1], 5: __new__.__defaults__[2], 6: __new__.__defaults__[3], 7: __new__.__defaults__[4], 8: __new__.__defaults__[5]}  #119 (line in Coconut source)
        _field_defaults = {"itemDesc": __new__.__defaults__[0], "itemDC": __new__.__defaults__[1], "itemTopics": __new__.__defaults__[2], "itemContent": __new__.__defaults__[3], "itemOther": __new__.__defaults__[4], "itemAttrs": __new__.__defaults__[5]}  #119 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('itemURI', 'itemTitle', 'itemLink', 'itemDesc', 'itemDC', 'itemTopics', 'itemContent', 'itemOther', 'itemAttrs'))  #119 (line in Coconut source)

class TextInputInfo(_coconut.NamedTuple("TextInputInfo", [("textInputURI", 'str'), ("textInputTitle", 'str'), ("textInputDesc", 'str'), ("textInputName", 'str'), ("textInputLink", 'str'), ("textInputDC", '_coconut.typing.Sequence[DCItem]'), ("textInputOther", '_coconut.typing.Sequence[Element]'), ("textInputAttrs", '_coconut.typing.Sequence[Attr]')])):  #145 (line in Coconut source)
    """
    data TextInputInfo = TextInputInfo {
        textInputURI :: URIString,
        textInputTitle :: TextString,
        textInputDesc :: TextString,
        textInputName :: TextString,
        textInputLink :: URIString,
        textInputDC :: [DCItem],
        textInputOther :: [Element],
        textInputAttrs :: [Attr]
    }
    """  #166 (line in Coconut source)


    __slots__ = ()  #145 (line in Coconut source)
    _coconut_is_data = True  #145 (line in Coconut source)
    __match_args__ = ('textInputURI', 'textInputTitle', 'textInputDesc', 'textInputName', 'textInputLink', 'textInputDC', 'textInputOther', 'textInputAttrs')  #145 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #145 (line in Coconut source)
    def __eq__(self, other):  #145 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #145 (line in Coconut source)
    def __hash__(self):  #145 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #145 (line in Coconut source)
    if not TYPE_CHECKING:  #145 (line in Coconut source)
        textInputURI: str  #145 (line in Coconut source)
        textInputTitle: str  #145 (line in Coconut source)
        textInputDesc: str  #145 (line in Coconut source)
        textInputName: str  #145 (line in Coconut source)
        textInputLink: str  #145 (line in Coconut source)
        textInputDC: _coconut.typing.Sequence[DCItem]  #145 (line in Coconut source)
        textInputOther: _coconut.typing.Sequence[Element]  #145 (line in Coconut source)
        textInputAttrs: _coconut.typing.Sequence[Attr]  #145 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #145 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #145 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #145 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #145 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #145 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (textInputURI, textInputTitle, textInputDesc, textInputName, textInputLink, textInputDC, textInputOther, textInputAttrs,) = _coconut.data_field_getters(8)  #145 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #145 (line in Coconut source)
    def __new__(cls,  #145 (line in Coconut source)
        textInputURI: str,  #146 (line in Coconut source)
        textInputTitle: str,  #147 (line in Coconut source)
        textInputDesc: str,  #148 (line in Coconut source)
        textInputName: str,  #149 (line in Coconut source)
        textInputLink: str,  #150 (line in Coconut source)
        textInputDC: _coconut.typing.Sequence[DCItem]=(),  #151 (line in Coconut source)
        textInputOther: _coconut.typing.Sequence[Element]=(),  #152 (line in Coconut source)
        textInputAttrs: _coconut.typing.Sequence[Attr]=()):  #153 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (textInputURI, textInputTitle, textInputDesc, textInputName, textInputLink, textInputDC, textInputOther, textInputAttrs))  #145 (line in Coconut source)
    if not TYPE_CHECKING:  #145 (line in Coconut source)
        _coconut_data_defaults = {5: __new__.__defaults__[0], 6: __new__.__defaults__[1], 7: __new__.__defaults__[2]}  #145 (line in Coconut source)
        _field_defaults = {"textInputDC": __new__.__defaults__[0], "textInputOther": __new__.__defaults__[1], "textInputAttrs": __new__.__defaults__[2]}  #145 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('textInputURI', 'textInputTitle', 'textInputDesc', 'textInputName', 'textInputLink', 'textInputDC', 'textInputOther', 'textInputAttrs'))  #145 (line in Coconut source)

class TaxonomyTopic(_coconut.NamedTuple("TaxonomyTopic", [("taxonomyURI", 'str'), ("taxonomyLink", 'str'), ("taxonomyTitle", 'Maybe[str]'), ("taxonomyDesc", 'Maybe[str]'), ("taxonomyTopics", '_coconut.typing.Sequence[str]'), ("taxonomyDC", '_coconut.typing.Sequence[DCItem]'), ("taxonomyOther", '_coconut.typing.Sequence[Element]')])):  #169 (line in Coconut source)
    """
    data TaxonomyTopic = TaxonomyTopic {
        taxonomyURI :: URIString,
        taxonomyLink :: URIString,
        taxonomyTitle :: Maybe Text,
        taxonomyDesc :: Maybe Text,
        taxonomyTopics :: [URIString],
        taxonomyDC :: [DCItem],
        taxonomyOther :: [Element]
    }
    """  #188 (line in Coconut source)


    __slots__ = ()  #169 (line in Coconut source)
    _coconut_is_data = True  #169 (line in Coconut source)
    __match_args__ = ('taxonomyURI', 'taxonomyLink', 'taxonomyTitle', 'taxonomyDesc', 'taxonomyTopics', 'taxonomyDC', 'taxonomyOther')  #169 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #169 (line in Coconut source)
    def __eq__(self, other):  #169 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #169 (line in Coconut source)
    def __hash__(self):  #169 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #169 (line in Coconut source)
    if not TYPE_CHECKING:  #169 (line in Coconut source)
        taxonomyURI: str  #169 (line in Coconut source)
        taxonomyLink: str  #169 (line in Coconut source)
        taxonomyTitle: Maybe[str]  #169 (line in Coconut source)
        taxonomyDesc: Maybe[str]  #169 (line in Coconut source)
        taxonomyTopics: _coconut.typing.Sequence[str]  #169 (line in Coconut source)
        taxonomyDC: _coconut.typing.Sequence[DCItem]  #169 (line in Coconut source)
        taxonomyOther: _coconut.typing.Sequence[Element]  #169 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #169 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #169 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #169 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #169 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #169 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (taxonomyURI, taxonomyLink, taxonomyTitle, taxonomyDesc, taxonomyTopics, taxonomyDC, taxonomyOther,) = _coconut.data_field_getters(7)  #169 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #169 (line in Coconut source)
    def __new__(cls,  #169 (line in Coconut source)
        taxonomyURI: str,  #170 (line in Coconut source)
        taxonomyLink: str,  #171 (line in Coconut source)
        taxonomyTitle: Maybe[str]=nothing,  #172 (line in Coconut source)
        taxonomyDesc: Maybe[str]=nothing,  #173 (line in Coconut source)
        taxonomyTopics: _coconut.typing.Sequence[str]=(),  #174 (line in Coconut source)
        taxonomyDC: _coconut.typing.Sequence[DCItem]=(),  #175 (line in Coconut source)
        taxonomyOther: _coconut.typing.Sequence[Element]=()):  #176 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (taxonomyURI, taxonomyLink, taxonomyTitle, taxonomyDesc, taxonomyTopics, taxonomyDC, taxonomyOther))  #169 (line in Coconut source)
    if not TYPE_CHECKING:  #169 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1], 4: __new__.__defaults__[2], 5: __new__.__defaults__[3], 6: __new__.__defaults__[4]}  #169 (line in Coconut source)
        _field_defaults = {"taxonomyTitle": __new__.__defaults__[0], "taxonomyDesc": __new__.__defaults__[1], "taxonomyTopics": __new__.__defaults__[2], "taxonomyDC": __new__.__defaults__[3], "taxonomyOther": __new__.__defaults__[4]}  #169 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('taxonomyURI', 'taxonomyLink', 'taxonomyTitle', 'taxonomyDesc', 'taxonomyTopics', 'taxonomyDC', 'taxonomyOther'))  #169 (line in Coconut source)

class ContentInfo(_coconut.NamedTuple("ContentInfo", [("contentURI", 'Maybe[str]'), ("contentFormat", 'Maybe[str]'), ("contentEncoding", 'Maybe[str]'), ("contentValue", 'Maybe[str]')])):  #191 (line in Coconut source)
    """
    data ContentInfo = ContentInfo {
        contentURI :: Maybe URIString,
        contentFormat :: Maybe URIString,
        contentEncoding :: Maybe URIString,
        contentValue :: Maybe Text
    }
    """  #204 (line in Coconut source)


    __slots__ = ()  #191 (line in Coconut source)
    _coconut_is_data = True  #191 (line in Coconut source)
    __match_args__ = ('contentURI', 'contentFormat', 'contentEncoding', 'contentValue')  #191 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #191 (line in Coconut source)
    def __eq__(self, other):  #191 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #191 (line in Coconut source)
    def __hash__(self):  #191 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #191 (line in Coconut source)
    if not TYPE_CHECKING:  #191 (line in Coconut source)
        contentURI: Maybe[str]  #191 (line in Coconut source)
        contentFormat: Maybe[str]  #191 (line in Coconut source)
        contentEncoding: Maybe[str]  #191 (line in Coconut source)
        contentValue: Maybe[str]  #191 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #191 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #191 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #191 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #191 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #191 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (contentURI, contentFormat, contentEncoding, contentValue,) = _coconut.data_field_getters(4)  #191 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #191 (line in Coconut source)
    def __new__(cls,  #191 (line in Coconut source)
        contentURI: Maybe[str]=nothing,  #192 (line in Coconut source)
        contentFormat: Maybe[str]=nothing,  #193 (line in Coconut source)
        contentEncoding: Maybe[str]=nothing,  #194 (line in Coconut source)
        contentValue: Maybe[str]=nothing):  #195 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (contentURI, contentFormat, contentEncoding, contentValue))  #191 (line in Coconut source)
    if not TYPE_CHECKING:  #191 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #191 (line in Coconut source)
        _field_defaults = {"contentURI": __new__.__defaults__[0], "contentFormat": __new__.__defaults__[1], "contentEncoding": __new__.__defaults__[2], "contentValue": __new__.__defaults__[3]}  #191 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('contentURI', 'contentFormat', 'contentEncoding', 'contentValue'))  #191 (line in Coconut source)

def nullFeed(uri: str, title: str) -> Feed:  #207 (line in Coconut source)
    """
    nullFeed :: URIString -> TitleString -> Feed
    """  #210 (line in Coconut source)
    return Feed("1.0", nullChannel(uri, title))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullFeed)  #207 (line in Coconut source)


def nullChannel(uri: str, title: str) -> Channel:  #214 (line in Coconut source)
    """
    nullChannel :: URIString -> TitleString -> Channel
    -- which links to its URI, and whose description is its title
    """  #218 (line in Coconut source)
    return Channel(uri, title, uri, title)  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullChannel)  #214 (line in Coconut source)


def nullImage(uri: str, title: str, link: str) -> Image:  #222 (line in Coconut source)
    """
    nullImage :: URIString -> Text -> URIString -> Image
    """  #225 (line in Coconut source)
    return Image(uri, title, uri, link)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullImage)  #222 (line in Coconut source)


def nullItem(uri: str, title: str, link: str) -> Item:  #229 (line in Coconut source)
    """
    nullItem :: URIString -> TextString -> URIString -> Item
    """  #232 (line in Coconut source)
    return Item(uri, title, link)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullItem)  #229 (line in Coconut source)


def nullTextInputInfo(uri: str, title: str, name: str, link: str) -> TextInputInfo:  #236 (line in Coconut source)
    """
    nullTextInputInfo :: URIString -> TextString -> TextString -> URIString -> TextInputInfo
    """  #239 (line in Coconut source)
    return TextInputInfo(uri, title, title, name, link)  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullTextInputInfo)  #236 (line in Coconut source)


def nullTaxonomyTopic(uri: str, link: str) -> TaxonomyTopic:  #243 (line in Coconut source)
    """
    nullTaxonomyTopic :: URIString -> URIString -> TaxonomyTopic
    """  #246 (line in Coconut source)
    return TaxonomyTopic(uri, link)  #247 (line in Coconut source)


#: nullContentInfo :: ContentInfo
if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullTaxonomyTopic)  #243 (line in Coconut source)


nullContentInfo: ContentInfo = ContentInfo()  #251 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #251 (line in Coconut source)


__all__ = [  #254 (line in Coconut source)
    "URIString",  #255 (line in Coconut source)
    "TitleString",  #256 (line in Coconut source)
    "TimeString",  #257 (line in Coconut source)
    "TextString",  #258 (line in Coconut source)
    "Feed",  #259 (line in Coconut source)
    "Channel",  #260 (line in Coconut source)
    "Image",  #261 (line in Coconut source)
    "Item",  #262 (line in Coconut source)
    "TextInputInfo",  #263 (line in Coconut source)
    "TaxonomyTopic",  #264 (line in Coconut source)
    "UpdatePeriod",  #265 (line in Coconut source)
    "Update_Hourly",  #266 (line in Coconut source)
    "Update_Daily",  #267 (line in Coconut source)
    "Update_Weekly",  #268 (line in Coconut source)
    "Update_Monthly",  #269 (line in Coconut source)
    "Update_Yearly",  #270 (line in Coconut source)
    "ContentInfo",  #271 (line in Coconut source)
    "nullFeed",  #272 (line in Coconut source)
    "nullChannel",  #273 (line in Coconut source)
    "nullImage",  #274 (line in Coconut source)
    "nullItem",  #275 (line in Coconut source)
    "nullTextInputInfo",  #276 (line in Coconut source)
    "nullTaxonomyTopic",  #277 (line in Coconut source)
    "nullContentInfo"]  #278 (line in Coconut source)
