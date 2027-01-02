#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbad80957

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Text/URI/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.URI: URIs as RFC 3986 has them, whose parts have types that only allow what's
allowed there (the modern-uri package).

    from prelude.Text.URI import mkURI, relativeTo, render
    from prelude.Text.URI import QQ

    uri = QQ.uri("https://example.com/a%20b?page=2#top")

    [piece.text for piece in uri.uriPath]                     # ["a b"]
    render(uri)                     # "https://example.com/a%20b?page=2#top"
    fmap(render, relativeTo(QQ.uri("../c"), uri))  # Just("https://example.com/c")

mkURI and the functions for parts that can be wrong (mkScheme and mkHost) give their
result in any monad that can fail, such as IO or Maybe:

    async def page() -> IO[URI]:
        home = await mkURI("https://example.com/")
        return pure(appendPath([mkPathPiece("page")], home))

Text that's been put into a URI by these functions never needs to be escaped. render
writes what was read as it was, apart from differences that don't mean anything.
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



from prelude.base.classes import alt  #25 (line in Coconut source)
from prelude.base.types import Just  #26 (line in Coconut source)
from prelude.base.types import Left  #26 (line in Coconut source)
from prelude.base.types import Maybe  #26 (line in Coconut source)
from prelude.base.types import nothing  #26 (line in Coconut source)
from prelude.base.types import Right  #26 (line in Coconut source)
from prelude.Data.Maybe import isJust  #27 (line in Coconut source)
from prelude.Text.URI.Types import AnyQueryParam  #28 (line in Coconut source)
from prelude.Text.URI.Types import Authority  #28 (line in Coconut source)
from prelude.Text.URI.Types import emptyURI  #28 (line in Coconut source)
from prelude.Text.URI.Types import encodedPath  #28 (line in Coconut source)
from prelude.Text.URI.Types import Fragment  #28 (line in Coconut source)
from prelude.Text.URI.Types import Host  #28 (line in Coconut source)
from prelude.Text.URI.Types import isPathAbsolute  #28 (line in Coconut source)
from prelude.Text.URI.Types import makeAbsolute  #28 (line in Coconut source)
from prelude.Text.URI.Types import mkFragment  #28 (line in Coconut source)
from prelude.Text.URI.Types import mkHost  #28 (line in Coconut source)
from prelude.Text.URI.Types import mkPassword  #28 (line in Coconut source)
from prelude.Text.URI.Types import mkPathPiece  #28 (line in Coconut source)
from prelude.Text.URI.Types import mkQueryKey  #28 (line in Coconut source)
from prelude.Text.URI.Types import mkQueryValue  #28 (line in Coconut source)
from prelude.Text.URI.Types import mkScheme  #28 (line in Coconut source)
from prelude.Text.URI.Types import mkUsername  #28 (line in Coconut source)
from prelude.Text.URI.Types import ParseException  #28 (line in Coconut source)
from prelude.Text.URI.Types import ParseExceptionBs  #28 (line in Coconut source)
from prelude.Text.URI.Types import Password  #28 (line in Coconut source)
from prelude.Text.URI.Types import PathPiece  #28 (line in Coconut source)
from prelude.Text.URI.Types import QueryFlag  #28 (line in Coconut source)
from prelude.Text.URI.Types import QueryKey  #28 (line in Coconut source)
from prelude.Text.URI.Types import QueryParam  #28 (line in Coconut source)
from prelude.Text.URI.Types import QueryValue  #28 (line in Coconut source)
from prelude.Text.URI.Types import RText  #28 (line in Coconut source)
from prelude.Text.URI.Types import RTextException  #28 (line in Coconut source)
from prelude.Text.URI.Types import RTextLabel  #28 (line in Coconut source)
from prelude.Text.URI.Types import rtextSpelling  #28 (line in Coconut source)
from prelude.Text.URI.Types import Scheme  #28 (line in Coconut source)
from prelude.Text.URI.Types import unRText  #28 (line in Coconut source)
from prelude.Text.URI.Types import URI  #28 (line in Coconut source)
from prelude.Text.URI.Types import UserInfo  #28 (line in Coconut source)
from prelude.Text.URI.Types import Username  #28 (line in Coconut source)
from prelude.Text.URI.Parser import mkURI  #35 (line in Coconut source)
from prelude.Text.URI.Parser import mkURIBs  #35 (line in Coconut source)
from prelude.Text.URI.Parser import parser  #35 (line in Coconut source)
from prelude.Text.URI.Parser import parserBs  #35 (line in Coconut source)
from prelude.Text.URI.Render import render  #36 (line in Coconut source)
from prelude.Text.URI.Render import render_  #36 (line in Coconut source)
from prelude.Text.URI.Render import renderBs  #36 (line in Coconut source)
from prelude.Text.URI.Render import renderBs_  #36 (line in Coconut source)
from prelude.Text.URI.Render import renderStr  #36 (line in Coconut source)
from prelude.Text.URI.Render import renderStr_  #36 (line in Coconut source)


if TYPE_CHECKING:  #41 (line in Coconut source)
    _Path = _coconut.TypeAliasType("_Path", '_coconut.typing.Sequence[RText[PathPiece]]')  # type: _coconut.typing.TypeAlias  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    _Path = _coconut_type_alias('_Path', '_coconut.typing.Sequence[RText[PathPiece]]', _coconut.globals())  #41 (line in Coconut source)


_EMPTY: RText[PathPiece] = mkPathPiece("")  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def relativeTo(reference: URI, base: URI) -> Maybe[URI]:  #46 (line in Coconut source)
    """
    relativeTo :: URI -> URI -> Maybe URI
    -- what a reference means on a page that's at base, as section 5.2 of RFC 3986
    --  says (Nothing if base has no scheme)
    """  #51 (line in Coconut source)
    if isJust(base.uriScheme):  #52 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_resolved(reference, base))  #52 (line in Coconut source)
    return nothing  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(relativeTo)  #46 (line in Coconut source)


if TYPE_CHECKING:  #55 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    def _resolved(reference: URI, base: URI) -> URI:  #55 (line in Coconut source)

        if isJust(reference.uriScheme) or (isinstance)(reference.uriAuthority, Right):  #60 (line in Coconut source)
            return _with_path(isPathAbsolute(reference), reference.uriPath, reference._replace(  #61 (line in Coconut source)
                uriScheme=alt(reference.uriScheme, base.uriScheme)))  #62 (line in Coconut source)
        if not isPathAbsolute(reference) and not _joined(reference.uriPath):  #67 (line in Coconut source)
            return base._replace(  #68 (line in Coconut source)
                uriQuery=reference.uriQuery or base.uriQuery,  #69 (line in Coconut source)
                uriFragment=reference.uriFragment)  #70 (line in Coconut source)
        return _with_path(  #72 (line in Coconut source)
            *_merged(reference, base),  #73 (line in Coconut source)
            reference._replace(uriScheme=base.uriScheme, uriAuthority=base.uriAuthority))  #74 (line in Coconut source)


else:  #55 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    @_coconut_match_params('0 reference, base', {"reference": 'URI', "base": 'URI', "return": 'URI'})  #55 (line in Coconut source)
    def _resolved(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #55 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #55 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #55 (line in Coconut source)
        if not _coconut_match_check_0:  #57 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #57 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("reference" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("base" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("reference")  #57 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("base")  #57 (line in Coconut source)
                _coconut_match_set_name_reference = _coconut_match_temp_0  #57 (line in Coconut source)
                _coconut_match_set_name_base = _coconut_match_temp_1  #57 (line in Coconut source)
                if not _coconut_match_kwargs:  #57 (line in Coconut source)
                    _coconut_match_check_0 = True  #57 (line in Coconut source)
            if _coconut_match_check_0:  #57 (line in Coconut source)
                reference = _coconut_match_set_name_reference  #57 (line in Coconut source)
                base = _coconut_match_set_name_base  #57 (line in Coconut source)
                if isJust(reference.uriScheme) or (isinstance)(reference.uriAuthority, Right):  #60 (line in Coconut source)

                    return _coconut_tail_call_of(_with_path)(isPathAbsolute(reference), reference.uriPath, reference._replace(  #61 (line in Coconut source)
                        uriScheme=alt(reference.uriScheme, base.uriScheme)))  #62 (line in Coconut source)
                else:  #60 (line in Coconut source)
                    _coconut_match_check_0 = False  #57 (line in Coconut source)

        if not _coconut_match_check_0:  #64 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #64 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("reference" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("base" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("reference")  #64 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("base")  #64 (line in Coconut source)
                _coconut_match_set_name_reference = _coconut_match_temp_2  #64 (line in Coconut source)
                _coconut_match_set_name_base = _coconut_match_temp_3  #64 (line in Coconut source)
                if not _coconut_match_kwargs:  #64 (line in Coconut source)
                    _coconut_match_check_0 = True  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)
                reference = _coconut_match_set_name_reference  #64 (line in Coconut source)
                base = _coconut_match_set_name_base  #64 (line in Coconut source)
                if not isPathAbsolute(reference) and not _joined(reference.uriPath):  #67 (line in Coconut source)

                    return _coconut_tail_call_of(base._replace)(  #68 (line in Coconut source)
                        uriQuery=reference.uriQuery or base.uriQuery,  #69 (line in Coconut source)
                        uriFragment=reference.uriFragment)  #70 (line in Coconut source)
                else:  #67 (line in Coconut source)
                    _coconut_match_check_0 = False  #64 (line in Coconut source)

        if not _coconut_match_check_0:  #72 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #72 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("reference" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("base" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("reference")  #72 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("base")  #72 (line in Coconut source)
                _coconut_match_set_name_reference = _coconut_match_temp_4  #72 (line in Coconut source)
                _coconut_match_set_name_base = _coconut_match_temp_5  #72 (line in Coconut source)
                if not _coconut_match_kwargs:  #72 (line in Coconut source)
                    _coconut_match_check_0 = True  #72 (line in Coconut source)
            if _coconut_match_check_0:  #72 (line in Coconut source)
                reference = _coconut_match_set_name_reference  #72 (line in Coconut source)
                base = _coconut_match_set_name_base  #72 (line in Coconut source)

                return _coconut_tail_call_of(_with_path)(  #72 (line in Coconut source)
                    *_merged(reference, base),  #73 (line in Coconut source)
                    reference._replace(uriScheme=base.uriScheme, uriAuthority=base.uriAuthority))  #74 (line in Coconut source)



        if _coconut_match_check_0 is False:  #55 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _resolved', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)




if TYPE_CHECKING:  #78 (line in Coconut source)
    def _merged(reference: URI, base: URI) -> (_coconut.typing.Tuple[bool, _Path]):  #78 (line in Coconut source)
        """Where a path leads from the base's, and whether that starts with a slash."""  #78 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, URI, 'URI', 5)  # type: _coconut_matched_fields  #82 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
        if isPathAbsolute(reference):  #81 (line in Coconut source)
            return (True, encodedPath(reference))  #81 (line in Coconut source)
        if _coconut.isinstance(base, URI) and _coconut.bool():  #82 (line in Coconut source)
            _coconut_case_reference_0 = _coconut_sentinel  #82 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(URI)(base))[1]  #82 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Right)  #82 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(URI)(base))[2]  #82 (line in Coconut source)
            return (True, encodedPath(_coconut_case_reference_0))  #82 (line in Coconut source)
        _coconut_case_reference_1 = _coconut_sentinel  #83 (line in Coconut source)
        return (  #83 (line in Coconut source)
            isPathAbsolute(base), (*base.uriPath[:-1], *encodedPath(_coconut_case_reference_1)))  #84 (line in Coconut source)


else:  #78 (line in Coconut source)
    @_coconut_match_params('0 reference, base', {"reference": 'URI', "base": 'URI', "return": '(_coconut.typing.Tuple[bool, _Path])'})  #78 (line in Coconut source)
    def _merged(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)
        """Where a path leads from the base's, and whether that starts with a slash."""  #78 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #78 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
        if not _coconut_match_check_1:  #81 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("reference" not in _coconut_match_kwargs):  #81 (line in Coconut source)
                _coconut_match_set_name_reference = _coconut_match_args[0]  #81 (line in Coconut source)
                if not _coconut_match_kwargs:  #81 (line in Coconut source)
                    _coconut_match_check_1 = True  #81 (line in Coconut source)
            if _coconut_match_check_1:  #81 (line in Coconut source)
                reference = _coconut_match_set_name_reference  #81 (line in Coconut source)
                if isPathAbsolute(reference):  #81 (line in Coconut source)

                    return (True, encodedPath(reference))  #81 (line in Coconut source)
                else:  #81 (line in Coconut source)
                    _coconut_match_check_1 = False  #81 (line in Coconut source)

        if not _coconut_match_check_1:  #82 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("reference" not in _coconut_match_kwargs):  #82 (line in Coconut source)
                _coconut_match_set_name_reference = _coconut_match_args[0]  #82 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #82 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, URI if TYPE_CHECKING or _coconut_type(URI) is _coconut_type else _coconut_checkable(URI)):  #82 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, URI, 'URI', 5)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #82 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7[1]  #82 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_8, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #82 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Right, 'Right', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                            if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_7[2] == ()):  #82 (line in Coconut source)
                                if not _coconut_match_kwargs:  #82 (line in Coconut source)
                                    _coconut_match_check_1 = True  #82 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #82 (line in Coconut source)
                                _coconut_match_check_1 = None  #82 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_8, Right, 'Right', 1, ())  #82 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #82 (line in Coconut source)
                        _coconut_match_check_1 = None  #82 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, URI, 'URI', 5, ())  #82 (line in Coconut source)
            if _coconut_match_check_1:  #82 (line in Coconut source)
                reference = _coconut_match_set_name_reference  #82 (line in Coconut source)

                return (True, encodedPath(reference))  #82 (line in Coconut source)

        if not _coconut_match_check_1:  #83 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("reference" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("base" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("reference")  #83 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("base")  #83 (line in Coconut source)
                _coconut_match_set_name_reference = _coconut_match_temp_10  #83 (line in Coconut source)
                _coconut_match_set_name_base = _coconut_match_temp_11  #83 (line in Coconut source)
                if not _coconut_match_kwargs:  #83 (line in Coconut source)
                    _coconut_match_check_1 = True  #83 (line in Coconut source)
            if _coconut_match_check_1:  #83 (line in Coconut source)
                reference = _coconut_match_set_name_reference  #83 (line in Coconut source)
                base = _coconut_match_set_name_base  #83 (line in Coconut source)

                return (isPathAbsolute(base), (*base.uriPath[:-1], *encodedPath(reference)))  #84 (line in Coconut source)



        if not _coconut_match_check_1:  #78 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _merged', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #78 (line in Coconut source)




def _joined(path: _Path) -> str:  #88 (line in Coconut source)
    return "/".join(map(unRText, path))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #88 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def _with_path(absolute: bool, path: _Path, uri: URI) -> URI:  #91 (line in Coconut source)
    """A URI with another path, without the dots that mean some directory."""  #92 (line in Coconut source)
    is_absolute, pieces = _without_dots(absolute, path)  #93 (line in Coconut source)
    return _coconut_tail_call_of(uri._replace)(  #94 (line in Coconut source)
        uriPath=pieces,  #95 (line in Coconut source)
        uriAuthority=(  #96 (line in Coconut source)
            Left(is_absolute) if (isinstance)(uri.uriAuthority, Left) else uri.uriAuthority))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_path)  #91 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def appendPath(pieces: _Path, uri: URI) -> URI:  #102 (line in Coconut source)
    """
    appendPath :: [RText 'PathPiece] -> URI -> URI
    -- more pieces at the end of the path, whether it ends with a slash or not
    """  #106 (line in Coconut source)
    if pieces:  #107 (line in Coconut source)
        return _coconut_tail_call_of(uri._replace)(uriPath=(*_directory(uri.uriPath), *pieces))  #107 (line in Coconut source)
    return uri  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendPath)  #102 (line in Coconut source)


def _directory(path: _Path) -> _Path:  #110 (line in Coconut source)
    return path[:-1] if path and not path[-1].text else path  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_directory)  #110 (line in Coconut source)


if TYPE_CHECKING:  #113 (line in Coconut source)
    @_coconut_tco  #113 (line in Coconut source)
    def _without_dots(absolute: bool, path: _Path) -> (_coconut.typing.Tuple[bool, _Path]):  #113 (line in Coconut source)
        """
    A path without . and .., and whether it starts with a slash, which it can after
    going up from its first piece.
    """  #113 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, RText, 'RText', 2)  # type: _coconut_matched_fields  #120 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, RText, 'RText', 2)  # type: _coconut_matched_fields  #121 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, RText, 'RText', 2)  # type: _coconut_matched_fields  #122 (line in Coconut source)
        if _coconut.isinstance(absolute, _coconut.bool) and absolute is True:  #119 (line in Coconut source)
            return _go_up(True, (), path)  #119 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((path,)))  #120 (line in Coconut source)
        _coconut_case_item_2 = path  #120 (line in Coconut source)
        if _coconut.bool():  #120 (line in Coconut source)
            _coconut_case_path_0 = _coconut_sentinel  #120 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #120 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) >= 2  #120 (line in Coconut source)
            _coconut_case_item_3 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #120 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, RText)  #120 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(RText)(_coconut_case_item_3))[0]  #120 (line in Coconut source)
            assert (_coconut_case_item_4 == "." or _coconut_case_item_4 == "..")  #120 (line in Coconut source)
            return _without_dots(False, _coconut_case_path_0[1:])  #120 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((path,)))  #121 (line in Coconut source)
        if (_coconut.isinstance(path, _coconut.abc.Sequence) and not _coconut.isinstance(path, (_coconut.str, _coconut.bytes)) and _coconut.len(path) == 0 or _coconut.isinstance(path, _coconut.abc.Sequence) and not _coconut.isinstance(path, (_coconut.str, _coconut.bytes)) and _coconut.len(path) == 1) and _coconut.bool():  #121 (line in Coconut source)
            return (False, ())  #121 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((path,)))  #122 (line in Coconut source)
        _coconut_case_item_5 = path  #122 (line in Coconut source)
        if _coconut.bool():  #122 (line in Coconut source)
            _coconut_case_path_1 = _coconut_sentinel  #122 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #122 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) >= 2  #122 (line in Coconut source)
            _coconut_case_item_6 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #122 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, RText)  #122 (line in Coconut source)
            _coconut_case_item_7 = _coconut.data_fields_tuple(_coconut.fields_of(RText)(_coconut_case_item_6))[0]  #122 (line in Coconut source)
            assert _coconut_case_item_7 == ""  #122 (line in Coconut source)
            return _go_up(True, (), _coconut_case_path_1[1:])  #122 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((path,)))  #123 (line in Coconut source)
        _coconut_case_item_8 = path  #123 (line in Coconut source)
        if _coconut.bool():  #123 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_8, (_coconut.str, _coconut.bytes))  #123 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) >= 1  #123 (line in Coconut source)
            piece = _coconut_case_item_8[0]  # pyright: ignore[reportGeneralTypeIssues]  #123 (line in Coconut source)
            rest = _coconut.list(_coconut_case_item_8)[1:]  #123 (line in Coconut source)
            return _go_up(False, (piece,), rest)  #123 (line in Coconut source)


        raise _coconut.NotImplementedError  #113 (line in Coconut source)
else:  #113 (line in Coconut source)
    @_coconut_tco  #113 (line in Coconut source)
    @_coconut_match_params('1 absolute, path', {"absolute": 'bool', "path": '_Path', "return": '(_coconut.typing.Tuple[bool, _Path])'})  #113 (line in Coconut source)
    def _without_dots(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #113 (line in Coconut source)
        """
    A path without . and .., and whether it starts with a slash, which it can after
    going up from its first piece.
    """  #113 (line in Coconut source)
        while True:  #113 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #113 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #113 (line in Coconut source)

            _coconut_match_iterators_0 = _coconut_match_iterators()  #113 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #113 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #113 (line in Coconut source)
            if not _coconut_match_check_2:  #119 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #119 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("path" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                    if _coconut_match_args[0] == True:  #119 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("path")  #119 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_12  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_2 = True  #119 (line in Coconut source)
                if _coconut_match_check_2:  #119 (line in Coconut source)
                    path = _coconut_match_set_name_path  #119 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #119 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #119 (line in Coconut source)

                    return _coconut_tail_call_of(_go_up)(True, (), path)  #119 (line in Coconut source)

            if not _coconut_match_check_2:  #120 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #120 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("path" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("path")  #120 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_13) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0)):  #120 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_13  #120 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_temp_13), _coconut_match_temp_13)) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_13) is not _coconut.list else _coconut_match_temp_13  #120 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_14) >= 2:  #120 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_14[0]  #120 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_15, RText if TYPE_CHECKING or _coconut_type(RText) is _coconut_type else _coconut_checkable(RText)):  #120 (line in Coconut source)
                                _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, RText, 'RText', 2)  # type: _coconut_matched_fields  #120 (line in Coconut source)
                                if _coconut_match_temp_16 is not None:  #120 (line in Coconut source)
                                    _coconut_match_temp_17 = _coconut_match_temp_16[0]  #120 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #120 (line in Coconut source)
                                        _coconut_match_check_2 = True  #120 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #120 (line in Coconut source)
                                    _coconut_match_check_2 = None  #120 (line in Coconut source)
                                    _coconut_match_left_out_1 = (_coconut_match_temp_15, RText, 'RText', 2, ())  #120 (line in Coconut source)
                if _coconut_match_check_2:  #120 (line in Coconut source)
                    _coconut_match_check_2 = False  #120 (line in Coconut source)
                    if not _coconut_match_check_2:  #120 (line in Coconut source)
                        if _coconut_match_temp_17 == ".":  #120 (line in Coconut source)
                            _coconut_match_check_2 = True  #120 (line in Coconut source)

                    if not _coconut_match_check_2:  #120 (line in Coconut source)
                        if _coconut_match_temp_17 == "..":  #120 (line in Coconut source)
                            _coconut_match_check_2 = True  #120 (line in Coconut source)

                if _coconut_match_check_2:  #120 (line in Coconut source)
                    path = _coconut_match_set_name_path  #120 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #120 (line in Coconut source)
                        path, = _coconut_match_iterators_0.finish((0,), path)  #120 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types))):  #120 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [RText("." or "..", _), _, *_] as path)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #120 (line in Coconut source)

                    try:  #120 (line in Coconut source)
                        _coconut_tre_check_0 = _without_dots is _coconut_recursive_func_0  #120 (line in Coconut source)
                    except _coconut.NameError:  #120 (line in Coconut source)
                        _coconut_tre_check_0 = False  #120 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #120 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (False, path[1:],), {}  #120 (line in Coconut source)
                        continue  #120 (line in Coconut source)
                    else:  #120 (line in Coconut source)
                        return _coconut_tail_call_of(_without_dots)(False, path[1:])  #120 (line in Coconut source)


            if not _coconut_match_check_2:  #121 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #121 (line in Coconut source)
                if _coconut_match_args_len == 2:  #121 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1]  #121 (line in Coconut source)
                    if not _coconut_match_kwargs:  #121 (line in Coconut source)
                        _coconut_match_check_2 = True  #121 (line in Coconut source)
                _coconut_match_temp_19 = False  #121 (line in Coconut source)
                _coconut_match_temp_20 = False  #121 (line in Coconut source)
                if _coconut_match_check_2:  #121 (line in Coconut source)
                    _coconut_match_check_2 = False  #121 (line in Coconut source)
                    if not _coconut_match_check_2:  #121 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_18, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_18) == 0):  #121 (line in Coconut source)
                            _coconut_match_check_2 = True  #121 (line in Coconut source)
                        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #121 (line in Coconut source)
                            _coconut_match_temp_19 = True  #121 (line in Coconut source)

                    if not _coconut_match_check_2:  #121 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_18  #121 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 1):  #121 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut_match_temp_21[0]  #121 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_22, RText if TYPE_CHECKING or _coconut_type(RText) is _coconut_type else _coconut_checkable(RText)):  #121 (line in Coconut source)
                                _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, RText, 'RText', 2)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                                if _coconut_match_temp_23 is not None:  #121 (line in Coconut source)
                                    _coconut_match_temp_24 = _coconut_match_temp_23[0]  #121 (line in Coconut source)
                                    _coconut_match_check_2 = True  #121 (line in Coconut source)
                        if _coconut_match_check_2:  #121 (line in Coconut source)
                            _coconut_match_check_2 = False  #121 (line in Coconut source)
                            if not _coconut_match_check_2:  #121 (line in Coconut source)
                                if _coconut_match_temp_24 == ".":  #121 (line in Coconut source)
                                    _coconut_match_check_2 = True  #121 (line in Coconut source)

                            if not _coconut_match_check_2:  #121 (line in Coconut source)
                                if _coconut_match_temp_24 == "..":  #121 (line in Coconut source)
                                    _coconut_match_check_2 = True  #121 (line in Coconut source)

                            if not _coconut_match_check_2:  #121 (line in Coconut source)
                                if _coconut_match_temp_24 == "":  #121 (line in Coconut source)
                                    _coconut_match_check_2 = True  #121 (line in Coconut source)

                        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #121 (line in Coconut source)
                            _coconut_match_temp_20 = True  #121 (line in Coconut source)

                if _coconut_match_check_2:  #121 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #121 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #121 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (_coconut_match_temp_19 or _coconut_match_temp_20):  #121 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [] or [RText("." or ".." or "", _)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #121 (line in Coconut source)

                    return (False, ())  #121 (line in Coconut source)

            if not _coconut_match_check_2:  #122 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #122 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("path" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("path")  #122 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_25) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_25, "ndim", 1) != 0)):  #122 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_25  #122 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_temp_25), _coconut_match_temp_25)) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_25) is not _coconut.list else _coconut_match_temp_25  #122 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_26) >= 2:  #122 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut_match_temp_26[0]  #122 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_27, RText if TYPE_CHECKING or _coconut_type(RText) is _coconut_type else _coconut_checkable(RText)):  #122 (line in Coconut source)
                                _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, RText, 'RText', 2)  # type: _coconut_matched_fields  #122 (line in Coconut source)
                                if (_coconut_match_temp_28 is not None) and (_coconut_match_temp_28[0] == ""):  #122 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #122 (line in Coconut source)
                                        _coconut_match_check_2 = True  #122 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #122 (line in Coconut source)
                                    _coconut_match_check_2 = None  #122 (line in Coconut source)
                                    _coconut_match_left_out_1 = (_coconut_match_temp_27, RText, 'RText', 2, ())  #122 (line in Coconut source)
                if _coconut_match_check_2:  #122 (line in Coconut source)
                    path = _coconut_match_set_name_path  #122 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #122 (line in Coconut source)
                        path, = _coconut_match_iterators_0.finish((0,), path)  #122 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types))):  #122 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [RText(=="", _), _, *_] as path)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #122 (line in Coconut source)

                    return _coconut_tail_call_of(_go_up)(True, (), path[1:])  #122 (line in Coconut source)

            if not _coconut_match_check_2:  #123 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #123 (line in Coconut source)
                if _coconut_match_args_len == 2:  #123 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[1]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)):  #123 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[1]), _coconut_match_args[1])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[1]) is not _coconut.list else _coconut_match_args[1]  #123 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_29) >= 1:  #123 (line in Coconut source)
                            _coconut_match_set_name_piece = _coconut_match_temp_29[0]  #123 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_temp_29[1:]  #123 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_30  #123 (line in Coconut source)
                            if not _coconut_match_kwargs:  #123 (line in Coconut source)
                                _coconut_match_check_2 = True  #123 (line in Coconut source)
                if _coconut_match_check_2:  #123 (line in Coconut source)
                    piece = _coconut_match_set_name_piece  #123 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #123 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #123 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #123 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #123 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [piece, *rest])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #123 (line in Coconut source)

                    return _coconut_tail_call_of(_go_up)(False, (piece,), rest)  #123 (line in Coconut source)



            if not _coconut_match_check_2:  #113 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _without_dots', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #113 (line in Coconut source)
            return None  #113 (line in Coconut source)

    _coconut_recursive_func_0 = _without_dots  #113 (line in Coconut source)



if TYPE_CHECKING:  #126 (line in Coconut source)
    @_coconut_tco  #126 (line in Coconut source)
    def _go_up(absolute: bool, done: _Path, path: _Path) -> (_coconut.typing.Tuple[bool, _Path]):  #126 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, RText, 'RText', 2)  # type: _coconut_matched_fields  #129 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, RText, 'RText', 2)  # type: _coconut_matched_fields  #131 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, RText, 'RText', 2)  # type: _coconut_matched_fields  #132 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((path,)))  #128 (line in Coconut source)
        if _coconut.isinstance(path, _coconut.abc.Sequence) and not _coconut.isinstance(path, (_coconut.str, _coconut.bytes)) and _coconut.len(path) == 0:  #128 (line in Coconut source)
            return (absolute, done)  #128 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((path,)))  #129 (line in Coconut source)
        _coconut_case_item_9 = path  #129 (line in Coconut source)
        if _coconut.bool():  #129 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_9, (_coconut.str, _coconut.bytes))  #129 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_9) >= 1  #129 (line in Coconut source)
            _coconut_case_item_10 = _coconut_case_item_9[0]  # pyright: ignore[reportGeneralTypeIssues]  #129 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, RText)  #129 (line in Coconut source)
            _coconut_case_item_11 = _coconut.data_fields_tuple(_coconut.fields_of(RText)(_coconut_case_item_10))[0]  #129 (line in Coconut source)
            assert _coconut_case_item_11 == "."  #129 (line in Coconut source)
            _coconut_case_rest_0 = _coconut.list(_coconut_case_item_9)[1:]  #129 (line in Coconut source)
            return _go_up(absolute, _ended(done, _coconut_case_rest_0), _coconut_case_rest_0)  #130 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((done,)))  #131 (line in Coconut source)
        _coconut_case_item_12 = done  #131 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((path,)))  #131 (line in Coconut source)
        _coconut_case_item_13 = path  #131 (line in Coconut source)
        if _coconut.isinstance(absolute, _coconut.bool) and absolute is False and _coconut.bool():  #131 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_12, (_coconut.str, _coconut.bytes))  #131 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_12) == 1  #131 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_13, (_coconut.str, _coconut.bytes))  #131 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_13) >= 1  #131 (line in Coconut source)
            _coconut_case_item_14 = _coconut_case_item_13[0]  # pyright: ignore[reportGeneralTypeIssues]  #131 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_14, RText)  #131 (line in Coconut source)
            _coconut_case_item_15 = _coconut.data_fields_tuple(_coconut.fields_of(RText)(_coconut_case_item_14))[0]  #131 (line in Coconut source)
            assert _coconut_case_item_15 == ".."  #131 (line in Coconut source)
            _coconut_case_rest_1 = _coconut.list(_coconut_case_item_13)[1:]  #131 (line in Coconut source)
            return _go_up(True, _ended((), _coconut_case_rest_1), _coconut_case_rest_1)  #131 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((path,)))  #132 (line in Coconut source)
        _coconut_case_item_16 = path  #132 (line in Coconut source)
        if _coconut.bool():  #132 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_16, (_coconut.str, _coconut.bytes))  #132 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_16) >= 1  #132 (line in Coconut source)
            _coconut_case_item_17 = _coconut_case_item_16[0]  # pyright: ignore[reportGeneralTypeIssues]  #132 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_17, RText)  #132 (line in Coconut source)
            _coconut_case_item_18 = _coconut.data_fields_tuple(_coconut.fields_of(RText)(_coconut_case_item_17))[0]  #132 (line in Coconut source)
            assert _coconut_case_item_18 == ".."  #132 (line in Coconut source)
            _coconut_case_rest_2 = _coconut.list(_coconut_case_item_16)[1:]  #132 (line in Coconut source)
            return _go_up(absolute, _ended(done[:-1], _coconut_case_rest_2), _coconut_case_rest_2)  #133 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((path,)))  #134 (line in Coconut source)
        _coconut_case_item_19 = path  #134 (line in Coconut source)
        if _coconut.bool():  #134 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_19, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_19, (_coconut.str, _coconut.bytes))  #134 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_19) >= 1  #134 (line in Coconut source)
            piece = _coconut_case_item_19[0]  # pyright: ignore[reportGeneralTypeIssues]  #134 (line in Coconut source)
            _coconut_case_rest_3 = _coconut.list(_coconut_case_item_19)[1:]  #134 (line in Coconut source)
            return _go_up(absolute, (*done, piece), _coconut_case_rest_3)  #134 (line in Coconut source)


        raise _coconut.NotImplementedError  #126 (line in Coconut source)
else:  #126 (line in Coconut source)
    @_coconut_tco  #126 (line in Coconut source)
    @_coconut_match_params('3 absolute, done, path', {"absolute": 'bool', "done": '_Path', "path": '_Path', "return": '(_coconut.typing.Tuple[bool, _Path])'})  #126 (line in Coconut source)
    def _go_up(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #126 (line in Coconut source)

        while True:  #126 (line in Coconut source)
            _coconut_match_check_3 = False  # type: _coconut.bool  #126 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #126 (line in Coconut source)

            _coconut_match_iterators_1 = _coconut_match_iterators()  #126 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #126 (line in Coconut source)
            if not TYPE_CHECKING:  #126 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_sentinel  #126 (line in Coconut source)
            if not _coconut_match_check_3:  #128 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("absolute" not in _coconut_match_kwargs) and ("done" not in _coconut_match_kwargs):  #128 (line in Coconut source)
                    _coconut_match_set_name_absolute = _coconut_match_args[0]  #128 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_args[1]  #128 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[2]  #128 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_32, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_32) == 0):  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_3 = True  #128 (line in Coconut source)
                if _coconut_match_check_3:  #128 (line in Coconut source)
                    absolute = _coconut_match_set_name_absolute  #128 (line in Coconut source)
                    done = _coconut_match_set_name_done  #128 (line in Coconut source)
                    if _coconut_match_iterators_1 and not TYPE_CHECKING:  #128 (line in Coconut source)
                        _coconut_match_iterators_1.clear()  #128 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types)):  #128 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(absolute, done, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #128 (line in Coconut source)

                    return (absolute, done)  #128 (line in Coconut source)

            if not _coconut_match_check_3:  #129 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("absolute" not in _coconut_match_kwargs) and ("done" not in _coconut_match_kwargs):  #129 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[2]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[2], "ndim", 1) != 0)):  #129 (line in Coconut source)
                        _coconut_match_set_name_absolute = _coconut_match_args[0]  #129 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_args[1]  #129 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut.list(_coconut_match_iterators_1.take(_coconut.iter(_coconut_match_args[2]), _coconut_match_args[2])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[2]) is not _coconut.list else _coconut_match_args[2]  #129 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_33) >= 1:  #129 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut_match_temp_33[0]  #129 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_34, RText if TYPE_CHECKING or _coconut_type(RText) is _coconut_type else _coconut_checkable(RText)):  #129 (line in Coconut source)
                                _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_34, RText, 'RText', 2)  # type: _coconut_matched_fields  #129 (line in Coconut source)
                                _coconut_match_temp_35 = _coconut_match_temp_33[1:]  #129 (line in Coconut source)
                                if (_coconut_match_temp_31 is not None) and (_coconut_match_temp_31[0] == "."):  #129 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_35  #129 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #129 (line in Coconut source)
                                        _coconut_match_check_3 = True  #129 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #129 (line in Coconut source)
                                    _coconut_match_check_3 = None  #129 (line in Coconut source)
                                    _coconut_match_left_out_2 = (_coconut_match_temp_34, RText, 'RText', 2, ())  #129 (line in Coconut source)
                if _coconut_match_check_3:  #129 (line in Coconut source)
                    absolute = _coconut_match_set_name_absolute  #129 (line in Coconut source)
                    done = _coconut_match_set_name_done  #129 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #129 (line in Coconut source)
                    if _coconut_match_iterators_1 and not TYPE_CHECKING:  #129 (line in Coconut source)
                        _coconut_match_iterators_1.clear()  #129 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[2], _coconut.str_like_types))):  #129 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(absolute, done, [RText(".", _), *rest])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #129 (line in Coconut source)

                    try:  #130 (line in Coconut source)
                        _coconut_tre_check_0 = _go_up is _coconut_recursive_func_1  #130 (line in Coconut source)
                    except _coconut.NameError:  #130 (line in Coconut source)
                        _coconut_tre_check_0 = False  #130 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #130 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (absolute, _ended(done, rest), rest,), {}  #130 (line in Coconut source)
                        continue  #130 (line in Coconut source)
                    else:  #130 (line in Coconut source)
                        return _coconut_tail_call_of(_go_up)(absolute, _ended(done, rest), rest)  #130 (line in Coconut source)


            if not _coconut_match_check_3:  #131 (line in Coconut source)
                if _coconut_match_args_len == 3:  #131 (line in Coconut source)
                    if (_coconut_match_args[0] == False) and ((not TYPE_CHECKING and _coconut_type(_coconut_match_args[2]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[2], "ndim", 1) != 0))):  #131 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_args[1]  #131 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut.list(_coconut_match_iterators_1.take(_coconut.iter(_coconut_match_args[2]), _coconut_match_args[2])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[2]) is not _coconut.list else _coconut_match_args[2]  #131 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list) or _coconut.isinstance(_coconut_match_temp_36, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_36, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_36) == 1) and (_coconut.len(_coconut_match_temp_37) >= 1):  #131 (line in Coconut source)
                            _coconut_match_temp_38 = _coconut_match_temp_37[0]  #131 (line in Coconut source)
                            if (not TYPE_CHECKING and _coconut_match_temp_31 is _coconut_match_temp_38 or _coconut.isinstance(_coconut_match_temp_38, RText if TYPE_CHECKING or _coconut_type(RText) is _coconut_type else _coconut_checkable(RText))):  #131 (line in Coconut source)
                                _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, RText, 'RText', 2) if TYPE_CHECKING or _coconut_match_temp_31 is not _coconut_match_temp_38 else _coconut_match_temp_38  # type: _coconut_matched_fields  #131 (line in Coconut source)
                                _coconut_match_temp_40 = _coconut_match_temp_37[1:]  #131 (line in Coconut source)
                                if (_coconut_match_temp_39 is not None) and (_coconut_match_temp_39[0] == ".."):  #131 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_40  #131 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #131 (line in Coconut source)
                                        _coconut_match_check_3 = True  #131 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #131 (line in Coconut source)
                                    _coconut_match_check_3 = None  #131 (line in Coconut source)
                                    _coconut_match_left_out_2 = (_coconut_match_temp_38, RText, 'RText', 2, ())  #131 (line in Coconut source)
                if _coconut_match_check_3:  #131 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #131 (line in Coconut source)
                    if _coconut_match_iterators_1 and not TYPE_CHECKING:  #131 (line in Coconut source)
                        _coconut_match_iterators_1.clear()  #131 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_36, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[2], _coconut.str_like_types))):  #131 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==False, [_], [RText("..", _), *rest])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #131 (line in Coconut source)

                    try:  #131 (line in Coconut source)
                        _coconut_tre_check_0 = _go_up is _coconut_recursive_func_1  #131 (line in Coconut source)
                    except _coconut.NameError:  #131 (line in Coconut source)
                        _coconut_tre_check_0 = False  #131 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #131 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (True, _ended((), rest), rest,), {}  #131 (line in Coconut source)
                        continue  #131 (line in Coconut source)
                    else:  #131 (line in Coconut source)
                        return _coconut_tail_call_of(_go_up)(True, _ended((), rest), rest)  #131 (line in Coconut source)


            if not _coconut_match_check_3:  #132 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("absolute" not in _coconut_match_kwargs) and ("done" not in _coconut_match_kwargs):  #132 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[2]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[2], "ndim", 1) != 0)):  #132 (line in Coconut source)
                        _coconut_match_set_name_absolute = _coconut_match_args[0]  #132 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_args[1]  #132 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut.list(_coconut_match_iterators_1.take(_coconut.iter(_coconut_match_args[2]), _coconut_match_args[2])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[2]) is not _coconut.list else _coconut_match_args[2]  #132 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_41) >= 1:  #132 (line in Coconut source)
                            _coconut_match_temp_42 = _coconut_match_temp_41[0]  #132 (line in Coconut source)
                            if (not TYPE_CHECKING and _coconut_match_temp_31 is _coconut_match_temp_42 or _coconut.isinstance(_coconut_match_temp_42, RText if TYPE_CHECKING or _coconut_type(RText) is _coconut_type else _coconut_checkable(RText))):  #132 (line in Coconut source)
                                _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_42, RText, 'RText', 2) if TYPE_CHECKING or _coconut_match_temp_31 is not _coconut_match_temp_42 else _coconut_match_temp_42  # type: _coconut_matched_fields  #132 (line in Coconut source)
                                _coconut_match_temp_44 = _coconut_match_temp_41[1:]  #132 (line in Coconut source)
                                if (_coconut_match_temp_43 is not None) and (_coconut_match_temp_43[0] == ".."):  #132 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_44  #132 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #132 (line in Coconut source)
                                        _coconut_match_check_3 = True  #132 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_43 is None:  #132 (line in Coconut source)
                                    _coconut_match_check_3 = None  #132 (line in Coconut source)
                                    _coconut_match_left_out_2 = (_coconut_match_temp_42, RText, 'RText', 2, ())  #132 (line in Coconut source)
                if _coconut_match_check_3:  #132 (line in Coconut source)
                    absolute = _coconut_match_set_name_absolute  #132 (line in Coconut source)
                    done = _coconut_match_set_name_done  #132 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #132 (line in Coconut source)
                    if _coconut_match_iterators_1 and not TYPE_CHECKING:  #132 (line in Coconut source)
                        _coconut_match_iterators_1.clear()  #132 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[2], _coconut.str_like_types))):  #132 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(absolute, done, [RText("..", _), *rest])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #132 (line in Coconut source)

                    try:  #133 (line in Coconut source)
                        _coconut_tre_check_0 = _go_up is _coconut_recursive_func_1  #133 (line in Coconut source)
                    except _coconut.NameError:  #133 (line in Coconut source)
                        _coconut_tre_check_0 = False  #133 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #133 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (absolute, _ended(done[:-1], rest), rest,), {}  #133 (line in Coconut source)
                        continue  #133 (line in Coconut source)
                    else:  #133 (line in Coconut source)
                        return _coconut_tail_call_of(_go_up)(absolute, _ended(done[:-1], rest), rest)  #133 (line in Coconut source)


            if not _coconut_match_check_3:  #134 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("absolute" not in _coconut_match_kwargs) and ("done" not in _coconut_match_kwargs):  #134 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[2]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[2], "ndim", 1) != 0)):  #134 (line in Coconut source)
                        _coconut_match_set_name_absolute = _coconut_match_args[0]  #134 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_args[1]  #134 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut.list(_coconut_match_iterators_1.take(_coconut.iter(_coconut_match_args[2]), _coconut_match_args[2])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[2]) is not _coconut.list else _coconut_match_args[2]  #134 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_45) >= 1:  #134 (line in Coconut source)
                            _coconut_match_set_name_piece = _coconut_match_temp_45[0]  #134 (line in Coconut source)
                            _coconut_match_temp_46 = _coconut_match_temp_45[1:]  #134 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_46  #134 (line in Coconut source)
                            if not _coconut_match_kwargs:  #134 (line in Coconut source)
                                _coconut_match_check_3 = True  #134 (line in Coconut source)
                if _coconut_match_check_3:  #134 (line in Coconut source)
                    absolute = _coconut_match_set_name_absolute  #134 (line in Coconut source)
                    done = _coconut_match_set_name_done  #134 (line in Coconut source)
                    piece = _coconut_match_set_name_piece  #134 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #134 (line in Coconut source)
                    if _coconut_match_iterators_1 and not TYPE_CHECKING:  #134 (line in Coconut source)
                        _coconut_match_iterators_1.clear()  #134 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[2], _coconut.str_like_types))):  #134 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(absolute, done, [piece, *rest])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #134 (line in Coconut source)

                    try:  #134 (line in Coconut source)
                        _coconut_tre_check_0 = _go_up is _coconut_recursive_func_1  #134 (line in Coconut source)
                    except _coconut.NameError:  #134 (line in Coconut source)
                        _coconut_tre_check_0 = False  #134 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #134 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (absolute, (*done, piece), rest,), {}  #134 (line in Coconut source)
                        continue  #134 (line in Coconut source)
                    else:  #134 (line in Coconut source)
                        return _coconut_tail_call_of(_go_up)(absolute, (*done, piece), rest)  #134 (line in Coconut source)




            if not _coconut_match_check_3:  #126 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _go_up', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #126 (line in Coconut source)
            return None  #126 (line in Coconut source)

    _coconut_recursive_func_1 = _go_up  #126 (line in Coconut source)



def _ended(done: _Path, rest: _Path) -> _Path:  #137 (line in Coconut source)
    # (a path that ends with a directory ends with a slash)
    return done if rest else (*done, _EMPTY)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ended)  #137 (line in Coconut source)


__all__ = [  #142 (line in Coconut source)
    "AnyQueryParam",  #143 (line in Coconut source)
    "appendPath",  #144 (line in Coconut source)
    "Authority",  #145 (line in Coconut source)
    "emptyURI",  #146 (line in Coconut source)
    "Fragment",  #147 (line in Coconut source)
    "Host",  #148 (line in Coconut source)
    "isPathAbsolute",  #149 (line in Coconut source)
    "makeAbsolute",  #150 (line in Coconut source)
    "mkFragment",  #151 (line in Coconut source)
    "mkHost",  #152 (line in Coconut source)
    "mkPassword",  #153 (line in Coconut source)
    "mkPathPiece",  #154 (line in Coconut source)
    "mkQueryKey",  #155 (line in Coconut source)
    "mkQueryValue",  #156 (line in Coconut source)
    "mkScheme",  #157 (line in Coconut source)
    "mkURI",  #158 (line in Coconut source)
    "mkURIBs",  #159 (line in Coconut source)
    "mkUsername",  #160 (line in Coconut source)
    "ParseException",  #161 (line in Coconut source)
    "ParseExceptionBs",  #162 (line in Coconut source)
    "parser",  #163 (line in Coconut source)
    "parserBs",  #164 (line in Coconut source)
    "Password",  #165 (line in Coconut source)
    "PathPiece",  #166 (line in Coconut source)
    "QueryFlag",  #167 (line in Coconut source)
    "QueryKey",  #168 (line in Coconut source)
    "QueryParam",  #169 (line in Coconut source)
    "QueryValue",  #170 (line in Coconut source)
    "relativeTo",  #171 (line in Coconut source)
    "render",  #172 (line in Coconut source)
    "render_",  #173 (line in Coconut source)
    "renderBs",  #174 (line in Coconut source)
    "renderBs_",  #175 (line in Coconut source)
    "renderStr",  #176 (line in Coconut source)
    "renderStr_",  #177 (line in Coconut source)
    "RText",  #178 (line in Coconut source)
    "RTextException",  #179 (line in Coconut source)
    "RTextLabel",  #180 (line in Coconut source)
    "rtextSpelling",  #181 (line in Coconut source)
    "Scheme",  #182 (line in Coconut source)
    "unRText",  #183 (line in Coconut source)
    "URI",  #184 (line in Coconut source)
    "UserInfo",  #185 (line in Coconut source)
    "Username"]  #186 (line in Coconut source)
