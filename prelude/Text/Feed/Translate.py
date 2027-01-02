#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x590f94a0

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Text/Feed/Translate.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Feed.Translate (the feed package): turning one kind of feed into another.

    textFeed(translateFeedTo(AtomKind(), feed))

Haskell's can only make Atom's items, and only from RSS 2.0's; this one can make any kind
from any other, which keeps what Text.Feed.Query's functions find. Dates are rewritten as
the new kind has them, if they can be read.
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.feeds import allText  #13 (line in Coconut source)
from prelude.base.feeds import mb  #13 (line in Coconut source)
from prelude.base.feeds import renderFeedWith  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import maybe  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #15 (line in Coconut source)
from prelude.Data.XML.Types import Element  #16 (line in Coconut source)
from prelude.Text.Atom.Feed import Entry  #17 (line in Coconut source)
from prelude.Text.Atom.Feed import HTMLString  #17 (line in Coconut source)
from prelude.Text.Atom.Feed import XHTMLContent  #17 (line in Coconut source)
from prelude.Text.Atom.Feed import XHTMLString  #17 (line in Coconut source)
from prelude.Text.Feed.Constructor import newFeed  #18 (line in Coconut source)
from prelude.Text.Feed.Constructor import newItem  #18 (line in Coconut source)
from prelude.Text.Feed.Constructor import withFeedCategories  #18 (line in Coconut source)
from prelude.Text.Feed.Constructor import withFeedDescription  #18 (line in Coconut source)
from prelude.Text.Feed.Constructor import withFeedGenerator  #18 (line in Coconut source)
from prelude.Text.Feed.Constructor import withFeedHome  #18 (line in Coconut source)
from prelude.Text.Feed.Constructor import withFeedHTML  #18 (line in Coconut source)
from prelude.Text.Feed.Constructor import withFeedItems  #18 (line in Coconut source)
from prelude.Text.Feed.Constructor import withFeedLanguage  #18 (line in Coconut source)
from prelude.Text.Feed.Constructor import withFeedLastUpdate  #18 (line in Coconut source)
from prelude.Text.Feed.Constructor import withFeedLogoLink  #18 (line in Coconut source)
from prelude.Text.Feed.Constructor import withFeedPubDate  #18 (line in Coconut source)
from prelude.Text.Feed.Constructor import withFeedTitle  #18 (line in Coconut source)
from prelude.Text.Feed.Constructor import withItemAuthor  #18 (line in Coconut source)
from prelude.Text.Feed.Constructor import withItemCategories  #18 (line in Coconut source)
from prelude.Text.Feed.Constructor import withItemCommentLink  #18 (line in Coconut source)
from prelude.Text.Feed.Constructor import withItemContent  #18 (line in Coconut source)
from prelude.Text.Feed.Constructor import withItemDescription  #18 (line in Coconut source)
from prelude.Text.Feed.Constructor import withItemEnclosure  #18 (line in Coconut source)
from prelude.Text.Feed.Constructor import withItemId  #18 (line in Coconut source)
from prelude.Text.Feed.Constructor import withItemLink  #18 (line in Coconut source)
from prelude.Text.Feed.Constructor import withItemPubDate  #18 (line in Coconut source)
from prelude.Text.Feed.Constructor import withItemRights  #18 (line in Coconut source)
from prelude.Text.Feed.Constructor import withItemTitle  #18 (line in Coconut source)
from prelude.Text.Feed.Query import feedItems  #44 (line in Coconut source)
from prelude.Text.Feed.Query import getFeedCategories  #44 (line in Coconut source)
from prelude.Text.Feed.Query import getFeedDescription  #44 (line in Coconut source)
from prelude.Text.Feed.Query import getFeedGenerator  #44 (line in Coconut source)
from prelude.Text.Feed.Query import getFeedHome  #44 (line in Coconut source)
from prelude.Text.Feed.Query import getFeedHTML  #44 (line in Coconut source)
from prelude.Text.Feed.Query import getFeedLanguage  #44 (line in Coconut source)
from prelude.Text.Feed.Query import getFeedLastUpdate  #44 (line in Coconut source)
from prelude.Text.Feed.Query import getFeedLogoLink  #44 (line in Coconut source)
from prelude.Text.Feed.Query import getFeedPubDate  #44 (line in Coconut source)
from prelude.Text.Feed.Query import getFeedTitle  #44 (line in Coconut source)
from prelude.Text.Feed.Query import getItemAuthor  #44 (line in Coconut source)
from prelude.Text.Feed.Query import getItemCategories  #44 (line in Coconut source)
from prelude.Text.Feed.Query import getItemCommentLink  #44 (line in Coconut source)
from prelude.Text.Feed.Query import getItemContent  #44 (line in Coconut source)
from prelude.Text.Feed.Query import getItemDescription  #44 (line in Coconut source)
from prelude.Text.Feed.Query import getItemEnclosure  #44 (line in Coconut source)
from prelude.Text.Feed.Query import getItemId  #44 (line in Coconut source)
from prelude.Text.Feed.Query import getItemLink  #44 (line in Coconut source)
from prelude.Text.Feed.Query import getItemPublishDateString  #44 (line in Coconut source)
from prelude.Text.Feed.Query import getItemRights  #44 (line in Coconut source)
from prelude.Text.Feed.Query import getItemTitle  #44 (line in Coconut source)
from prelude.Text.Feed.Query import parseFeedDate  #44 (line in Coconut source)
from prelude.Text.Feed.Types import AtomFeed  #69 (line in Coconut source)
from prelude.Text.Feed.Types import AtomItem  #69 (line in Coconut source)
from prelude.Text.Feed.Types import AtomKind  #69 (line in Coconut source)
from prelude.Text.Feed.Types import Feed  #69 (line in Coconut source)
from prelude.Text.Feed.Types import FeedKind  #69 (line in Coconut source)
from prelude.Text.Feed.Types import Item  #69 (line in Coconut source)
from prelude.Text.Feed.Types import RDFKind  #69 (line in Coconut source)
from prelude.Text.Feed.Types import RSS1Feed  #69 (line in Coconut source)
from prelude.Text.Feed.Types import RSS1Item  #69 (line in Coconut source)
from prelude.Text.Feed.Types import RSSFeed  #69 (line in Coconut source)
from prelude.Text.Feed.Types import RSSItem  #69 (line in Coconut source)
from prelude.Text.Feed.Types import RSSKind  #69 (line in Coconut source)
from prelude.Text.Feed.Util import toFeedDateStringUTC  #83 (line in Coconut source)
import prelude.Text.RSS.Syntax as _RSS  #84 (line in Coconut source)
import prelude.Text.RSS1.Syntax as _RSS1  #85 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import RenderSettings  #86 (line in Coconut source)


if TYPE_CHECKING:  #89 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    def withAtomEntry(func: _coconut.typing.Callable[[Entry], Entry], item: Item) -> Item:  #89 (line in Coconut source)
        """
    withAtomEntry :: (Atom.Entry -> Atom.Entry) -> Item -> Item
    -- changes an item if it's Atom's
    """  #89 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #95 (line in Coconut source)
        if _coconut.isinstance(item, AtomItem):  #95 (line in Coconut source)
            entry = _coconut.data_fields_tuple(_coconut.fields_of(AtomItem)(item))[0]  #95 (line in Coconut source)
            return AtomItem(func(entry))  #95 (line in Coconut source)
        return item  #96 (line in Coconut source)


else:  #89 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    @_coconut_match_params('0 func, item', {"func": '_coconut.typing.Callable[[Entry], Entry]', "item": 'Item', "return": 'Item'})  #89 (line in Coconut source)
    def withAtomEntry(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #89 (line in Coconut source)
        """
    withAtomEntry :: (Atom.Entry -> Atom.Entry) -> Item -> Item
    -- changes an item if it's Atom's
    """  #89 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #89 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #89 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #89 (line in Coconut source)
        if not _coconut_match_check_0:  #95 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #95 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #95 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #95 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, AtomItem if TYPE_CHECKING or _coconut_type(AtomItem) is _coconut_type else _coconut_checkable(AtomItem)):  #95 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #95 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #95 (line in Coconut source)
                        _coconut_match_set_name_entry = _coconut_match_temp_1[0]  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_0 = True  #95 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #95 (line in Coconut source)
                        _coconut_match_check_0 = None  #95 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, AtomItem, 'AtomItem', 1, ())  #95 (line in Coconut source)
            if _coconut_match_check_0:  #95 (line in Coconut source)
                func = _coconut_match_set_name_func  #95 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #95 (line in Coconut source)

                return _coconut_tail_call_of(AtomItem)(func(entry))  #95 (line in Coconut source)

        if not _coconut_match_check_0:  #96 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("item" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("item")  #96 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_match_temp_2  #96 (line in Coconut source)
                if not _coconut_match_kwargs:  #96 (line in Coconut source)
                    _coconut_match_check_0 = True  #96 (line in Coconut source)
            if _coconut_match_check_0:  #96 (line in Coconut source)
                item = _coconut_match_set_name_item  #96 (line in Coconut source)

                return item  #96 (line in Coconut source)



        if not _coconut_match_check_0:  #89 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withAtomEntry', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #89 (line in Coconut source)




if TYPE_CHECKING:  #99 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    def withRSSItem(func: _coconut.typing.Callable[[_RSS.RSSItem], _RSS.RSSItem], item: Item) -> Item:  #99 (line in Coconut source)
        """
    withRSSItem :: (RSS.RSSItem -> RSS.RSSItem) -> Item -> Item
    """  #99 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #104 (line in Coconut source)
        if _coconut.isinstance(item, RSSItem):  #104 (line in Coconut source)
            rss_item = _coconut.data_fields_tuple(_coconut.fields_of(RSSItem)(item))[0]  #104 (line in Coconut source)
            return RSSItem(func(rss_item))  #104 (line in Coconut source)
        return item  #105 (line in Coconut source)


else:  #99 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    @_coconut_match_params('0 func, item', {"func": '_coconut.typing.Callable[[_RSS.RSSItem], _RSS.RSSItem]', "item": 'Item', "return": 'Item'})  #99 (line in Coconut source)
    def withRSSItem(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #99 (line in Coconut source)
        """
    withRSSItem :: (RSS.RSSItem -> RSS.RSSItem) -> Item -> Item
    """  #99 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #99 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #99 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #99 (line in Coconut source)
        if not _coconut_match_check_1:  #104 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #104 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #104 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #104 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, RSSItem if TYPE_CHECKING or _coconut_type(RSSItem) is _coconut_type else _coconut_checkable(RSSItem)):  #104 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #104 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #104 (line in Coconut source)
                        _coconut_match_set_name_rss_item = _coconut_match_temp_4[0]  #104 (line in Coconut source)
                        if not _coconut_match_kwargs:  #104 (line in Coconut source)
                            _coconut_match_check_1 = True  #104 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #104 (line in Coconut source)
                        _coconut_match_check_1 = None  #104 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_3, RSSItem, 'RSSItem', 1, ())  #104 (line in Coconut source)
            if _coconut_match_check_1:  #104 (line in Coconut source)
                func = _coconut_match_set_name_func  #104 (line in Coconut source)
                rss_item = _coconut_match_set_name_rss_item  #104 (line in Coconut source)

                return _coconut_tail_call_of(RSSItem)(func(rss_item))  #104 (line in Coconut source)

        if not _coconut_match_check_1:  #105 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("item" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("item")  #105 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_match_temp_5  #105 (line in Coconut source)
                if not _coconut_match_kwargs:  #105 (line in Coconut source)
                    _coconut_match_check_1 = True  #105 (line in Coconut source)
            if _coconut_match_check_1:  #105 (line in Coconut source)
                item = _coconut_match_set_name_item  #105 (line in Coconut source)

                return item  #105 (line in Coconut source)



        if not _coconut_match_check_1:  #99 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withRSSItem', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #99 (line in Coconut source)




if TYPE_CHECKING:  #108 (line in Coconut source)
    @_coconut_tco  #108 (line in Coconut source)
    def withRSS1Item(func: _coconut.typing.Callable[[_RSS1.Item], _RSS1.Item], item: Item) -> Item:  #108 (line in Coconut source)
        """
    withRSS1Item :: (RSS1.Item -> RSS1.Item) -> Item -> Item
    """  #108 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #113 (line in Coconut source)
        if _coconut.isinstance(item, RSS1Item):  #113 (line in Coconut source)
            rdf_item = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Item)(item))[0]  #113 (line in Coconut source)
            return RSS1Item(func(rdf_item))  #113 (line in Coconut source)
        return item  #114 (line in Coconut source)


# Everything that one kind says, put into another:


else:  #108 (line in Coconut source)
    @_coconut_tco  #108 (line in Coconut source)
    @_coconut_match_params('0 func, item', {"func": '_coconut.typing.Callable[[_RSS1.Item], _RSS1.Item]', "item": 'Item', "return": 'Item'})  #108 (line in Coconut source)
    def withRSS1Item(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #108 (line in Coconut source)
        """
    withRSS1Item :: (RSS1.Item -> RSS1.Item) -> Item -> Item
    """  #108 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #108 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #108 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #108 (line in Coconut source)
        if not _coconut_match_check_2:  #113 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #113 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #113 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #113 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, RSS1Item if TYPE_CHECKING or _coconut_type(RSS1Item) is _coconut_type else _coconut_checkable(RSS1Item)):  #113 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #113 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #113 (line in Coconut source)
                        _coconut_match_set_name_rdf_item = _coconut_match_temp_7[0]  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_2 = True  #113 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #113 (line in Coconut source)
                        _coconut_match_check_2 = None  #113 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_6, RSS1Item, 'RSS1Item', 1, ())  #113 (line in Coconut source)
            if _coconut_match_check_2:  #113 (line in Coconut source)
                func = _coconut_match_set_name_func  #113 (line in Coconut source)
                rdf_item = _coconut_match_set_name_rdf_item  #113 (line in Coconut source)

                return _coconut_tail_call_of(RSS1Item)(func(rdf_item))  #113 (line in Coconut source)

        if not _coconut_match_check_2:  #114 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("item" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("item")  #114 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_match_temp_8  #114 (line in Coconut source)
                if not _coconut_match_kwargs:  #114 (line in Coconut source)
                    _coconut_match_check_2 = True  #114 (line in Coconut source)
            if _coconut_match_check_2:  #114 (line in Coconut source)
                item = _coconut_match_set_name_item  #114 (line in Coconut source)

                return item  #114 (line in Coconut source)






        if not _coconut_match_check_2:  #108 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withRSS1Item', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #108 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #120 (line in Coconut source)
_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #120 (line in Coconut source)

@_coconut_tco  #120 (line in Coconut source)
def _setting(setter: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_X_0], _coconut_typevar_X_0], value: Maybe[_coconut_typevar_A_0]) -> T.List[_coconut.typing.Callable[[_coconut_typevar_X_0], _coconut_typevar_X_0]]:  #120 (line in Coconut source)
    return _coconut_tail_call_of(mb)(  #120 (line in Coconut source)
        lambda x: _coconut_partial(setter, x), value)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_setting)  #120 (line in Coconut source)


_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #125 (line in Coconut source)

def _through(steps: _coconut.typing.Iterable[(_coconut.typing.Callable[[_coconut_typevar_X_1], _coconut_typevar_X_1])], start: _coconut_typevar_X_1) -> _coconut_typevar_X_1:  #125 (line in Coconut source)
    return reduce(  #125 (line in Coconut source)
        lambda x, step: step(x), steps, start)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_through)  #125 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def _date_for(kind: FeedKind, date: str) -> str:  #130 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #130 (line in Coconut source)
        date, _coconut_partial(toFeedDateStringUTC, kind), parseFeedDate(date))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_date_for)  #130 (line in Coconut source)


if TYPE_CHECKING:  #135 (line in Coconut source)
    def _is_kind(kind: FeedKind, x: _coconut.typing.Union[Feed, Item]) -> bool:  #135 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #135 (line in Coconut source)
            if _coconut.isinstance(kind, _coconut.unhandled_data_type(AtomKind, 0)[0] or AtomKind) or _coconut.isinstance(kind, _coconut.unhandled_data_type(RSSKind, 1)[0] or RSSKind) or _coconut.isinstance(kind, _coconut.unhandled_data_type(RDFKind, 1)[0] or RDFKind):  #135 (line in Coconut source)
                pass  #135 (line in Coconut source)
            else:  #135 (line in Coconut source)
                _coconut.match_must_be_total(kind)  #135 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, AtomKind, 'AtomKind', 0)  # type: _coconut_matched_fields  #137 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, RSSKind, 'RSSKind', 1)  # type: _coconut_matched_fields  #138 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, RDFKind, 'RDFKind', 1)  # type: _coconut_matched_fields  #139 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(AtomKind, _coconut.typing.cast(AtomKind, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #137 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_0):  #137 (line in Coconut source)
            return (isinstance)(x, (AtomFeed, AtomItem))  #137 (line in Coconut source)
        if _coconut.isinstance(kind, RSSKind):  #138 (line in Coconut source)
            return (isinstance)(x, (RSSFeed, RSSItem))  #138 (line in Coconut source)
        if _coconut.isinstance(kind, RDFKind):  #139 (line in Coconut source)
            return (isinstance)(x, (RSS1Feed, RSS1Item))  #139 (line in Coconut source)


        raise _coconut.NotImplementedError  #135 (line in Coconut source)
else:  #135 (line in Coconut source)
    @_coconut_match_params('1 kind, x', {"kind": 'FeedKind', "x": '_coconut.typing.Union[Feed, Item]', "return": 'bool'})  #135 (line in Coconut source)
    def _is_kind(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #135 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #135 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #135 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #135 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #135 (line in Coconut source)
        if not _coconut_match_check_3:  #137 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #137 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #137 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #137 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #137 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, AtomKind if TYPE_CHECKING or _coconut_type(AtomKind) is _coconut_type else _coconut_checkable(AtomKind)):  #137 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_9, AtomKind, 'AtomKind', 0)  # type: _coconut_matched_fields  #137 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10  #137 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #137 (line in Coconut source)
                        if not _coconut_match_kwargs:  #137 (line in Coconut source)
                            _coconut_match_check_3 = True  #137 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #137 (line in Coconut source)
                        _coconut_match_check_3 = None  #137 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_9, AtomKind, 'AtomKind', 0, ())  #137 (line in Coconut source)
            if _coconut_match_check_3:  #137 (line in Coconut source)
                x = _coconut_match_set_name_x  #137 (line in Coconut source)

                return (isinstance)(x, (AtomFeed, AtomItem))  #137 (line in Coconut source)

        if not _coconut_match_check_3:  #138 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #138 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #138 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #138 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, RSSKind if TYPE_CHECKING or _coconut_type(RSSKind) is _coconut_type else _coconut_checkable(RSSKind)):  #138 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, RSSKind, 'RSSKind', 1)  # type: _coconut_matched_fields  #138 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_13  #138 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #138 (line in Coconut source)
                        if not _coconut_match_kwargs:  #138 (line in Coconut source)
                            _coconut_match_check_3 = True  #138 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #138 (line in Coconut source)
                        _coconut_match_check_3 = None  #138 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_12, RSSKind, 'RSSKind', 1, ())  #138 (line in Coconut source)
            if _coconut_match_check_3:  #138 (line in Coconut source)
                x = _coconut_match_set_name_x  #138 (line in Coconut source)

                return (isinstance)(x, (RSSFeed, RSSItem))  #138 (line in Coconut source)

        if not _coconut_match_check_3:  #139 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #139 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #139 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #139 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #139 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, RDFKind if TYPE_CHECKING or _coconut_type(RDFKind) is _coconut_type else _coconut_checkable(RDFKind)):  #139 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_15, RDFKind, 'RDFKind', 1)  # type: _coconut_matched_fields  #139 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_16  #139 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #139 (line in Coconut source)
                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                            _coconut_match_check_3 = True  #139 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #139 (line in Coconut source)
                        _coconut_match_check_3 = None  #139 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_15, RDFKind, 'RDFKind', 1, ())  #139 (line in Coconut source)
            if _coconut_match_check_3:  #139 (line in Coconut source)
                x = _coconut_match_set_name_x  #139 (line in Coconut source)

                return (isinstance)(x, (RSS1Feed, RSS1Item))  #139 (line in Coconut source)



        if not _coconut_match_check_3:  #135 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_kind', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #135 (line in Coconut source)




@_coconut_tco  #142 (line in Coconut source)
def _markup(element: Element) -> str:  #142 (line in Coconut source)
    """XHTML as it would be written."""  #143 (line in Coconut source)
    return _coconut_tail_call_of(fromMaybe)(allText(element), renderFeedWith(  #144 (line in Coconut source)
        RenderSettings(rsXMLDeclaration=False), ident, element))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_markup)  #142 (line in Coconut source)


if TYPE_CHECKING:  #149 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    def _html_content(item: Item) -> Maybe[str]:  #149 (line in Coconut source)
        """An item's content as HTML, as far as it's known to be."""  #149 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #152 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #152 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, XHTMLContent, 'XHTMLContent', 1)  # type: _coconut_matched_fields  #152 (line in Coconut source)
        if _coconut.isinstance(item, AtomItem) and _coconut.bool():  #153 (line in Coconut source)
            element = _coconut_sentinel  #152 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(AtomItem)(item))[0]  #153 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Entry)  #153 (line in Coconut source)
            return Just(_markup(element))  #154 (line in Coconut source)
        _coconut_case_item_1 = _coconut_sentinel  #155 (line in Coconut source)
        return getItemContent(_coconut_case_item_1)  #155 (line in Coconut source)


else:  #149 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    @_coconut_match_params('0 item', {"item": 'Item', "return": 'Maybe[str]'})  #149 (line in Coconut source)
    def _html_content(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #149 (line in Coconut source)
        """An item's content as HTML, as far as it's known to be."""  #149 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #149 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #149 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #149 (line in Coconut source)
        if not _coconut_match_check_4:  #152 (line in Coconut source)
            if _coconut_match_args_len == 1:  #152 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #152 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, AtomItem if TYPE_CHECKING or _coconut_type(  #152 (line in Coconut source)
                    AtomItem) is _coconut_type else _coconut_checkable(AtomItem)):  #153 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #152 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #152 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_19[0]  #152 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_20, Entry if TYPE_CHECKING or _coconut_type(Entry) is _coconut_type else _coconut_checkable(Entry)):  #152 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut.getattr(_coconut_match_temp_20, 'entryContent', _coconut_sentinel)  #152 (line in Coconut source)
                            if (_coconut_match_temp_21 is not _coconut_sentinel) and (_coconut.isinstance(_coconut_match_temp_21, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #152 (line in Coconut source)
                                _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Just, 'Just', 1)  # type: _coconut_matched_fields  #152 (line in Coconut source)
                                if _coconut_match_temp_22 is not None:  #152 (line in Coconut source)
                                    _coconut_match_temp_23 = _coconut_match_temp_22[0]  #152 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_match_temp_23, XHTMLContent if TYPE_CHECKING or _coconut_type(XHTMLContent) is _coconut_type else _coconut_checkable(XHTMLContent)):  #152 (line in Coconut source)
                                        _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, XHTMLContent, 'XHTMLContent', 1)  # type: _coconut_matched_fields  #152 (line in Coconut source)
                                        if _coconut_match_temp_24 is not None:  #152 (line in Coconut source)
                                            _coconut_match_set_name_element = _coconut_match_temp_24[0]  #152 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #152 (line in Coconut source)
                                                _coconut_match_check_4 = True  #152 (line in Coconut source)
                                        elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #152 (line in Coconut source)
                                            _coconut_match_check_4 = None  #152 (line in Coconut source)
                                            _coconut_match_left_out_4 = (_coconut_match_temp_23, XHTMLContent, 'XHTMLContent', 1, ())  #152 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #152 (line in Coconut source)
                                    _coconut_match_check_4 = None  #152 (line in Coconut source)
                                    _coconut_match_left_out_4 = (_coconut_match_temp_21, Just, 'Just', 1, ())  #152 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #152 (line in Coconut source)
                        _coconut_match_check_4 = None  #152 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_18, AtomItem, 'AtomItem', 1, ())  #152 (line in Coconut source)
            if _coconut_match_check_4:  #152 (line in Coconut source)
                element = _coconut_match_set_name_element  #152 (line in Coconut source)

                return _coconut_tail_call_of(Just)(_markup(element))  #154 (line in Coconut source)

        if not _coconut_match_check_4:  #155 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("item" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("item")  #155 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_match_temp_25  #155 (line in Coconut source)
                if not _coconut_match_kwargs:  #155 (line in Coconut source)
                    _coconut_match_check_4 = True  #155 (line in Coconut source)
            if _coconut_match_check_4:  #155 (line in Coconut source)
                item = _coconut_match_set_name_item  #155 (line in Coconut source)

                return _coconut_tail_call_of(getItemContent)(item)  #155 (line in Coconut source)



        if not _coconut_match_check_4:  #149 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _html_content', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #149 (line in Coconut source)




if TYPE_CHECKING:  #158 (line in Coconut source)
    @_coconut_tco  #158 (line in Coconut source)
    def _html_description(item: Item) -> Maybe[str]:  #158 (line in Coconut source)
        """An item's description, in the same way."""  #158 (line in Coconut source)

        _coconut_case_fields_9 = _coconut_match_fields(None, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #161 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #161 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, XHTMLString, 'XHTMLString', 1)  # type: _coconut_matched_fields  #161 (line in Coconut source)
        if _coconut.isinstance(item, AtomItem) and _coconut.bool():  #162 (line in Coconut source)
            element = _coconut_sentinel  #161 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(AtomItem)(item))[0]  #162 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Entry)  #162 (line in Coconut source)
            return Just(_markup(element))  #163 (line in Coconut source)
        _coconut_case_item_3 = _coconut_sentinel  #164 (line in Coconut source)
        return getItemDescription(_coconut_case_item_3)  #164 (line in Coconut source)


else:  #158 (line in Coconut source)
    @_coconut_tco  #158 (line in Coconut source)
    @_coconut_match_params('0 item', {"item": 'Item', "return": 'Maybe[str]'})  #158 (line in Coconut source)
    def _html_description(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #158 (line in Coconut source)
        """An item's description, in the same way."""  #158 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #158 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #158 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #158 (line in Coconut source)
        if not _coconut_match_check_5:  #161 (line in Coconut source)
            if _coconut_match_args_len == 1:  #161 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #161 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, AtomItem if TYPE_CHECKING or _coconut_type(  #161 (line in Coconut source)
                    AtomItem) is _coconut_type else _coconut_checkable(AtomItem)):  #162 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #161 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #161 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_temp_27[0]  #161 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_28, Entry if TYPE_CHECKING or _coconut_type(Entry) is _coconut_type else _coconut_checkable(Entry)):  #161 (line in Coconut source)
                            _coconut_match_temp_29 = _coconut.getattr(_coconut_match_temp_28, 'entrySummary', _coconut_sentinel)  #161 (line in Coconut source)
                            if (_coconut_match_temp_29 is not _coconut_sentinel) and (_coconut.isinstance(_coconut_match_temp_29, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #161 (line in Coconut source)
                                _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, Just, 'Just', 1)  # type: _coconut_matched_fields  #161 (line in Coconut source)
                                if _coconut_match_temp_30 is not None:  #161 (line in Coconut source)
                                    _coconut_match_temp_31 = _coconut_match_temp_30[0]  #161 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_match_temp_31, XHTMLString if TYPE_CHECKING or _coconut_type(XHTMLString) is _coconut_type else _coconut_checkable(XHTMLString)):  #161 (line in Coconut source)
                                        _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, XHTMLString, 'XHTMLString', 1)  # type: _coconut_matched_fields  #161 (line in Coconut source)
                                        if _coconut_match_temp_32 is not None:  #161 (line in Coconut source)
                                            _coconut_match_set_name_element = _coconut_match_temp_32[0]  #161 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #161 (line in Coconut source)
                                                _coconut_match_check_5 = True  #161 (line in Coconut source)
                                        elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #161 (line in Coconut source)
                                            _coconut_match_check_5 = None  #161 (line in Coconut source)
                                            _coconut_match_left_out_5 = (_coconut_match_temp_31, XHTMLString, 'XHTMLString', 1, ())  #161 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #161 (line in Coconut source)
                                    _coconut_match_check_5 = None  #161 (line in Coconut source)
                                    _coconut_match_left_out_5 = (_coconut_match_temp_29, Just, 'Just', 1, ())  #161 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #161 (line in Coconut source)
                        _coconut_match_check_5 = None  #161 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_26, AtomItem, 'AtomItem', 1, ())  #161 (line in Coconut source)
            if _coconut_match_check_5:  #161 (line in Coconut source)
                element = _coconut_match_set_name_element  #161 (line in Coconut source)

                return _coconut_tail_call_of(Just)(_markup(element))  #163 (line in Coconut source)

        if not _coconut_match_check_5:  #164 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("item" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("item")  #164 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_match_temp_33  #164 (line in Coconut source)
                if not _coconut_match_kwargs:  #164 (line in Coconut source)
                    _coconut_match_check_5 = True  #164 (line in Coconut source)
            if _coconut_match_check_5:  #164 (line in Coconut source)
                item = _coconut_match_set_name_item  #164 (line in Coconut source)

                return _coconut_tail_call_of(getItemDescription)(item)  #164 (line in Coconut source)



        if not _coconut_match_check_5:  #158 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _html_description', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_5)  #158 (line in Coconut source)




@_coconut_tco  #167 (line in Coconut source)
def _item_id(item: Item) -> Maybe[(_coconut.typing.Tuple[bool, str])]:  #167 (line in Coconut source)
    """An identifier, and whether it's an address that can be opened, which Atom's needn't be."""  #168 (line in Coconut source)
    return _coconut_tail_call_of(getItemId(item).__fmap__)(  #169 (line in Coconut source)
        lambda found: (found[0] and found[1].startswith(("http://", "https://")), found[1]))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_item_id)  #167 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def translateItemTo(kind: FeedKind, item: Item) -> Item:  #174 (line in Coconut source)
    """
    translateItemTo :: FeedKind -> Item -> Item
    """  #177 (line in Coconut source)
    if _is_kind(kind, item):  #178 (line in Coconut source)
        return item  #178 (line in Coconut source)
    return _coconut_tail_call_of(_through)([  #178 (line in Coconut source)
        *_setting(withItemTitle, getItemTitle(item)),  #179 (line in Coconut source)
        *_setting(withItemLink, getItemLink(item)),  #180 (line in Coconut source)
        *_setting(_with_uri, getItemLink(item)),  #181 (line in Coconut source)
        *_setting(_with_html, _html_description(item)),  #182 (line in Coconut source)
        *_setting(withItemContent, _html_content(item)),  #183 (line in Coconut source)
        *_setting(withItemAuthor, getItemAuthor(item)),  #184 (line in Coconut source)
        _coconut_partial(withItemCategories,  #185 (line in Coconut source)
            [(category, nothing) for category in getItemCategories(item)]),  #186 (line in Coconut source)
        *mb(lambda found: _coconut_partial(withItemId, *found), _item_id(item)),  #188 (line in Coconut source)
        *_setting(withItemCommentLink, getItemCommentLink(item)),  #189 (line in Coconut source)
        *mb(lambda found: _coconut_partial(withItemEnclosure, *found), getItemEnclosure(item)),  #190 (line in Coconut source)
        *_setting(  #191 (line in Coconut source)
            withItemPubDate, getItemPublishDateString(item).__fmap__(_coconut_partial(_date_for, kind))),  #192 (line in Coconut source)
        *_setting(withItemRights, getItemRights(item))]  #194 (line in Coconut source)
        , newItem(kind))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(translateItemTo)  #174 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def _with_uri(uri: str, item: Item) -> Item:  #198 (line in Coconut source)
    """An item's identifier where there has to be one, until there's a better one."""  #199 (line in Coconut source)
    return _coconut_tail_call_of((withRSS1Item))(_coconut.operator.methodcaller("_replace", itemURI=uri),  #200 (line in Coconut source)
        (withAtomEntry)(_coconut.operator.methodcaller("_replace", entryId=uri), item))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_uri)  #198 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def _with_html(html: str, item: Item) -> Item:  #207 (line in Coconut source)
    """A description, which is HTML in RSS, so Atom's has to say that it is."""  #208 (line in Coconut source)
    return _coconut_tail_call_of((withAtomEntry))(  #209 (line in Coconut source)
        _coconut.operator.methodcaller("_replace", entrySummary=Just(HTMLString(html))),  #210 (line in Coconut source)
        withItemDescription(html, item))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_html)  #207 (line in Coconut source)


if TYPE_CHECKING:  #214 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    def _own_uri(feed: Feed) -> Maybe[str]:  #214 (line in Coconut source)
        """Where a feed is, as far as it says: RSS 2.0's link is to the page that it's about."""  #214 (line in Coconut source)

        _coconut_case_fields_12 = _coconut_match_fields(None, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #217 (line in Coconut source)
        if _coconut.isinstance(feed, RSSFeed):  #217 (line in Coconut source)
            return nothing  #217 (line in Coconut source)
        return getFeedHome(feed)  #218 (line in Coconut source)


else:  #214 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    @_coconut_match_params('0 feed', {"feed": 'Feed', "return": 'Maybe[str]'})  #214 (line in Coconut source)
    def _own_uri(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #214 (line in Coconut source)
        """Where a feed is, as far as it says: RSS 2.0's link is to the page that it's about."""  #214 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #214 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #214 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #214 (line in Coconut source)
        if not _coconut_match_check_6:  #217 (line in Coconut source)
            if _coconut_match_args_len == 1:  #217 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #217 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, RSSFeed if TYPE_CHECKING or _coconut_type(RSSFeed) is _coconut_type else _coconut_checkable(RSSFeed)):  #217 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #217 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #217 (line in Coconut source)
                        if not _coconut_match_kwargs:  #217 (line in Coconut source)
                            _coconut_match_check_6 = True  #217 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #217 (line in Coconut source)
                        _coconut_match_check_6 = None  #217 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_34, RSSFeed, 'RSSFeed', 1, ())  #217 (line in Coconut source)
            if _coconut_match_check_6:  #217 (line in Coconut source)

                return nothing  #217 (line in Coconut source)

        if not _coconut_match_check_6:  #218 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("feed" in _coconut_match_kwargs)):  #218 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("feed")  #218 (line in Coconut source)
                _coconut_match_set_name_feed = _coconut_match_temp_36  #218 (line in Coconut source)
                if not _coconut_match_kwargs:  #218 (line in Coconut source)
                    _coconut_match_check_6 = True  #218 (line in Coconut source)
            if _coconut_match_check_6:  #218 (line in Coconut source)
                feed = _coconut_match_set_name_feed  #218 (line in Coconut source)

                return _coconut_tail_call_of(getFeedHome)(feed)  #218 (line in Coconut source)



        if not _coconut_match_check_6:  #214 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _own_uri', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_6)  #214 (line in Coconut source)




if TYPE_CHECKING:  #221 (line in Coconut source)
    @_coconut_tco  #221 (line in Coconut source)
    def _with_feed_uri(uri: str, feed: Feed) -> Feed:  #221 (line in Coconut source)
        """A feed's identifier, where there has to be one."""  #221 (line in Coconut source)

        _coconut_case_fields_13 = _coconut_match_fields(None, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #225 (line in Coconut source)
        if _coconut.isinstance(feed, AtomFeed):  #224 (line in Coconut source)
            f = _coconut.data_fields_tuple(_coconut.fields_of(AtomFeed)(feed))[0]  #224 (line in Coconut source)
            return AtomFeed(f._replace(feedId=uri))  #224 (line in Coconut source)
        if _coconut.isinstance(feed, RSS1Feed):  #225 (line in Coconut source)
            _coconut_case_feed_0 = feed  #225 (line in Coconut source)
            return withFeedHome(uri, _coconut_case_feed_0)  #225 (line in Coconut source)
        return feed  #226 (line in Coconut source)


else:  #221 (line in Coconut source)
    @_coconut_tco  #221 (line in Coconut source)
    @_coconut_match_params('0 uri, feed', {"uri": 'str', "feed": 'Feed', "return": 'Feed'})  #221 (line in Coconut source)
    def _with_feed_uri(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #221 (line in Coconut source)
        """A feed's identifier, where there has to be one."""  #221 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #221 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #221 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #221 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #221 (line in Coconut source)
        if not _coconut_match_check_7:  #224 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("uri" not in _coconut_match_kwargs):  #224 (line in Coconut source)
                _coconut_match_set_name_uri = _coconut_match_args[0]  #224 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1]  #224 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, AtomFeed if TYPE_CHECKING or _coconut_type(AtomFeed) is _coconut_type else _coconut_checkable(AtomFeed)):  #224 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #224 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_38[0]  #224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #224 (line in Coconut source)
                            _coconut_match_check_7 = True  #224 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #224 (line in Coconut source)
                        _coconut_match_check_7 = None  #224 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_37, AtomFeed, 'AtomFeed', 1, ())  #224 (line in Coconut source)
            if _coconut_match_check_7:  #224 (line in Coconut source)
                uri = _coconut_match_set_name_uri  #224 (line in Coconut source)
                f = _coconut_match_set_name_f  #224 (line in Coconut source)

                return _coconut_tail_call_of(AtomFeed)(f._replace(feedId=uri))  #224 (line in Coconut source)

        if not _coconut_match_check_7:  #225 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #225 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("uri" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("feed" in _coconut_match_kwargs)):  #225 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("uri")  #225 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("feed")  #225 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, RSS1Feed if TYPE_CHECKING or _coconut_type(RSS1Feed) is _coconut_type else _coconut_checkable(RSS1Feed)):  #225 (line in Coconut source)
                    _coconut_match_set_name_uri = _coconut_match_temp_39  #225 (line in Coconut source)
                    _coconut_match_set_name_feed = _coconut_match_temp_40  #225 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #225 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #225 (line in Coconut source)
                        if not _coconut_match_kwargs:  #225 (line in Coconut source)
                            _coconut_match_check_7 = True  #225 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_41 is None:  #225 (line in Coconut source)
                        _coconut_match_check_7 = None  #225 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_40, RSS1Feed, 'RSS1Feed', 1, ())  #225 (line in Coconut source)
            if _coconut_match_check_7:  #225 (line in Coconut source)
                uri = _coconut_match_set_name_uri  #225 (line in Coconut source)
                feed = _coconut_match_set_name_feed  #225 (line in Coconut source)

                return _coconut_tail_call_of(withFeedHome)(uri, feed)  #225 (line in Coconut source)

        if not _coconut_match_check_7:  #226 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #226 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("feed" in _coconut_match_kwargs)):  #226 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("feed")  #226 (line in Coconut source)
                _coconut_match_set_name_feed = _coconut_match_temp_42  #226 (line in Coconut source)
                if not _coconut_match_kwargs:  #226 (line in Coconut source)
                    _coconut_match_check_7 = True  #226 (line in Coconut source)
            if _coconut_match_check_7:  #226 (line in Coconut source)
                feed = _coconut_match_set_name_feed  #226 (line in Coconut source)

                return feed  #226 (line in Coconut source)



        if not _coconut_match_check_7:  #221 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_feed_uri', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_7)  #221 (line in Coconut source)




@_coconut_tco  #229 (line in Coconut source)
def translateFeedTo(kind: FeedKind, feed: Feed) -> Feed:  #229 (line in Coconut source)
    """
    translateFeedTo :: FeedKind -> Feed -> Feed
    -- with all of its items (this isn't in Haskell's module)
    """  #233 (line in Coconut source)
    if _is_kind(kind, feed):  #234 (line in Coconut source)
        return feed  #234 (line in Coconut source)
    return _coconut_tail_call_of(_through)(  #234 (line in Coconut source)
        [_coconut_partial(withFeedTitle, getFeedTitle(feed)),  #235 (line in Coconut source)
        *_setting(_with_feed_uri, _own_uri(feed).__alt__(getFeedHTML(feed))),  #236 (line in Coconut source)
        *_setting(withFeedHome, _own_uri(feed)),  #237 (line in Coconut source)
        *_setting(withFeedHTML, getFeedHTML(feed)),  #238 (line in Coconut source)
        *_setting(withFeedDescription, getFeedDescription(feed)),  #239 (line in Coconut source)
        *_setting(withFeedPubDate, getFeedPubDate(feed).__fmap__(_coconut_partial(_date_for, kind))),  #240 (line in Coconut source)
        *_setting(  #241 (line in Coconut source)
            withFeedLastUpdate, getFeedLastUpdate(feed).__fmap__(_coconut_partial(_date_for, kind))),  #242 (line in Coconut source)
        *_setting(withFeedLanguage, getFeedLanguage(feed)),  #244 (line in Coconut source)
        _coconut_partial(withFeedCategories, getFeedCategories(feed)),  #245 (line in Coconut source)
        *_setting(  #246 (line in Coconut source)
            withFeedGenerator, getFeedGenerator(feed).__fmap__(lambda name: (name, nothing))),  #247 (line in Coconut source)
        *mb(  #249 (line in Coconut source)
            lambda image: _coconut_partial(withFeedLogoLink, image, fromMaybe(image, getFeedHTML(feed))),  #250 (line in Coconut source)
            getFeedLogoLink(feed)),  #251 (line in Coconut source)
        _coconut_partial(withFeedItems, [*map(_coconut_partial(translateItemTo, kind), feedItems(feed)),])]  #253 (line in Coconut source)
        , newFeed(kind))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(translateFeedTo)  #229 (line in Coconut source)


__all__ = [  #257 (line in Coconut source)
    "translateItemTo",  #258 (line in Coconut source)
    "translateFeedTo",  #259 (line in Coconut source)
    "withAtomEntry",  #260 (line in Coconut source)
    "withRSSItem",  #261 (line in Coconut source)
    "withRSS1Item"]  #262 (line in Coconut source)
