#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7221c030

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Text/Feed/Export.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Feed.Export (the feed package): writing a feed of any kind.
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



from prelude.base.feeds import renderFeedWith  #5 (line in Coconut source)
from prelude.base.types import Maybe  #6 (line in Coconut source)
from prelude.Data.XML.Types import Element  #7 (line in Coconut source)
import prelude.Text.Atom.Feed.Export as _Atom  #8 (line in Coconut source)
from prelude.Text.Feed.Types import AtomFeed  #9 (line in Coconut source)
from prelude.Text.Feed.Types import Feed  #9 (line in Coconut source)
from prelude.Text.Feed.Types import RSS1Feed  #9 (line in Coconut source)
from prelude.Text.Feed.Types import RSSFeed  #9 (line in Coconut source)
from prelude.Text.Feed.Types import XMLFeed  #9 (line in Coconut source)
import prelude.Text.RSS.Export as _RSS  #10 (line in Coconut source)
import prelude.Text.RSS1.Export as _RSS1  #11 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import RenderSettings  #12 (line in Coconut source)


if TYPE_CHECKING:  #15 (line in Coconut source)
    @_coconut_tco  #15 (line in Coconut source)
    def xmlFeed(feed: Feed) -> Element:  #15 (line in Coconut source)
        """
    xmlFeed :: Feed -> Element
    """  #15 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #15 (line in Coconut source)
            if _coconut.isinstance(feed, _coconut.unhandled_data_type(AtomFeed, 1)[0] or AtomFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSSFeed, 1)[0] or RSSFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSS1Feed, 1)[0] or RSS1Feed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(XMLFeed, 1)[0] or XMLFeed):  #15 (line in Coconut source)
                pass  #15 (line in Coconut source)
            else:  #15 (line in Coconut source)
                _coconut.match_must_be_total(feed)  #15 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #20 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #21 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #22 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #23 (line in Coconut source)
        if _coconut.isinstance(feed, AtomFeed):  #20 (line in Coconut source)
            _coconut_case_f_0 = _coconut.data_fields_tuple(_coconut.fields_of(AtomFeed)(feed))[0]  #20 (line in Coconut source)
            return _Atom.xmlFeed(_coconut_case_f_0)  #20 (line in Coconut source)
        if _coconut.isinstance(feed, RSSFeed):  #21 (line in Coconut source)
            _coconut_case_f_1 = _coconut.data_fields_tuple(_coconut.fields_of(RSSFeed)(feed))[0]  #21 (line in Coconut source)
            return _RSS.xmlRSS(_coconut_case_f_1)  #21 (line in Coconut source)
        if _coconut.isinstance(feed, RSS1Feed):  #22 (line in Coconut source)
            _coconut_case_f_2 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Feed)(feed))[0]  #22 (line in Coconut source)
            return _RSS1.xmlFeed(_coconut_case_f_2)  #22 (line in Coconut source)
        if _coconut.isinstance(feed, XMLFeed):  #23 (line in Coconut source)
            element = _coconut.data_fields_tuple(_coconut.fields_of(XMLFeed)(feed))[0]  #23 (line in Coconut source)
            return element  #23 (line in Coconut source)


        raise _coconut.NotImplementedError  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    @_coconut_tco  #15 (line in Coconut source)
    @_coconut_match_params('1 feed', {"feed": 'Feed', "return": 'Element'})  #15 (line in Coconut source)
    def xmlFeed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #15 (line in Coconut source)
        """
    xmlFeed :: Feed -> Element
    """  #15 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #15 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #15 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #15 (line in Coconut source)
        if not _coconut_match_check_0:  #20 (line in Coconut source)
            if _coconut_match_args_len == 1:  #20 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #20 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, AtomFeed if TYPE_CHECKING or _coconut_type(AtomFeed) is _coconut_type else _coconut_checkable(AtomFeed)):  #20 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #20 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #20 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_1[0]  #20 (line in Coconut source)
                        if not _coconut_match_kwargs:  #20 (line in Coconut source)
                            _coconut_match_check_0 = True  #20 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #20 (line in Coconut source)
                        _coconut_match_check_0 = None  #20 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, AtomFeed, 'AtomFeed', 1, ())  #20 (line in Coconut source)
            if _coconut_match_check_0:  #20 (line in Coconut source)
                f = _coconut_match_set_name_f  #20 (line in Coconut source)

                return _coconut_tail_call_of(_Atom.xmlFeed)(f)  #20 (line in Coconut source)

        if not _coconut_match_check_0:  #21 (line in Coconut source)
            if _coconut_match_args_len == 1:  #21 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #21 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, RSSFeed if TYPE_CHECKING or _coconut_type(RSSFeed) is _coconut_type else _coconut_checkable(RSSFeed)):  #21 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #21 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #21 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_3[0]  #21 (line in Coconut source)
                        if not _coconut_match_kwargs:  #21 (line in Coconut source)
                            _coconut_match_check_0 = True  #21 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #21 (line in Coconut source)
                        _coconut_match_check_0 = None  #21 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, RSSFeed, 'RSSFeed', 1, ())  #21 (line in Coconut source)
            if _coconut_match_check_0:  #21 (line in Coconut source)
                f = _coconut_match_set_name_f  #21 (line in Coconut source)

                return _coconut_tail_call_of(_RSS.xmlRSS)(f)  #21 (line in Coconut source)

        if not _coconut_match_check_0:  #22 (line in Coconut source)
            if _coconut_match_args_len == 1:  #22 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #22 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, RSS1Feed if TYPE_CHECKING or _coconut_type(RSS1Feed) is _coconut_type else _coconut_checkable(RSS1Feed)):  #22 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #22 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #22 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_5[0]  #22 (line in Coconut source)
                        if not _coconut_match_kwargs:  #22 (line in Coconut source)
                            _coconut_match_check_0 = True  #22 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #22 (line in Coconut source)
                        _coconut_match_check_0 = None  #22 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, RSS1Feed, 'RSS1Feed', 1, ())  #22 (line in Coconut source)
            if _coconut_match_check_0:  #22 (line in Coconut source)
                f = _coconut_match_set_name_f  #22 (line in Coconut source)

                return _coconut_tail_call_of(_RSS1.xmlFeed)(f)  #22 (line in Coconut source)

        if not _coconut_match_check_0:  #23 (line in Coconut source)
            if _coconut_match_args_len == 1:  #23 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #23 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, XMLFeed if TYPE_CHECKING or _coconut_type(XMLFeed) is _coconut_type else _coconut_checkable(XMLFeed)):  #23 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #23 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #23 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_7[0]  #23 (line in Coconut source)
                        if not _coconut_match_kwargs:  #23 (line in Coconut source)
                            _coconut_match_check_0 = True  #23 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #23 (line in Coconut source)
                        _coconut_match_check_0 = None  #23 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, XMLFeed, 'XMLFeed', 1, ())  #23 (line in Coconut source)
            if _coconut_match_check_0:  #23 (line in Coconut source)
                element = _coconut_match_set_name_element  #23 (line in Coconut source)

                return element  #23 (line in Coconut source)



        if not _coconut_match_check_0:  #15 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def xmlFeed', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #15 (line in Coconut source)




@_coconut_tco  #26 (line in Coconut source)
def textFeed(feed: Feed) -> Maybe[str]:  #26 (line in Coconut source)
    """
    textFeed :: Feed -> Maybe Text
    """  #29 (line in Coconut source)
    return _coconut_tail_call_of(textFeedWith)(  #30 (line in Coconut source)
        _RSS1.rss1Settings if (isinstance)(feed, RSS1Feed) else RenderSettings(), feed)  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textFeed)  #26 (line in Coconut source)


@_coconut_tco  #35 (line in Coconut source)
def textFeedWith(settings: RenderSettings, feed: Feed) -> Maybe[str]:  #35 (line in Coconut source)
    """
    textFeedWith :: RenderSettings -> Feed -> Maybe Text
    """  #38 (line in Coconut source)
    return _coconut_tail_call_of(renderFeedWith)(settings, xmlFeed, feed)  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textFeedWith)  #35 (line in Coconut source)


__all__ = [  #42 (line in Coconut source)
    "xmlFeed",  #43 (line in Coconut source)
    "textFeed",  #44 (line in Coconut source)
    "textFeedWith"]  #45 (line in Coconut source)
