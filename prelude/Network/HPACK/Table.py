#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8b6fd805

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Network/HPACK/Table.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HPACK.Table: the fields that can be written as numbers: the static
table, and the dynamic one, which each side of a connection keeps the same by
adding what it sends or receives.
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Data.IORef import IORef  #12 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #12 (line in Coconut source)
from prelude.Data.IORef import newIORef  #12 (line in Coconut source)
from prelude.Data.IORef import readIORef  #12 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #12 (line in Coconut source)
from prelude.Network.HPACK.Types import IndexOverrun  #13 (line in Coconut source)
from prelude.Network.HPACK.Types import Index  #13 (line in Coconut source)
from prelude.Network.HPACK.Types import Size  #13 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import Token  #14 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import toToken  #14 (line in Coconut source)


#: (a name, a value, and the name's token)
if TYPE_CHECKING:  #18 (line in Coconut source)
    Entry = _coconut.TypeAliasType("Entry", '(_coconut.typing.Tuple[bytes, bytes, Token])')  # type: _coconut.typing.TypeAlias  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    Entry = _coconut_type_alias('Entry', '(_coconut.typing.Tuple[bytes, bytes, Token])', _coconut.globals())  #18 (line in Coconut source)


_STATIC: _coconut.typing.Sequence[Entry] = [(name, value, toToken(name)) for name, value in (  #20 (line in Coconut source)
    (b":authority", b""),  #21 (line in Coconut source)
    (b":method", b"GET"),  #22 (line in Coconut source)
    (b":method", b"POST"),  #23 (line in Coconut source)
    (b":path", b"/"),  #24 (line in Coconut source)
    (b":path", b"/index.html"),  #25 (line in Coconut source)
    (b":scheme", b"http"),  #26 (line in Coconut source)
    (b":scheme", b"https"),  #27 (line in Coconut source)
    (b":status", b"200"),  #28 (line in Coconut source)
    (b":status", b"204"),  #29 (line in Coconut source)
    (b":status", b"206"),  #30 (line in Coconut source)
    (b":status", b"304"),  #31 (line in Coconut source)
    (b":status", b"400"),  #32 (line in Coconut source)
    (b":status", b"404"),  #33 (line in Coconut source)
    (b":status", b"500"),  #34 (line in Coconut source)
    (b"accept-charset", b""),  #35 (line in Coconut source)
    (b"accept-encoding", b"gzip, deflate"),  #36 (line in Coconut source)
    (b"accept-language", b""),  #37 (line in Coconut source)
    (b"accept-ranges", b""),  #38 (line in Coconut source)
    (b"accept", b""),  #39 (line in Coconut source)
    (b"access-control-allow-origin", b""),  #40 (line in Coconut source)
    (b"age", b""),  #41 (line in Coconut source)
    (b"allow", b""),  #42 (line in Coconut source)
    (b"authorization", b""),  #43 (line in Coconut source)
    (b"cache-control", b""),  #44 (line in Coconut source)
    (b"content-disposition", b""),  #45 (line in Coconut source)
    (b"content-encoding", b""),  #46 (line in Coconut source)
    (b"content-language", b""),  #47 (line in Coconut source)
    (b"content-length", b""),  #48 (line in Coconut source)
    (b"content-location", b""),  #49 (line in Coconut source)
    (b"content-range", b""),  #50 (line in Coconut source)
    (b"content-type", b""),  #51 (line in Coconut source)
    (b"cookie", b""),  #52 (line in Coconut source)
    (b"date", b""),  #53 (line in Coconut source)
    (b"etag", b""),  #54 (line in Coconut source)
    (b"expect", b""),  #55 (line in Coconut source)
    (b"expires", b""),  #56 (line in Coconut source)
    (b"from", b""),  #57 (line in Coconut source)
    (b"host", b""),  #58 (line in Coconut source)
    (b"if-match", b""),  #59 (line in Coconut source)
    (b"if-modified-since", b""),  #60 (line in Coconut source)
    (b"if-none-match", b""),  #61 (line in Coconut source)
    (b"if-range", b""),  #62 (line in Coconut source)
    (b"if-unmodified-since", b""),  #63 (line in Coconut source)
    (b"last-modified", b""),  #64 (line in Coconut source)
    (b"link", b""),  #65 (line in Coconut source)
    (b"location", b""),  #66 (line in Coconut source)
    (b"max-forwards", b""),  #67 (line in Coconut source)
    (b"proxy-authenticate", b""),  #68 (line in Coconut source)
    (b"proxy-authorization", b""),  #69 (line in Coconut source)
    (b"range", b""),  #70 (line in Coconut source)
    (b"referer", b""),  #71 (line in Coconut source)
    (b"refresh", b""),  #72 (line in Coconut source)
    (b"retry-after", b""),  #73 (line in Coconut source)
    (b"server", b""),  #74 (line in Coconut source)
    (b"set-cookie", b""),  #75 (line in Coconut source)
    (b"strict-transport-security", b""),  #76 (line in Coconut source)
    (b"transfer-encoding", b""),  #77 (line in Coconut source)
    (b"user-agent", b""),  #78 (line in Coconut source)
    (b"vary", b""),  #79 (line in Coconut source)
    (b"via", b""),  #80 (line in Coconut source)
    (b"www-authenticate", b""))]  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #20 (line in Coconut source)

#: staticTableSize :: Int
staticTableSize: int = len(_STATIC)  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)

# (numbers start from 1, and the first of each name is the one for the name alone)
if TYPE_CHECKING:  #88 (line in Coconut source)
    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(((k, v), i)) for [i, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [k, v, _coconut_wildcard] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0]))  #91 (line in Coconut source)
else:  #88 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #88 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #88 (line in Coconut source)
        if TYPE_CHECKING:  #88 (line in Coconut source)
            _coconut_match_set_name_i = _coconut.unmatched  #88 (line in Coconut source)
            _coconut_match_set_name_k = _coconut.unmatched  #88 (line in Coconut source)
            _coconut_match_set_name_v = _coconut.unmatched  #88 (line in Coconut source)
            i = _coconut.unmatched  #91 (line in Coconut source)
            k = _coconut.unmatched  #91 (line in Coconut source)
            v = _coconut.unmatched  #91 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #88 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #88 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #88 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((i, (k, v, _)))', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #88 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #88 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((i, (k, v, _)))', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)
        _coconut_match_set_name_i = _coconut_match_temp_0[0]  #88 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_temp_0[1]  #88 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 3)):  #88 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((i, (k, v, _)))', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)
        _coconut_match_set_name_k = _coconut_match_temp_1[0]  #88 (line in Coconut source)
        _coconut_match_set_name_v = _coconut_match_temp_1[1]  #88 (line in Coconut source)
        if _coconut_match_kwargs:  #88 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((i, (k, v, _)))', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)
        i = _coconut_match_set_name_i  #88 (line in Coconut source)
        k = _coconut_match_set_name_k  #88 (line in Coconut source)
        v = _coconut_match_set_name_v  #88 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #88 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, (k, v, _)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #88 (line in Coconut source)
        return ((k, v), i)  #91 (line in Coconut source)

_STATIC_FIELDS = (  #88 (line in Coconut source)
    (frozendict)(  #92 (line in Coconut source)
    (map)(((lambda _coconut_lambda_arg_0: ([(((k, v), i)) for [i, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [k, v, _coconut_wildcard] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0),  #91 (line in Coconut source)
    (enumerate)(_STATIC, 1))))  #90 (line in Coconut source)
if TYPE_CHECKING:  #94 (line in Coconut source)
    _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((k, i)) for [i, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [k, _coconut_wildcard, _coconut_wildcard] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0]))  #97 (line in Coconut source)
else:  #94 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #94 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #94 (line in Coconut source)
        if TYPE_CHECKING:  #94 (line in Coconut source)
            _coconut_match_set_name_i = _coconut.unmatched  #94 (line in Coconut source)
            _coconut_match_set_name_k = _coconut.unmatched  #94 (line in Coconut source)
            i = _coconut.unmatched  #97 (line in Coconut source)
            k = _coconut.unmatched  #97 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #94 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #94 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #94 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((i, (k, _, _)))', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_args[0]  #94 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #94 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((i, (k, _, _)))', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)
        _coconut_match_set_name_i = _coconut_match_temp_2[0]  #94 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_temp_2[1]  #94 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 3)):  #94 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((i, (k, _, _)))', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)
        _coconut_match_set_name_k = _coconut_match_temp_3[0]  #94 (line in Coconut source)
        if _coconut_match_kwargs:  #94 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((i, (k, _, _)))', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)
        i = _coconut_match_set_name_i  #94 (line in Coconut source)
        k = _coconut_match_set_name_k  #94 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #94 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, (k, _, _)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #94 (line in Coconut source)
        return (k, i)  #97 (line in Coconut source)

_STATIC_NAMES = (  #94 (line in Coconut source)
    (frozendict)(  #98 (line in Coconut source)
    (map)(((lambda _coconut_lambda_arg_0: ([((k, i)) for [i, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [k, _coconut_wildcard, _coconut_wildcard] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1),  #97 (line in Coconut source)
    (reversed)(  #96 (line in Coconut source)
    list(enumerate(_STATIC, 1))))))  #95 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def staticField(name: bytes, value: bytes) -> _coconut.typing.Optional[int]:  #102 (line in Coconut source)
    return _coconut_tail_call_of(_STATIC_FIELDS.get)((name, value))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(staticField)  #102 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def staticName(name: bytes) -> _coconut.typing.Optional[int]:  #105 (line in Coconut source)
    return _coconut_tail_call_of(_STATIC_NAMES.get)(name)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(staticName)  #105 (line in Coconut source)


def entrySize(entry: Entry) -> Size:  #108 (line in Coconut source)
    """
    entrySize :: Entry -> Size
    """  #111 (line in Coconut source)
    return len(entry[0]) + len(entry[1]) + 32  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(entrySize)  #108 (line in Coconut source)


class Table(_coconut.NamedTuple("Table", [("entries", '_coconut.typing.Sequence[Entry]'), ("used", 'Size'), ("limit", 'Size')])):  #115 (line in Coconut source)
    """
    What's in a dynamic table, the newest first.
    """  #118 (line in Coconut source)


    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ('entries', 'used', 'limit')  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        entries: _coconut.typing.Sequence[Entry]  #115 (line in Coconut source)
        used: Size  #115 (line in Coconut source)
        limit: Size  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entries, used, limit,) = _coconut.data_field_getters(3)  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entries', 'used', 'limit'))  #115 (line in Coconut source)

@_coconut_tco  #121 (line in Coconut source)
def _evicted(limit: Size, table: Table) -> Table:  #121 (line in Coconut source)
    """With as many of the newest as fit into a limit, which stays the table's own."""  #122 (line in Coconut source)
    while True:  #121 (line in Coconut source)
        if table.used <= limit:  #123 (line in Coconut source)
            return table  #124 (line in Coconut source)
        oldest = table.entries[-1]  #125 (line in Coconut source)
        try:  #126 (line in Coconut source)
            _coconut_tre_check_0 = _evicted is _coconut_recursive_func_0  #126 (line in Coconut source)
        except _coconut.NameError:  #126 (line in Coconut source)
            _coconut_tre_check_0 = False  #126 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #126 (line in Coconut source)
            (limit, table,) = (  #126 (line in Coconut source)
                limit,  #127 (line in Coconut source)
                table._replace(entries=table.entries[:-1], used=table.used - entrySize(oldest)),)  #128 (line in Coconut source)
            continue  #126 (line in Coconut source)
        else:  #126 (line in Coconut source)
            return _coconut_tail_call_of(_evicted)(  #126 (line in Coconut source)
                limit,  #127 (line in Coconut source)
                table._replace(entries=table.entries[:-1], used=table.used - entrySize(oldest)))  #128 (line in Coconut source)
        return None  #121 (line in Coconut source)


_coconut_recursive_func_0 = _evicted  #121 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_evicted)  #121 (line in Coconut source)


def inserted(entry: Entry, table: Table) -> Table:  #132 (line in Coconut source)
    size = entrySize(entry)  #133 (line in Coconut source)
    if size > table.limit:  #134 (line in Coconut source)
        return Table((), 0, table.limit)  #135 (line in Coconut source)
    left = _evicted(table.limit - size, table)  #136 (line in Coconut source)
    return Table((entry, *left.entries), left.used + size, table.limit)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inserted)  #132 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def resized(limit: Size, table: Table) -> Table:  #140 (line in Coconut source)
    return _coconut_tail_call_of(_evicted(limit, table)._replace)(  #140 (line in Coconut source)
        limit=limit)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resized)  #140 (line in Coconut source)


def entryAt(table: Table, index: Index) -> Entry:  #145 (line in Coconut source)
    """The entry of a number, or an IndexOverrun."""  #146 (line in Coconut source)
    if 0 < index <= staticTableSize:  #147 (line in Coconut source)
        return _STATIC[index - 1]  #148 (line in Coconut source)
    if staticTableSize < index <= staticTableSize + len(table.entries):  #149 (line in Coconut source)
        return table.entries[index - staticTableSize - 1]  #150 (line in Coconut source)
    raise IndexOverrun(index)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(entryAt)  #145 (line in Coconut source)


class DynamicTable(_coconut.NamedTuple("DynamicTable", [("contents", 'IORef[Table]'), ("allowed", 'IORef[Size]'), ("wanted", 'IORef[Maybe[(_coconut.typing.Tuple[Size, Size])]]'), ("listLimit", 'IORef[Maybe[Size]]')])):  # what a decoder's other side may make it  # the smallest and the last of an encoder's new limits  #154 (line in Coconut source)
    """
    data DynamicTable
    """  #162 (line in Coconut source)


    __slots__ = ()  # what a decoder's other side may make it  # the smallest and the last of an encoder's new limits  #154 (line in Coconut source)
    _coconut_is_data = True  # what a decoder's other side may make it  # the smallest and the last of an encoder's new limits  #154 (line in Coconut source)
    __match_args__ = ('contents', 'allowed', 'wanted', 'listLimit')  # what a decoder's other side may make it  # the smallest and the last of an encoder's new limits  #154 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # what a decoder's other side may make it  # the smallest and the last of an encoder's new limits  #154 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # what a decoder's other side may make it  # the smallest and the last of an encoder's new limits  #154 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # what a decoder's other side may make it  # the smallest and the last of an encoder's new limits  #154 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # what a decoder's other side may make it  # the smallest and the last of an encoder's new limits  #154 (line in Coconut source)
    def __eq__(self, other):  # what a decoder's other side may make it  # the smallest and the last of an encoder's new limits  #154 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # what a decoder's other side may make it  # the smallest and the last of an encoder's new limits  #154 (line in Coconut source)
    def __hash__(self):  # what a decoder's other side may make it  # the smallest and the last of an encoder's new limits  #154 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # what a decoder's other side may make it  # the smallest and the last of an encoder's new limits  #154 (line in Coconut source)
    if not TYPE_CHECKING:  # what a decoder's other side may make it  # the smallest and the last of an encoder's new limits  #154 (line in Coconut source)
        contents: IORef[Table]  # what a decoder's other side may make it  # the smallest and the last of an encoder's new limits  #154 (line in Coconut source)
        allowed: IORef[Size]  # what a decoder's other side may make it  # the smallest and the last of an encoder's new limits  #154 (line in Coconut source)
        wanted: IORef[Maybe[(_coconut.typing.Tuple[Size, Size])]]  # what a decoder's other side may make it  # the smallest and the last of an encoder's new limits  #154 (line in Coconut source)
        listLimit: IORef[Maybe[Size]]  # what a decoder's other side may make it  # the smallest and the last of an encoder's new limits  #154 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # what a decoder's other side may make it  # the smallest and the last of an encoder's new limits  #154 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # what a decoder's other side may make it  # the smallest and the last of an encoder's new limits  #154 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # what a decoder's other side may make it  # the smallest and the last of an encoder's new limits  #154 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # what a decoder's other side may make it  # the smallest and the last of an encoder's new limits  #154 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # what a decoder's other side may make it  # the smallest and the last of an encoder's new limits  #154 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (contents, allowed, wanted, listLimit,) = _coconut.data_field_getters(4)  # what a decoder's other side may make it  # the smallest and the last of an encoder's new limits  #154 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # what a decoder's other side may make it  # the smallest and the last of an encoder's new limits  #154 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('contents', 'allowed', 'wanted', 'listLimit'))  # what a decoder's other side may make it  # the smallest and the last of an encoder's new limits  #154 (line in Coconut source)

@do  #165 (line in Coconut source)
@_coconut_lazy_annotated  #166 (line in Coconut source)
async def _new_table(size: Size) -> IO[DynamicTable]:  #166 (line in Coconut source)
    contents = await newIORef(Table((), 0, size))  #167 (line in Coconut source)
    allowed = await newIORef(size)  #168 (line in Coconut source)
    wanted = await newIORef(T.cast(T.Any, nothing))  #169 (line in Coconut source)
    return newIORef(T.cast(T.Any, nothing)).__fmap__(  #170 (line in Coconut source)
        _coconut_partial(DynamicTable, contents, allowed, wanted))  #171 (line in Coconut source)


#: defaultDynamicTableSize :: Int

defaultDynamicTableSize: int = 4096  #176 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #176 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def newDynamicTableForEncoding(size: Size) -> IO[DynamicTable]:  #179 (line in Coconut source)
    """
    newDynamicTableForEncoding :: Size -> IO DynamicTable
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(_new_table)(size)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newDynamicTableForEncoding)  #179 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def newDynamicTableForDecoding(size: Size) -> IO[DynamicTable]:  #186 (line in Coconut source)
    """
    newDynamicTableForDecoding :: Size -> IO DynamicTable
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(_new_table)(size)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newDynamicTableForDecoding)  #186 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #193 (line in Coconut source)

@_coconut_tco  #196 (line in Coconut source)
def withDynamicTableForEncoding(size: Size, action: _coconut.typing.Callable[[DynamicTable], IO[_coconut_typevar_A_0]]) -> IO[_coconut_typevar_A_0]:  #193 (line in Coconut source)
    """
    withDynamicTableForEncoding :: Size -> (DynamicTable -> IO a) -> IO a
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(_new_table(size).__bind__)(action)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withDynamicTableForEncoding)  #193 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #200 (line in Coconut source)

@_coconut_tco  #203 (line in Coconut source)
def withDynamicTableForDecoding(size: Size, action: _coconut.typing.Callable[[DynamicTable], IO[_coconut_typevar_A_1]]) -> IO[_coconut_typevar_A_1]:  #200 (line in Coconut source)
    """
    withDynamicTableForDecoding :: Size -> (DynamicTable -> IO a) -> IO a
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(_new_table(size).__bind__)(action)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withDynamicTableForDecoding)  #200 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def isDynamicTableEmpty(table: DynamicTable) -> IO[bool]:  #207 (line in Coconut source)
    """
    isDynamicTableEmpty :: DynamicTable -> IO Bool
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of(readIORef(table.contents).__fmap__)(lambda known: not known.entries)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isDynamicTableEmpty)  #207 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def setLimitForEncoding(size: Size, table: DynamicTable) -> IO[Unit]:  #214 (line in Coconut source)
    """
    setLimitForEncoding :: Size -> DynamicTable -> IO ()
    -- when the other side wants it smaller, which the next headers will say
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(modifyIORef)(table.wanted, _coconut_partial(_with_limit, size))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLimitForEncoding)  #214 (line in Coconut source)


if TYPE_CHECKING:  #222 (line in Coconut source)
    @_coconut_tco  #222 (line in Coconut source)
    def _with_limit(size: Size, wanted: Maybe[(_coconut.typing.Tuple[Size, Size])]) -> Maybe[(_coconut.typing.Tuple[Size, Size])]:  #222 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #222 (line in Coconut source)
            if _coconut.isinstance(wanted, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #222 (line in Coconut source)
                pass  #222 (line in Coconut source)
            elif _coconut.isinstance(wanted, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #222 (line in Coconut source)
                _coconut.match_unhandled(wanted)  #222 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(wanted))[0]  #222 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #222 (line in Coconut source)
                    pass  #222 (line in Coconut source)
                else:  #222 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #222 (line in Coconut source)
            else:  #222 (line in Coconut source)
                _coconut.match_must_be_total(wanted)  #222 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #224 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #225 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #224 (line in Coconut source)
        if _coconut.is_instance(wanted, _coconut_case_instance_0):  #224 (line in Coconut source)
            return Just((size, size))  #224 (line in Coconut source)
        if _coconut.isinstance(wanted, Just) and _coconut.bool():  #225 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(wanted))[0]  #225 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #225 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #225 (line in Coconut source)
            smallest = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #225 (line in Coconut source)
            return Just((min(smallest, size), size))  #225 (line in Coconut source)


        raise _coconut.NotImplementedError  #222 (line in Coconut source)
else:  #222 (line in Coconut source)
    @_coconut_tco  #222 (line in Coconut source)
    @_coconut_match_params('2 size, wanted', {"size": 'Size', "wanted": 'Maybe[(_coconut.typing.Tuple[Size, Size])]', "return": 'Maybe[(_coconut.typing.Tuple[Size, Size])]'})  #222 (line in Coconut source)
    def _with_limit(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #222 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #222 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #222 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #222 (line in Coconut source)
        if not _coconut_match_check_0:  #224 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("size" not in _coconut_match_kwargs):  #224 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_args[0]  #224 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #224 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #224 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #224 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #224 (line in Coconut source)
                            _coconut_match_check_0 = True  #224 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #224 (line in Coconut source)
                        _coconut_match_check_0 = None  #224 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Nothing, 'Nothing', 0, ())  #224 (line in Coconut source)
            if _coconut_match_check_0:  #224 (line in Coconut source)
                size = _coconut_match_set_name_size  #224 (line in Coconut source)

                return _coconut_tail_call_of(Just)((size, size))  #224 (line in Coconut source)

        if not _coconut_match_check_0:  #225 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("size" not in _coconut_match_kwargs):  #225 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_args[0]  #225 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #225 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #225 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #225 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #225 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7[0]  #225 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2):  #225 (line in Coconut source)
                            _coconut_match_set_name_smallest = _coconut_match_temp_8[0]  #225 (line in Coconut source)
                            if not _coconut_match_kwargs:  #225 (line in Coconut source)
                                _coconut_match_check_0 = True  #225 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #225 (line in Coconut source)
                        _coconut_match_check_0 = None  #225 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Just, 'Just', 1, ())  #225 (line in Coconut source)
            if _coconut_match_check_0:  #225 (line in Coconut source)
                size = _coconut_match_set_name_size  #225 (line in Coconut source)
                smallest = _coconut_match_set_name_smallest  #225 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #225 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(size, Just((smallest, _)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #225 (line in Coconut source)

                return _coconut_tail_call_of(Just)((min(smallest, size), size))  #225 (line in Coconut source)



        if not _coconut_match_check_0:  #222 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_limit', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #222 (line in Coconut source)




@_coconut_tco  #228 (line in Coconut source)
def setLimitForDecoding(size: Size, table: DynamicTable) -> IO[Unit]:  #228 (line in Coconut source)
    """
    setLimitForDecoding :: Size -> DynamicTable -> IO ()
    -- the largest that the other side may make it
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(writeIORef)(table.allowed, size)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLimitForDecoding)  #228 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def setHeaderListSizeLimit(limit: Maybe[int], table: DynamicTable) -> IO[Unit]:  #236 (line in Coconut source)
    """
    setHeaderListSizeLimit :: Maybe Int -> DynamicTable -> IO ()
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(writeIORef)(table.listLimit, limit)  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setHeaderListSizeLimit)  #236 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def getHeaderListSizeLimit(table: DynamicTable) -> IO[Maybe[int]]:  #243 (line in Coconut source)
    """
    getHeaderListSizeLimit :: DynamicTable -> IO (Maybe Int)
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of(readIORef)(table.listLimit)  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getHeaderListSizeLimit)  #243 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def allowedSize(table: DynamicTable) -> IO[Size]:  #250 (line in Coconut source)
    return _coconut_tail_call_of(readIORef)(table.allowed)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allowedSize)  #250 (line in Coconut source)


@do  #253 (line in Coconut source)
@_coconut_lazy_annotated  #254 (line in Coconut source)
async def takeSizeUpdates(table: DynamicTable) -> IO[_coconut.typing.Sequence[Size]]:  #254 (line in Coconut source)
    """
    The sizes that an encoder has to tell about now: the smallest that was
    wanted, if it's smaller than what it was, and then the last one.
    """  #258 (line in Coconut source)
    wanted = await readIORef(table.wanted)  #259 (line in Coconut source)
    limit = (await readIORef(table.contents)).limit  #260 (line in Coconut source)
    await writeIORef(table.wanted, nothing)  #261 (line in Coconut source)
    return IO.__pure__(_updates(limit, wanted))  #262 (line in Coconut source)



if TYPE_CHECKING:  #265 (line in Coconut source)
    def _updates(limit: Size, wanted: Maybe[(_coconut.typing.Tuple[Size, Size])]) -> _coconut.typing.Sequence[Size]:  #265 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #265 (line in Coconut source)
            if _coconut.isinstance(wanted, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #265 (line in Coconut source)
                pass  #265 (line in Coconut source)
            elif _coconut.isinstance(wanted, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #265 (line in Coconut source)
                _coconut.match_unhandled(wanted)  #265 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(wanted))[0]  #265 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 2:  #265 (line in Coconut source)
                    pass  #265 (line in Coconut source)
                else:  #265 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #265 (line in Coconut source)
            else:  #265 (line in Coconut source)
                _coconut.match_must_be_total(wanted)  #265 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #267 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #268 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #269 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #272 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #267 (line in Coconut source)
        if _coconut.is_instance(wanted, _coconut_case_instance_1):  #267 (line in Coconut source)
            return []  #267 (line in Coconut source)
        if _coconut.isinstance(wanted, Just) and _coconut.bool():  #268 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(wanted))[0]  #268 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #268 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #268 (line in Coconut source)
            _coconut_case_smallest_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #268 (line in Coconut source)
            if _coconut_case_smallest_0 >= limit:  #268 (line in Coconut source)
                return [limit,]  #268 (line in Coconut source)
        if _coconut.isinstance(wanted, Just) and _coconut.bool():  #269 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(wanted))[0]  #269 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #269 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #269 (line in Coconut source)
            _coconut_case_smallest_1 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #269 (line in Coconut source)
            last = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #269 (line in Coconut source)
            if _coconut_case_smallest_1 < min(last, limit):  #269 (line in Coconut source)
                return ([_coconut_case_smallest_1, min(last, limit)])  #269 (line in Coconut source)
        if _coconut.isinstance(wanted, Just) and _coconut.bool():  #272 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(wanted))[0]  #272 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #272 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #272 (line in Coconut source)
            _coconut_case_smallest_2 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #272 (line in Coconut source)
            return [_coconut_case_smallest_2,]  #272 (line in Coconut source)


        raise _coconut.NotImplementedError  #265 (line in Coconut source)
else:  #265 (line in Coconut source)
    @_coconut_match_params('2 limit, wanted', {"limit": 'Size', "wanted": 'Maybe[(_coconut.typing.Tuple[Size, Size])]', "return": '_coconut.typing.Sequence[Size]'})  #265 (line in Coconut source)
    def _updates(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #265 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #265 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #265 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #265 (line in Coconut source)
        if not TYPE_CHECKING:  #265 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_sentinel  #265 (line in Coconut source)
        if not _coconut_match_check_1:  #267 (line in Coconut source)
            if _coconut_match_args_len == 2:  #267 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #267 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #267 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #267 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #267 (line in Coconut source)
                        if not _coconut_match_kwargs:  #267 (line in Coconut source)
                            _coconut_match_check_1 = True  #267 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #267 (line in Coconut source)
                        _coconut_match_check_1 = None  #267 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_10, Nothing, 'Nothing', 0, ())  #267 (line in Coconut source)
            if _coconut_match_check_1:  #267 (line in Coconut source)

                return []  #267 (line in Coconut source)

        if not _coconut_match_check_1:  #268 (line in Coconut source)
            if not TYPE_CHECKING:  #268 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 2 else False  #268 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #268 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("limit" not in _coconut_match_kwargs):  #268 (line in Coconut source)
                    _coconut_match_set_name_limit = _coconut_match_args[0]  #268 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1]  #268 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_12, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #268 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_12, Just, 'Just', 1)  # type: _coconut_matched_fields  #268 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #268 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_temp_9[0]  #268 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2):  #268 (line in Coconut source)
                                _coconut_match_set_name_smallest = _coconut_match_temp_13[0]  #268 (line in Coconut source)
                                if not _coconut_match_kwargs:  #268 (line in Coconut source)
                                    _coconut_match_check_1 = True  #268 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #268 (line in Coconut source)
                            _coconut_match_check_1 = None  #268 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_12, Just, 'Just', 1, ())  #268 (line in Coconut source)
                if _coconut_match_check_1:  #268 (line in Coconut source)
                    limit = _coconut_match_set_name_limit  #268 (line in Coconut source)
                    smallest = _coconut_match_set_name_smallest  #268 (line in Coconut source)
                    if smallest >= limit:  #268 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #268 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(limit, Just((smallest, _)) if smallest >= limit)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #268 (line in Coconut source)

                        return [limit,]  #268 (line in Coconut source)
                    else:  #268 (line in Coconut source)
                        _coconut_match_check_1 = False  #268 (line in Coconut source)
                        if not TYPE_CHECKING:  #268 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 2 else False  #268 (line in Coconut source)

        if not _coconut_match_check_1:  #269 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #269 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("limit" not in _coconut_match_kwargs):  #269 (line in Coconut source)
                    _coconut_match_set_name_limit = _coconut_match_args[0]  #269 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1]  #269 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_14, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #269 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_9 is not _coconut_match_temp_14 else _coconut_match_temp_14  # type: _coconut_matched_fields  #269 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #269 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_15[0]  #269 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 2):  #269 (line in Coconut source)
                                _coconut_match_set_name_smallest = _coconut_match_temp_16[0]  #269 (line in Coconut source)
                                _coconut_match_set_name_last = _coconut_match_temp_16[1]  #269 (line in Coconut source)
                                if not _coconut_match_kwargs:  #269 (line in Coconut source)
                                    _coconut_match_check_1 = True  #269 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #269 (line in Coconut source)
                            _coconut_match_check_1 = None  #269 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_14, Just, 'Just', 1, ())  #269 (line in Coconut source)
                if _coconut_match_check_1:  #269 (line in Coconut source)
                    limit = _coconut_match_set_name_limit  #269 (line in Coconut source)
                    smallest = _coconut_match_set_name_smallest  #269 (line in Coconut source)
                    last = _coconut_match_set_name_last  #269 (line in Coconut source)
                    if smallest < min(last, limit):  #269 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #269 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(limit, Just((smallest, last)) if smallest < min(last, limit))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #269 (line in Coconut source)

                        return ([smallest, min(last, limit)])  #270 (line in Coconut source)
                    else:  #269 (line in Coconut source)
                        _coconut_match_check_1 = False  #269 (line in Coconut source)
                        if not TYPE_CHECKING:  #269 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 2 else False  #269 (line in Coconut source)

        if not _coconut_match_check_1:  #272 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #272 (line in Coconut source)
                if _coconut_match_args_len == 2:  #272 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1]  #272 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_17, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #272 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_9 is not _coconut_match_temp_17 else _coconut_match_temp_17  # type: _coconut_matched_fields  #272 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #272 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_temp_18[0]  #272 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_19, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_19) == 2):  #272 (line in Coconut source)
                                _coconut_match_set_name_smallest = _coconut_match_temp_19[0]  #272 (line in Coconut source)
                                if not _coconut_match_kwargs:  #272 (line in Coconut source)
                                    _coconut_match_check_1 = True  #272 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #272 (line in Coconut source)
                            _coconut_match_check_1 = None  #272 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_17, Just, 'Just', 1, ())  #272 (line in Coconut source)
                if _coconut_match_check_1:  #272 (line in Coconut source)
                    smallest = _coconut_match_set_name_smallest  #272 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #272 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, Just((smallest, _)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #272 (line in Coconut source)

                    return [smallest,]  #272 (line in Coconut source)



        if not _coconut_match_check_1:  #265 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _updates', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #265 (line in Coconut source)




__all__ = [  #275 (line in Coconut source)
    "allowedSize",  #276 (line in Coconut source)
    "defaultDynamicTableSize",  #277 (line in Coconut source)
    "DynamicTable",  #278 (line in Coconut source)
    "Entry",  #279 (line in Coconut source)
    "entryAt",  #280 (line in Coconut source)
    "entrySize",  #281 (line in Coconut source)
    "getHeaderListSizeLimit",  #282 (line in Coconut source)
    "inserted",  #283 (line in Coconut source)
    "isDynamicTableEmpty",  #284 (line in Coconut source)
    "newDynamicTableForDecoding",  #285 (line in Coconut source)
    "newDynamicTableForEncoding",  #286 (line in Coconut source)
    "resized",  #287 (line in Coconut source)
    "setHeaderListSizeLimit",  #288 (line in Coconut source)
    "setLimitForDecoding",  #289 (line in Coconut source)
    "setLimitForEncoding",  #290 (line in Coconut source)
    "staticField",  #291 (line in Coconut source)
    "staticName",  #292 (line in Coconut source)
    "staticTableSize",  #293 (line in Coconut source)
    "Table",  #294 (line in Coconut source)
    "takeSizeUpdates",  #295 (line in Coconut source)
    "withDynamicTableForDecoding",  #296 (line in Coconut source)
    "withDynamicTableForEncoding"]  #297 (line in Coconut source)
