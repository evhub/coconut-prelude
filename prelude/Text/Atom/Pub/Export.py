#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x74bca9a6

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Text/Atom/Pub/Export.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Atom.Pub.Export (the feed package): Atom Publishing Protocol documents as XML.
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



from prelude.base.feeds import leaf  #5 (line in Coconut source)
from prelude.base.feeds import mb  #5 (line in Coconut source)
from prelude.base.feeds import mkAttr  #5 (line in Coconut source)
from prelude.base.feeds import node  #5 (line in Coconut source)
from prelude.base.types import Just  #6 (line in Coconut source)
from prelude.base.types import Maybe  #6 (line in Coconut source)
from prelude.Data.XML.Types import Attributes  #7 (line in Coconut source)
from prelude.Data.XML.Types import Element  #7 (line in Coconut source)
from prelude.Data.XML.Types import Name  #7 (line in Coconut source)
from prelude.Text.Atom.Feed.Export import xmlCategory  #8 (line in Coconut source)
from prelude.Text.Atom.Feed.Export import xmlTitle  #8 (line in Coconut source)
from prelude.Text.Atom.Pub import Accept  #9 (line in Coconut source)
from prelude.Text.Atom.Pub import Categories  #9 (line in Coconut source)
from prelude.Text.Atom.Pub import CategoriesExternal  #9 (line in Coconut source)
from prelude.Text.Atom.Pub import CategoriesInline  #9 (line in Coconut source)
from prelude.Text.Atom.Pub import Collection  #9 (line in Coconut source)
from prelude.Text.Atom.Pub import Service  #9 (line in Coconut source)
from prelude.Text.Atom.Pub import Workspace  #9 (line in Coconut source)

#: appNS :: Text
#: -- RFC 5023's namespace (Haskell's has the one that its drafts had)
appNS: str = "http://www.w3.org/2007/app"  #21 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #21 (line in Coconut source)


@_coconut_tco  #24 (line in Coconut source)
def mkQName(namespace: Maybe[str], name: str) -> Name:  #24 (line in Coconut source)
    """
    mkQName :: Maybe Text -> Text -> Name
    """  #27 (line in Coconut source)
    return _coconut_tail_call_of(Name)(name, namespace)  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkQName)  #24 (line in Coconut source)


@_coconut_tco  #31 (line in Coconut source)
def mkElem(name: Name, attributes: Attributes, children: _coconut.typing.Sequence[Element]) -> Element:  #31 (line in Coconut source)
    """
    mkElem :: Name -> [Attr] -> [Element] -> Element
    """  #34 (line in Coconut source)
    return _coconut_tail_call_of(node)(name, attributes, children)  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkElem)  #31 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def mkLeaf(name: Name, attributes: Attributes, text: str) -> Element:  #38 (line in Coconut source)
    """
    mkLeaf :: Name -> [Attr] -> Text -> Element
    """  #41 (line in Coconut source)
    return _coconut_tail_call_of(leaf)(name, text, attributes)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkLeaf)  #38 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def _app(name: str) -> Name:  #45 (line in Coconut source)
    return _coconut_tail_call_of(Name)(name, Just(appNS), Just("app"))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_app)  #45 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def xmlService(service: Service) -> Element:  #48 (line in Coconut source)
    """
    xmlService :: Service -> Element
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of(node)(_app("service"), (), [  #52 (line in Coconut source)
        *map(xmlWorkspace, service.serviceWorkspaces), *service.serviceOther])  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xmlService)  #48 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def xmlWorkspace(workspace: Workspace) -> Element:  #57 (line in Coconut source)
    """
    xmlWorkspace :: Workspace -> Element
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(node)(_app("workspace"), (), [  #61 (line in Coconut source)
        xmlTitle(workspace.workspaceTitle),  #62 (line in Coconut source)
        *map(xmlCollection, workspace.workspaceCols),  #63 (line in Coconut source)
        *workspace.workspaceOther])  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xmlWorkspace)  #57 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def xmlCollection(collection: Collection) -> Element:  #68 (line in Coconut source)
    """
    xmlCollection :: Collection -> Element
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(node)(_app("collection"), [mkAttr("href", collection.collectionURI),], [  #72 (line in Coconut source)
        xmlTitle(collection.collectionTitle),  #73 (line in Coconut source)
        *map(xmlAccept, collection.collectionAccept),  #74 (line in Coconut source)
        *map(xmlCategories, collection.collectionCats),  #75 (line in Coconut source)
        *collection.collectionOther])  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xmlCollection)  #68 (line in Coconut source)


if TYPE_CHECKING:  #80 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    def xmlCategories(categories: Categories) -> Element:  #80 (line in Coconut source)
        """
    xmlCategories :: Categories -> Element
    """  #80 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #80 (line in Coconut source)
            if _coconut.isinstance(categories, _coconut.unhandled_data_type(CategoriesExternal, 1)[0] or CategoriesExternal) or _coconut.isinstance(categories, _coconut.unhandled_data_type(CategoriesInline, 3)[0] or CategoriesInline):  #80 (line in Coconut source)
                pass  #80 (line in Coconut source)
            else:  #80 (line in Coconut source)
                _coconut.match_must_be_total(categories)  #80 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, CategoriesExternal, 'CategoriesExternal', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, CategoriesInline, 'CategoriesInline', 3)  # type: _coconut_matched_fields  #86 (line in Coconut source)
        if _coconut.isinstance(categories, CategoriesExternal):  #85 (line in Coconut source)
            uri = _coconut.data_fields_tuple(_coconut.fields_of(CategoriesExternal)(categories))[0]  #85 (line in Coconut source)
            return node(_app("categories"), [mkAttr("href", uri),])  #85 (line in Coconut source)
        if _coconut.isinstance(categories, CategoriesInline):  #86 (line in Coconut source)
            fixed = _coconut.data_fields_tuple(_coconut.fields_of(CategoriesInline)(categories))[0]  #86 (line in Coconut source)
            scheme = _coconut.data_fields_tuple(_coconut.fields_of(CategoriesInline)(categories))[1]  #86 (line in Coconut source)
            _coconut_case_categories_0 = _coconut.data_fields_tuple(_coconut.fields_of(CategoriesInline)(categories))[2]  #86 (line in Coconut source)
            return node(_app("categories"), [  #86 (line in Coconut source)
                *mb(lambda is_fixed: mkAttr("fixed", "yes" if is_fixed else "no"), fixed),  #87 (line in Coconut source)
                *mb(_coconut_partial(mkAttr, "scheme"), scheme)],  #88 (line in Coconut source)
                [*map(xmlCategory, _coconut_case_categories_0),])  #89 (line in Coconut source)


        raise _coconut.NotImplementedError  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    @_coconut_match_params('1 categories', {"categories": 'Categories', "return": 'Element'})  #80 (line in Coconut source)
    def xmlCategories(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #80 (line in Coconut source)
        """
    xmlCategories :: Categories -> Element
    """  #80 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #80 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #80 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #80 (line in Coconut source)
        if not _coconut_match_check_0:  #85 (line in Coconut source)
            if _coconut_match_args_len == 1:  #85 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #85 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, CategoriesExternal if TYPE_CHECKING or _coconut_type(CategoriesExternal) is _coconut_type else _coconut_checkable(CategoriesExternal)):  #85 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, CategoriesExternal, 'CategoriesExternal', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #85 (line in Coconut source)
                        _coconut_match_set_name_uri = _coconut_match_temp_1[0]  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_0 = True  #85 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #85 (line in Coconut source)
                        _coconut_match_check_0 = None  #85 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, CategoriesExternal, 'CategoriesExternal', 1, ())  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)
                uri = _coconut_match_set_name_uri  #85 (line in Coconut source)

                return _coconut_tail_call_of(node)(_app("categories"), [mkAttr("href", uri),])  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            if _coconut_match_args_len == 1:  #86 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, CategoriesInline if TYPE_CHECKING or _coconut_type(CategoriesInline) is _coconut_type else _coconut_checkable(CategoriesInline)):  #86 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, CategoriesInline, 'CategoriesInline', 3)  # type: _coconut_matched_fields  #86 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #86 (line in Coconut source)
                        _coconut_match_set_name_fixed = _coconut_match_temp_3[0]  #86 (line in Coconut source)
                        _coconut_match_set_name_scheme = _coconut_match_temp_3[1]  #86 (line in Coconut source)
                        _coconut_match_set_name_categories = _coconut_match_temp_3[2]  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_0 = True  #86 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #86 (line in Coconut source)
                        _coconut_match_check_0 = None  #86 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, CategoriesInline, 'CategoriesInline', 3, ())  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                fixed = _coconut_match_set_name_fixed  #86 (line in Coconut source)
                scheme = _coconut_match_set_name_scheme  #86 (line in Coconut source)
                categories = _coconut_match_set_name_categories  #86 (line in Coconut source)

                return _coconut_tail_call_of(node)(_app("categories"), [  #86 (line in Coconut source)
                    *mb(lambda is_fixed: mkAttr("fixed", "yes" if is_fixed else "no"), fixed),  #87 (line in Coconut source)
                    *mb(_coconut_partial(mkAttr, "scheme"), scheme)],  #88 (line in Coconut source)
                    [*map(xmlCategory, categories),])  #89 (line in Coconut source)



        if not _coconut_match_check_0:  #80 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def xmlCategories', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #80 (line in Coconut source)




@_coconut_tco  #92 (line in Coconut source)
def xmlAccept(accept: Accept) -> Element:  #92 (line in Coconut source)
    """
    xmlAccept :: Accept -> Element
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(leaf)(_app("accept"), accept.acceptType)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xmlAccept)  #92 (line in Coconut source)


__all__ = [  #99 (line in Coconut source)
    "mkQName",  #100 (line in Coconut source)
    "mkElem",  #101 (line in Coconut source)
    "mkLeaf",  #102 (line in Coconut source)
    "mkAttr",  #103 (line in Coconut source)
    "appNS",  #104 (line in Coconut source)
    "xmlService",  #105 (line in Coconut source)
    "xmlWorkspace",  #106 (line in Coconut source)
    "xmlCollection",  #107 (line in Coconut source)
    "xmlCategories",  #108 (line in Coconut source)
    "xmlAccept"]  #109 (line in Coconut source)
