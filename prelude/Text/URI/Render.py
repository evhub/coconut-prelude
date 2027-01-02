#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x705a9a67

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Text/URI/Render.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Text.URI.Render: URIs as text."""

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



from prelude.base.show import ShowS  #3 (line in Coconut source)
from prelude.base.show import showString  #3 (line in Coconut source)
from prelude.base.types import Either  #4 (line in Coconut source)
from prelude.base.types import Left  #4 (line in Coconut source)
from prelude.base.types import maybe  #4 (line in Coconut source)
from prelude.base.types import Right  #4 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder as _ByteBuilder  #5 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #5 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder import Builder as _TextBuilder  #6 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder import fromText  #6 (line in Coconut source)
from prelude.Text.URI.Types import AnyQueryParam  #7 (line in Coconut source)
from prelude.Text.URI.Types import Authority  #7 (line in Coconut source)
from prelude.Text.URI.Types import encodedPath  #7 (line in Coconut source)
from prelude.Text.URI.Types import QueryFlag  #7 (line in Coconut source)
from prelude.Text.URI.Types import QueryParam  #7 (line in Coconut source)
from prelude.Text.URI.Types import RText  #7 (line in Coconut source)
from prelude.Text.URI.Types import URI  #7 (line in Coconut source)
from prelude.Text.URI.Types import UserInfo  #7 (line in Coconut source)


def render(uri: URI) -> str:  #12 (line in Coconut source)
    """
    render :: URI -> Text
    -- with everything spelled as it was where it's from
    """  #16 (line in Coconut source)
    return "".join([  #17 (line in Coconut source)
        *(scheme.spelling + ":" for scheme in uri.uriScheme),  #18 (line in Coconut source)
        _authority(uri.uriAuthority),  #19 (line in Coconut source)
        _first_slash(uri),  #20 (line in Coconut source)
        "/".join([piece.spelling for piece in encodedPath(uri)]),  #21 (line in Coconut source)
        "?" + "&".join(map(_param, uri.uriQuery)) if uri.uriQuery else "",  #22 (line in Coconut source)
        *("#" + fragment.spelling for fragment in uri.uriFragment)])  #23 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(render)  #12 (line in Coconut source)


if TYPE_CHECKING:  #27 (line in Coconut source)
    def _authority(authority: Either[bool, Authority]) -> str:  #27 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #27 (line in Coconut source)
            if _coconut.isinstance(authority, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #27 (line in Coconut source)
                pass  #27 (line in Coconut source)
            elif _coconut.isinstance(authority, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #27 (line in Coconut source)
                _coconut.match_unhandled(authority)  #27 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(authority))[0]  #27 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Authority, 3)[0] or Authority):  #27 (line in Coconut source)
                    pass  #27 (line in Coconut source)
                else:  #27 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #27 (line in Coconut source)
            else:  #27 (line in Coconut source)
                _coconut.match_must_be_total(authority)  #27 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #29 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #30 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Authority, 'Authority', 3)  # type: _coconut_matched_fields  #30 (line in Coconut source)
        if _coconut.isinstance(authority, Left):  #29 (line in Coconut source)
            return ""  #29 (line in Coconut source)
        if _coconut.isinstance(authority, Right) and _coconut.bool():  #30 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(authority))[0]  #30 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Authority)  #30 (line in Coconut source)
            user = _coconut.data_fields_tuple(_coconut.fields_of(Authority)(_coconut_case_item_0))[0]  #30 (line in Coconut source)
            host = _coconut.data_fields_tuple(_coconut.fields_of(Authority)(_coconut_case_item_0))[1]  #30 (line in Coconut source)
            port = _coconut.data_fields_tuple(_coconut.fields_of(Authority)(_coconut_case_item_0))[2]  #30 (line in Coconut source)
            return "".join([  #30 (line in Coconut source)
                "//", maybe("", _user, user), host.spelling, *(f":{number}" for number in port)])  #31 (line in Coconut source)


        raise _coconut.NotImplementedError  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    @_coconut_match_params('1 authority', {"authority": 'Either[bool, Authority]', "return": 'str'})  #27 (line in Coconut source)
    def _authority(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #27 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #27 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #27 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #27 (line in Coconut source)
        if not _coconut_match_check_0:  #29 (line in Coconut source)
            if _coconut_match_args_len == 1:  #29 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #29 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #29 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #29 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #29 (line in Coconut source)
                        if not _coconut_match_kwargs:  #29 (line in Coconut source)
                            _coconut_match_check_0 = True  #29 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #29 (line in Coconut source)
                        _coconut_match_check_0 = None  #29 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Left, 'Left', 1, ())  #29 (line in Coconut source)
            if _coconut_match_check_0:  #29 (line in Coconut source)

                return ""  #29 (line in Coconut source)

        if not _coconut_match_check_0:  #30 (line in Coconut source)
            if _coconut_match_args_len == 1:  #30 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #30 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #30 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #30 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #30 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3[0]  #30 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_4, Authority if TYPE_CHECKING or _coconut_type(Authority) is _coconut_type else _coconut_checkable(Authority)):  #30 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Authority, 'Authority', 3)  # type: _coconut_matched_fields  #30 (line in Coconut source)
                            if _coconut_match_temp_5 is not None:  #30 (line in Coconut source)
                                _coconut_match_set_name_user = _coconut_match_temp_5[0]  #30 (line in Coconut source)
                                _coconut_match_set_name_host = _coconut_match_temp_5[1]  #30 (line in Coconut source)
                                _coconut_match_set_name_port = _coconut_match_temp_5[2]  #30 (line in Coconut source)
                                if not _coconut_match_kwargs:  #30 (line in Coconut source)
                                    _coconut_match_check_0 = True  #30 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #30 (line in Coconut source)
                                _coconut_match_check_0 = None  #30 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_4, Authority, 'Authority', 3, ())  #30 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #30 (line in Coconut source)
                        _coconut_match_check_0 = None  #30 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Right, 'Right', 1, ())  #30 (line in Coconut source)
            if _coconut_match_check_0:  #30 (line in Coconut source)
                user = _coconut_match_set_name_user  #30 (line in Coconut source)
                host = _coconut_match_set_name_host  #30 (line in Coconut source)
                port = _coconut_match_set_name_port  #30 (line in Coconut source)

                return "".join([  #30 (line in Coconut source)
                    "//", maybe("", _user, user), host.spelling, *(f":{number}" for number in port)])  #31 (line in Coconut source)



        if not _coconut_match_check_0:  #27 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _authority', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #27 (line in Coconut source)




def _user(user: UserInfo) -> str:  #35 (line in Coconut source)
    return "".join([  #35 (line in Coconut source)
        user.uiUsername.spelling, *(":" + x.spelling for x in user.uiPassword), "@"])  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_user)  #35 (line in Coconut source)


def _first_slash(uri: URI) -> str:  #40 (line in Coconut source)
    """
    What's before the first piece of the path. An empty one without an authority would
    look like an authority, so there's a dot before it, which doesn't mean anything.
    """  #44 (line in Coconut source)
    _coconut_case_match_to_0 = (uri.uriAuthority, uri.uriPath)  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_sentinel  #46 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #46 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #46 (line in Coconut source)
        if TYPE_CHECKING:  #46 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #46 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #46 (line in Coconut source)
            _coconut_match_set_name_path = _coconut.unmatched  #46 (line in Coconut source)
            path = _coconut.unmatched  #46 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #46 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_case_match_to_0[0]  #46 (line in Coconut source)
            _coconut_match_set_name_path = _coconut_case_match_to_0[1]  #46 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_7, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #46 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Right, 'Right', 1)  # type: _coconut_matched_fields  #46 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #46 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #46 (line in Coconut source)
        if _coconut_case_match_check_0:  #46 (line in Coconut source)
            path = _coconut_match_set_name_path  #46 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #46 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Right(_), path)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #46 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #46 (line in Coconut source)
        return "/" if path else ""  #46 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #47 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #47 (line in Coconut source)
            if TYPE_CHECKING:  #47 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #47 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_0[0], _coconut.unhandled_data_type(Right, 1)[0] or Right)  #47 (line in Coconut source)
                _coconut_case_match_to_0 = (_coconut_case_match_to_0[0], _coconut_case_match_to_0[1])  #47 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #47 (line in Coconut source)
                _coconut_match_set_name_absolute = _coconut.unmatched  #47 (line in Coconut source)
                absolute = _coconut.unmatched  #47 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #47 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_case_match_to_0[0]  #47 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_case_match_to_0[1]  #47 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_9, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))) and ((not TYPE_CHECKING and _coconut_type(_coconut_match_temp_10) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))):  #47 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_9, Left, 'Left', 1)  # type: _coconut_matched_fields  #47 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut.list(_coconut_match_temp_10) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_10) is not _coconut.list else _coconut_match_temp_10  #47 (line in Coconut source)
                    if (_coconut_match_temp_6 is not None) and (_coconut.len(_coconut_match_temp_11) >= 2):  #47 (line in Coconut source)
                        _coconut_match_set_name_absolute = _coconut_match_temp_6[0]  #47 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_11[0]  #47 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_12, RText if TYPE_CHECKING or _coconut_type(RText) is _coconut_type else _coconut_checkable(RText)):  #47 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, RText, 'RText', 2)  # type: _coconut_matched_fields  #47 (line in Coconut source)
                            if (_coconut_match_temp_13 is not None) and (_coconut_match_temp_13[0] == ""):  #47 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #47 (line in Coconut source)
            if _coconut_case_match_check_0:  #47 (line in Coconut source)
                absolute = _coconut_match_set_name_absolute  #47 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types))):  #47 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Left(absolute), [RText(=="", _), _, *_])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #47 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #47 (line in Coconut source)
            return "/./" if absolute else "./"  #47 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #48 (line in Coconut source)
        if TYPE_CHECKING:  #48 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #48 (line in Coconut source)
            assert not _coconut.isinstance(_coconut_case_match_to_0[0], _coconut.unhandled_data_type(Right, 1)[0] or Right)  #48 (line in Coconut source)
            _coconut_case_match_to_0 = (_coconut_case_match_to_0[0], _coconut_case_match_to_0[1])  #48 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #48 (line in Coconut source)
            _coconut_match_set_name_absolute = _coconut.unmatched  #48 (line in Coconut source)
            absolute = _coconut.unmatched  #48 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #48 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_case_match_to_0[0]  #48 (line in Coconut source)
            if (not TYPE_CHECKING and _coconut_match_temp_6 is _coconut_match_temp_14 or _coconut.isinstance(_coconut_match_temp_14, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #48 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_6 is not _coconut_match_temp_14 else _coconut_match_temp_14  # type: _coconut_matched_fields  #48 (line in Coconut source)
                if _coconut_match_temp_15 is not None:  #48 (line in Coconut source)
                    _coconut_match_set_name_absolute = _coconut_match_temp_15[0]  #48 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #48 (line in Coconut source)
        if _coconut_case_match_check_0:  #48 (line in Coconut source)
            absolute = _coconut_match_set_name_absolute  #48 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #48 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Left(absolute), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #48 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #48 (line in Coconut source)
            return "/" if absolute else ""  #48 (line in Coconut source)


    raise _coconut_MatchError('return match (uri.uriAuthority, uri.uriPath):', _coconut_case_match_to_0)  #45 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_slash)  #40 (line in Coconut source)


if TYPE_CHECKING:  #51 (line in Coconut source)
    def _param(param: AnyQueryParam) -> str:  #51 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #51 (line in Coconut source)
            if _coconut.isinstance(param, _coconut.unhandled_data_type(QueryFlag, 1)[0] or QueryFlag) or _coconut.isinstance(param, _coconut.unhandled_data_type(QueryParam, 2)[0] or QueryParam):  #51 (line in Coconut source)
                pass  #51 (line in Coconut source)
            else:  #51 (line in Coconut source)
                _coconut.match_must_be_total(param)  #51 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, QueryFlag, 'QueryFlag', 1)  # type: _coconut_matched_fields  #53 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, QueryParam, 'QueryParam', 2)  # type: _coconut_matched_fields  #54 (line in Coconut source)
        if _coconut.isinstance(param, QueryFlag):  #53 (line in Coconut source)
            _coconut_case_key_0 = _coconut.data_fields_tuple(_coconut.fields_of(QueryFlag)(param))[0]  #53 (line in Coconut source)
            return _coconut_case_key_0.spelling  #53 (line in Coconut source)
        if _coconut.isinstance(param, QueryParam):  #54 (line in Coconut source)
            _coconut_case_key_1 = _coconut.data_fields_tuple(_coconut.fields_of(QueryParam)(param))[0]  #54 (line in Coconut source)
            value = _coconut.data_fields_tuple(_coconut.fields_of(QueryParam)(param))[1]  #54 (line in Coconut source)
            return f"{_coconut_case_key_1.spelling}={value.spelling}"  #54 (line in Coconut source)


        raise _coconut.NotImplementedError  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    @_coconut_match_params('1 param', {"param": 'AnyQueryParam', "return": 'str'})  #51 (line in Coconut source)
    def _param(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #51 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
        if not _coconut_match_check_1:  #53 (line in Coconut source)
            if _coconut_match_args_len == 1:  #53 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #53 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, QueryFlag if TYPE_CHECKING or _coconut_type(QueryFlag) is _coconut_type else _coconut_checkable(QueryFlag)):  #53 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, QueryFlag, 'QueryFlag', 1)  # type: _coconut_matched_fields  #53 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #53 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_17[0]  #53 (line in Coconut source)
                        if not _coconut_match_kwargs:  #53 (line in Coconut source)
                            _coconut_match_check_1 = True  #53 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #53 (line in Coconut source)
                        _coconut_match_check_1 = None  #53 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_16, QueryFlag, 'QueryFlag', 1, ())  #53 (line in Coconut source)
            if _coconut_match_check_1:  #53 (line in Coconut source)
                key = _coconut_match_set_name_key  #53 (line in Coconut source)

                return key.spelling  #53 (line in Coconut source)

        if not _coconut_match_check_1:  #54 (line in Coconut source)
            if _coconut_match_args_len == 1:  #54 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #54 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, QueryParam if TYPE_CHECKING or _coconut_type(QueryParam) is _coconut_type else _coconut_checkable(QueryParam)):  #54 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, QueryParam, 'QueryParam', 2)  # type: _coconut_matched_fields  #54 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #54 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_19[0]  #54 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_19[1]  #54 (line in Coconut source)
                        if not _coconut_match_kwargs:  #54 (line in Coconut source)
                            _coconut_match_check_1 = True  #54 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #54 (line in Coconut source)
                        _coconut_match_check_1 = None  #54 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_18, QueryParam, 'QueryParam', 2, ())  #54 (line in Coconut source)
            if _coconut_match_check_1:  #54 (line in Coconut source)
                key = _coconut_match_set_name_key  #54 (line in Coconut source)
                value = _coconut_match_set_name_value  #54 (line in Coconut source)

                return f"{key.spelling}={value.spelling}"  #54 (line in Coconut source)



        if not _coconut_match_check_1:  #51 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _param', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #51 (line in Coconut source)




@_coconut_tco  #57 (line in Coconut source)
def renderBs(uri: URI) -> bytes:  #57 (line in Coconut source)
    """renderBs :: URI -> ByteString"""  #58 (line in Coconut source)
    return _coconut_tail_call_of(render(uri).encode)("utf-8")  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderBs)  #57 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def renderStr(uri: URI) -> str:  #62 (line in Coconut source)
    """renderStr :: URI -> String"""  #63 (line in Coconut source)
    return _coconut_tail_call_of(render)(uri)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderStr)  #62 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def render_(uri: URI) -> _TextBuilder:  #67 (line in Coconut source)
    """render' :: URI -> Text.Builder"""  #68 (line in Coconut source)
    return _coconut_tail_call_of(fromText)(render(uri))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(render_)  #67 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def renderBs_(uri: URI) -> _ByteBuilder:  #72 (line in Coconut source)
    """renderBs' :: URI -> ByteString.Builder"""  #73 (line in Coconut source)
    return _coconut_tail_call_of(byteString)(renderBs(uri))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderBs_)  #72 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def renderStr_(uri: URI) -> ShowS:  #77 (line in Coconut source)
    """renderStr' :: URI -> ShowS"""  #78 (line in Coconut source)
    return _coconut_tail_call_of(showString)(render(uri))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderStr_)  #77 (line in Coconut source)


__all__ = [  #82 (line in Coconut source)
    "render",  #83 (line in Coconut source)
    "render_",  #84 (line in Coconut source)
    "renderBs",  #85 (line in Coconut source)
    "renderBs_",  #86 (line in Coconut source)
    "renderStr",  #87 (line in Coconut source)
    "renderStr_"]  #88 (line in Coconut source)
