#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7dea489b

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Text/URI/Lens.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Text.URI.Lens: lenses for the parts of URIs."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



from prelude.base.types import Just  #3 (line in Coconut source)
from prelude.base.types import nothing  #3 (line in Coconut source)
from prelude.Control.Lens.Getter import to  #4 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #5 (line in Coconut source)
from prelude.Control.Lens.Prism import prism_  #6 (line in Coconut source)
from prelude.Control.Lens.Traversal import traversed  #7 (line in Coconut source)
from prelude.Control.Lens.Type import Getter  #8 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #8 (line in Coconut source)
from prelude.Control.Lens.Type import Prism  #8 (line in Coconut source)
from prelude.Control.Lens.Type import Traversal  #8 (line in Coconut source)
from prelude.Text.URI import Types as _Types  #9 (line in Coconut source)
from prelude.Text.URI.Types import QueryFlag  #10 (line in Coconut source)
from prelude.Text.URI.Types import QueryKey  #10 (line in Coconut source)
from prelude.Text.URI.Types import QueryParam  #10 (line in Coconut source)
from prelude.Text.URI.Types import RText  #10 (line in Coconut source)


#: uriScheme :: Lens' URI (Maybe (RText 'Scheme))
uriScheme: Lens = field("uriScheme")  #14 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #14 (line in Coconut source)
#: uriAuthority :: Lens' URI (Either Bool Authority)
uriAuthority: Lens = field("uriAuthority")  #16 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #16 (line in Coconut source)
#: uriPath :: Lens' URI [RText 'PathPiece]
uriPath: Lens = field("uriPath")  #18 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #18 (line in Coconut source)
#: uriQuery :: Lens' URI [QueryParam]
uriQuery: Lens = field("uriQuery")  #20 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #20 (line in Coconut source)
#: uriFragment :: Lens' URI (Maybe (RText 'Fragment))
uriFragment: Lens = field("uriFragment")  #22 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #22 (line in Coconut source)
#: isPathAbsolute :: Getter URI Bool
isPathAbsolute: Getter = to(_Types.isPathAbsolute)  #24 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #24 (line in Coconut source)

#: authUserInfo :: Lens' Authority (Maybe UserInfo)
authUserInfo: Lens = field("authUserInfo")  #27 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #27 (line in Coconut source)
#: authHost :: Lens' Authority (RText 'Host)
authHost: Lens = field("authHost")  #29 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #29 (line in Coconut source)
#: authPort :: Lens' Authority (Maybe Word)
authPort: Lens = field("authPort")  #31 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #31 (line in Coconut source)

#: uiUsername :: Lens' UserInfo (RText 'Username)
uiUsername: Lens = field("uiUsername")  #34 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #34 (line in Coconut source)
#: uiPassword :: Lens' UserInfo (Maybe (RText 'Password))
uiPassword: Lens = field("uiPassword")  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)

#: _QueryFlag :: Prism' QueryParam (RText 'QueryKey)
_QueryFlag: Prism = prism_(  #39 (line in Coconut source)
    QueryFlag, lambda x: Just(x.key) if (isinstance)(x, QueryFlag) else nothing)  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)
#: _QueryParam :: Prism' QueryParam (RText 'QueryKey, RText 'QueryValue)
_QueryParam: Prism = prism_(  #43 (line in Coconut source)
    lambda pair: QueryParam(*pair),  #44 (line in Coconut source)
    lambda x: Just((x.key, x.value)) if (isinstance)(x, QueryParam) else nothing)  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def queryFlag(key: RText[QueryKey]) -> Getter:  #49 (line in Coconut source)
    """
    queryFlag :: RText 'QueryKey -> Getter [QueryParam] Bool
    -- whether the query has a key without a value
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(to)(lambda params: QueryFlag(key) in params)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(queryFlag)  #49 (line in Coconut source)


def queryParam(key: RText[QueryKey]) -> Traversal:  #57 (line in Coconut source)
    """
    queryParam :: RText 'QueryKey -> Traversal' [QueryParam] (RText 'QueryValue)
    -- the values of a key

        uri ^? uriQuery .. queryParam(QQ.queryKey("page")) .. unRText
    """  #63 (line in Coconut source)
    return _coconut_forward_compose(prism_(  #64 (line in Coconut source)
        lambda value: QueryParam(key, value),  #65 (line in Coconut source)
        lambda x: (  #66 (line in Coconut source)
            Just(x.value) if (isinstance)(x, QueryParam) and x.key == key else nothing)), traversed)  #67 (line in Coconut source)


#: unRText :: Getter (RText l) Text
if not TYPE_CHECKING: _coconut_lazy_annotate_def(queryParam)  #57 (line in Coconut source)


unRText: Getter = to(_Types.unRText)  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)
#: rtextSpelling :: Getter (RText l) Text
rtextSpelling: Getter = to(_Types.rtextSpelling)  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)


__all__ = [  #78 (line in Coconut source)
    "authHost",  #79 (line in Coconut source)
    "authPort",  #80 (line in Coconut source)
    "authUserInfo",  #81 (line in Coconut source)
    "isPathAbsolute",  #82 (line in Coconut source)
    "queryFlag",  #83 (line in Coconut source)
    "queryParam",  #84 (line in Coconut source)
    "rtextSpelling",  #85 (line in Coconut source)
    "uiPassword",  #86 (line in Coconut source)
    "uiUsername",  #87 (line in Coconut source)
    "unRText",  #88 (line in Coconut source)
    "uriAuthority",  #89 (line in Coconut source)
    "uriFragment",  #90 (line in Coconut source)
    "uriPath",  #91 (line in Coconut source)
    "uriQuery",  #92 (line in Coconut source)
    "uriScheme"]  #93 (line in Coconut source)
