#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x18cf9db9

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Network/DNS/LookupRaw.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.DNS.LookupRaw (the dns package): looking up any type of record, and
whole messages.
"""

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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Network.DNS.IO import receive  #11 (line in Coconut source)
from prelude.Network.DNS.Resolver import Cache  #12 (line in Coconut source)
from prelude.Network.DNS.Resolver import CacheConf  #12 (line in Coconut source)
from prelude.Network.DNS.Resolver import Entry  #12 (line in Coconut source)
from prelude.Network.DNS.Resolver import Key  #12 (line in Coconut source)
from prelude.Network.DNS.Resolver import Resolver  #12 (line in Coconut source)
from prelude.Network.DNS.Resolver import insertCache  #12 (line in Coconut source)
from prelude.Network.DNS.Resolver import lookupCache  #12 (line in Coconut source)
from prelude.Network.DNS.Transport import resolve  #21 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Network.DNS.Types")  # NOQA (many of them)  #22 (line in Coconut source)
from prelude.Network.DNS.Types import *  # NOQA (many of them)  #22 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (many of them)  #22 (line in Coconut source)
from prelude.Network.Socket.Types import Socket  #23 (line in Coconut source)


@do  #26 (line in Coconut source)
@_coconut_lazy_annotated  #27 (line in Coconut source)
async def lookup(resolver: Resolver, dom: Domain, tp: TYPE) -> IO[Entry]:  #27 (line in Coconut source)
    """
    lookup :: Resolver -> Domain -> TYPE -> IO (Either DNSError [RData])
    -- the answers of that type, which might be none. They're kept, as a name that
    --  isn't there is, if the resolver has a cache
    """  #32 (line in Coconut source)
    _coconut_case_match_to_0 = (resolver.resolvseed.resolvconf.resolvCache, resolver.cache)  #33 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #34 (line in Coconut source)
    if TYPE_CHECKING:  #34 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #34 (line in Coconut source)
        _coconut_match_set_name_conf = _coconut.unmatched  #34 (line in Coconut source)
        _coconut_match_set_name_cache = _coconut.unmatched  #34 (line in Coconut source)
        conf = _coconut.unmatched  #34 (line in Coconut source)
        cache = _coconut.unmatched  #34 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #34 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #34 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_case_match_to_0[1]  #34 (line in Coconut source)
        if (_coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #34 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #34 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #34 (line in Coconut source)
            if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #34 (line in Coconut source)
                _coconut_match_set_name_conf = _coconut_match_temp_2[0]  #34 (line in Coconut source)
                _coconut_match_set_name_cache = _coconut_match_temp_3[0]  #34 (line in Coconut source)
                _coconut_case_match_check_0 = True  #34 (line in Coconut source)
    if _coconut_case_match_check_0:  #34 (line in Coconut source)
        conf = _coconut_match_set_name_conf  #34 (line in Coconut source)
        cache = _coconut_match_set_name_cache  #34 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #34 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(conf), Just(cache))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #34 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #34 (line in Coconut source)
        found = await lookupCache((dom, tp), cache)  #35 (line in Coconut source)
        return (  #36 (line in Coconut source)
            IO.__pure__(found.x[1])  #37 (line in Coconut source)
            if (isinstance)(found, Just)  #38 (line in Coconut source)
            else _look_up(resolver, conf, cache, (dom, tp)))  #39 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #41 (line in Coconut source)
        return lookupRaw(resolver, dom, tp).__fmap__(  #42 (line in Coconut source)
            _coconut.operator.methodcaller("__bind__", _coconut_complex_partial(_records_in, {1: ((lambda _coconut_obj: _coconut_obj.answer) if TYPE_CHECKING else _coconut.operator.attrgetter("answer")), 2: tp}, 3, ())))  #43 (line in Coconut source)



@_coconut_tco  #47 (line in Coconut source)
def lookupAuth(resolver: Resolver, dom: Domain, tp: TYPE) -> IO[Entry]:  #47 (line in Coconut source)
    """
    lookupAuth :: Resolver -> Domain -> TYPE -> IO (Either DNSError [RData])
    -- the records of that type about who would know. These are never kept
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of(lookupRaw(resolver, dom, tp).__fmap__)(_coconut.operator.methodcaller("__bind__", _coconut_complex_partial(_records_in, {1: ((lambda _coconut_obj: _coconut_obj.authority) if TYPE_CHECKING else _coconut.operator.attrgetter("authority")), 2: tp}, 3, ())))  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupAuth)  #47 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def _records_in(  #55 (line in Coconut source)
    msg: DNSMessage,  #56 (line in Coconut source)
    section: _coconut.typing.Callable[[DNSMessage], _coconut.typing.Sequence[ResourceRecord]],  #57 (line in Coconut source)
    tp: TYPE  #58 (line in Coconut source)
    ) -> Entry:  #59 (line in Coconut source)
    return _coconut_tail_call_of(fromDNSMessage)(msg, _coconut_base_compose(section, (_coconut_partial(_of_type, tp), 0, False), (_coconut_lambda_partial(map, ((lambda _coconut_obj: _coconut_obj.rdata) if TYPE_CHECKING else _coconut.operator.attrgetter("rdata"))), 0, False), (list, 0, False)))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_records_in)  #55 (line in Coconut source)


def _of_type(tp: TYPE, records: _coconut.typing.Sequence[ResourceRecord]) -> T.List[ResourceRecord]:  #63 (line in Coconut source)
    return [rr for rr in records if rr.rrtype == tp]  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_type)  #63 (line in Coconut source)


@do  #68 (line in Coconut source)
@_coconut_lazy_annotated  #69 (line in Coconut source)
async def _look_up(  #69 (line in Coconut source)
    resolver: Resolver,  #70 (line in Coconut source)
    conf: CacheConf,  #71 (line in Coconut source)
    cache: Cache,  #72 (line in Coconut source)
    key: Key  #73 (line in Coconut source)
    ) -> IO[Entry]:  #74 (line in Coconut source)
    """What isn't in the cache, which then goes there."""  #75 (line in Coconut source)
    res = await lookupRaw(resolver, *key)  #76 (line in Coconut source)
    if (isinstance)(res, Left):  #77 (line in Coconut source)
        return IO.__pure__(Left(res.x))  #78 (line in Coconut source)
    msg: DNSMessage = res.x  #79 (line in Coconut source)
    entry = _records_in(msg, ((lambda _coconut_obj: _coconut_obj.answer) if TYPE_CHECKING else _coconut.operator.attrgetter("answer")), key[1])  #80 (line in Coconut source)
    await _keep(conf, cache, key, entry, _time_to_live(msg, key[1], entry))  #81 (line in Coconut source)
    return IO.__pure__(entry)  #82 (line in Coconut source)



if TYPE_CHECKING:  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    def _time_to_live(msg: DNSMessage, tp: TYPE, entry: Entry) -> TTL:  #85 (line in Coconut source)
        """How long something can be kept. That there's nothing is good for as long as the zone says."""  #85 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #89 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #89 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, NameError_, 'NameError_', 0)  # type: _coconut_matched_fields  #89 (line in Coconut source)
        if _coconut.isinstance(entry, Right):  #88 (line in Coconut source)
            rds = _coconut.data_fields_tuple(_coconut.fields_of(Right)(entry))[0]  #88 (line in Coconut source)
            if rds:  #88 (line in Coconut source)
                return min((rr.rrttl for rr in _of_type(tp, msg.answer)))  #88 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(NameError_, _coconut.typing.cast(NameError_, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #89 (line in Coconut source)
        if (_coconut.isinstance(entry, Right) or _coconut.isinstance(entry, Left)) and _coconut.bool():  #89 (line in Coconut source)
            return next(  #89 (line in Coconut source)
                (rr.rrttl for rr in _of_type(SOA, msg.authority)), 0)  #90 (line in Coconut source)
        return 0  #92 (line in Coconut source)


else:  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    @_coconut_match_params('3 msg, tp, entry', {"msg": 'DNSMessage', "tp": 'TYPE', "entry": 'Entry', "return": 'TTL'})  #85 (line in Coconut source)
    def _time_to_live(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #85 (line in Coconut source)
        """How long something can be kept. That there's nothing is good for as long as the zone says."""  #85 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #85 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #85 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #85 (line in Coconut source)
        if not TYPE_CHECKING:  #85 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_sentinel  #85 (line in Coconut source)
        if not _coconut_match_check_0:  #88 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("msg" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs):  #88 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_args[0]  #88 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[1]  #88 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2]  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #88 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_5, Right, 'Right', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #88 (line in Coconut source)
                        _coconut_match_set_name_rds = _coconut_match_temp_4[0]  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_0 = True  #88 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #88 (line in Coconut source)
                        _coconut_match_check_0 = None  #88 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, Right, 'Right', 1, ())  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #88 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #88 (line in Coconut source)
                rds = _coconut_match_set_name_rds  #88 (line in Coconut source)
                if rds:  #88 (line in Coconut source)

                    return _coconut_tail_call_of(min)((rr.rrttl for rr in _of_type(tp, msg.answer)))  #88 (line in Coconut source)
                else:  #88 (line in Coconut source)
                    _coconut_match_check_0 = False  #88 (line in Coconut source)

        if not _coconut_match_check_0:  #89 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("msg" not in _coconut_match_kwargs):  #89 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_args[0]  #89 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2]  #89 (line in Coconut source)
                if not _coconut_match_kwargs:  #89 (line in Coconut source)
                    _coconut_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)
                _coconut_match_check_0 = False  #89 (line in Coconut source)
                if not _coconut_match_check_0:  #89 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_4 is _coconut_match_temp_6 or _coconut.isinstance(_coconut_match_temp_6, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #89 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_4 is not _coconut_match_temp_6 else _coconut_match_temp_6  # type: _coconut_matched_fields  #89 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #89 (line in Coconut source)
                            _coconut_match_check_0 = True  #89 (line in Coconut source)

                if not _coconut_match_check_0:  #89 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6  #89 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #89 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Left, 'Left', 1)  # type: _coconut_matched_fields  #89 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #89 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_temp_9[0]  #89 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_10, NameError_ if TYPE_CHECKING or _coconut_type(NameError_) is _coconut_type else _coconut_checkable(NameError_)):  #89 (line in Coconut source)
                                _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, NameError_, 'NameError_', 0)  # type: _coconut_matched_fields  #89 (line in Coconut source)
                                if _coconut_match_temp_11 is not None:  #89 (line in Coconut source)
                                    _coconut_match_check_0 = True  #89 (line in Coconut source)

            if _coconut_match_check_0:  #89 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #89 (line in Coconut source)

                return _coconut_tail_call_of(next)(  #89 (line in Coconut source)
                    (rr.rrttl for rr in _of_type(SOA, msg.authority)), 0)  #90 (line in Coconut source)

        if not _coconut_match_check_0:  #92 (line in Coconut source)
            if _coconut_match_args_len == 3:  #92 (line in Coconut source)
                if not _coconut_match_kwargs:  #92 (line in Coconut source)
                    _coconut_match_check_0 = True  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)

                return 0  #92 (line in Coconut source)



        if not _coconut_match_check_0:  #85 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _time_to_live', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #85 (line in Coconut source)




@_coconut_tco  #95 (line in Coconut source)
def _keep(  #95 (line in Coconut source)
    conf: CacheConf,  #96 (line in Coconut source)
    cache: Cache,  #97 (line in Coconut source)
    key: Key,  #98 (line in Coconut source)
    entry: Entry,  #99 (line in Coconut source)
    ttl: TTL  #100 (line in Coconut source)
    ) -> IO[Unit]:  #101 (line in Coconut source)
    if ttl:  #103 (line in Coconut source)
        return _coconut_tail_call_of(insertCache)(key, min(conf.maximumTTL, ttl), entry, cache)  #102 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(())  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keep)  #95 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def lookupRaw(  #108 (line in Coconut source)
    resolver: Resolver,  #109 (line in Coconut source)
    dom: Domain,  #110 (line in Coconut source)
    tp: TYPE  #111 (line in Coconut source)
    ) -> IO[Either[DNSError, DNSMessage]]:  #112 (line in Coconut source)
    """
    lookupRaw :: Resolver -> Domain -> TYPE -> IO (Either DNSError DNSMessage)
    -- the whole response, even if it says that something went wrong
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(lookupRawCtl)(resolver, dom, tp, QueryControls())  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupRaw)  #108 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def lookupRawCtl(  #120 (line in Coconut source)
    resolver: Resolver,  #121 (line in Coconut source)
    dom: Domain,  #122 (line in Coconut source)
    tp: TYPE,  #123 (line in Coconut source)
    ctls: QueryControls  #124 (line in Coconut source)
    ) -> IO[Either[DNSError, DNSMessage]]:  #125 (line in Coconut source)
    """
    lookupRawCtl :: Resolver -> Domain -> TYPE -> QueryControls -> IO (Either DNSError DNSMessage)
    -- with changes to the question, which come before the resolver's
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(lookupRawCtlRecv)(resolver, dom, tp, ctls, receive)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupRawCtl)  #120 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def lookupRawCtlRecv(  #133 (line in Coconut source)
    resolver: Resolver,  #134 (line in Coconut source)
    dom: Domain,  #135 (line in Coconut source)
    tp: TYPE,  #136 (line in Coconut source)
    ctls: QueryControls,  #137 (line in Coconut source)
    get: _coconut.typing.Callable[[Socket], IO[DNSMessage]]  #138 (line in Coconut source)
    ) -> IO[Either[DNSError, DNSMessage]]:  #139 (line in Coconut source)
    """
    lookupRawCtlRecv :: Resolver -> Domain -> TYPE -> QueryControls -> (Socket -> IO DNSMessage) -> IO (Either DNSError DNSMessage)
    -- with something else than receive to get a message from a socket
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(resolve)(resolver, dom, tp, ctls, get)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupRawCtlRecv)  #133 (line in Coconut source)


_errors: T.Dict[int, _coconut.typing.Callable[[], DNSError]] = {  #147 (line in Coconut source)
    FormatErr.fromRCODE: FormatError,  #148 (line in Coconut source)
    ServFail.fromRCODE: ServerFailure,  #149 (line in Coconut source)
    NameErr.fromRCODE: NameError_,  #150 (line in Coconut source)
    NotImpl.fromRCODE: NotImplemented_,  #151 (line in Coconut source)
    Refused.fromRCODE: OperationRefused,  #152 (line in Coconut source)
    BadVers.fromRCODE: BadOptRecord,  #153 (line in Coconut source)
    BadRCODE.fromRCODE: lambda: DecodeError("Malformed EDNS message")}  #154 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #147 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #158 (line in Coconut source)

@_coconut_tco  #162 (line in Coconut source)
def fromDNSMessage(msg: DNSMessage, func: _coconut.typing.Callable[[DNSMessage], _coconut_typevar_R_0]) -> Either[DNSError, _coconut_typevar_R_0]:  #158 (line in Coconut source)
    """
    fromDNSMessage :: DNSMessage -> (DNSMessage -> a) -> Either DNSError a
    -- func(msg), or what the message says went wrong
    """  #162 (line in Coconut source)
    _coconut_where_rcode_0 = msg.header.flags.rcode  #166 (line in Coconut source)


    if _coconut_where_rcode_0 == NoErr:  #163 (line in Coconut source)
        return _coconut_tail_call_of(Right)(func(msg))  #163 (line in Coconut source)
    return _coconut_tail_call_of(Left)(  #163 (line in Coconut source)
        _errors.get(_coconut_where_rcode_0.fromRCODE, UnknownDNSError)())  #164 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromDNSMessage)  #158 (line in Coconut source)


__all__ = [  #169 (line in Coconut source)
    "lookup",  #170 (line in Coconut source)
    "lookupAuth",  #171 (line in Coconut source)
    "lookupRaw",  #172 (line in Coconut source)
    "lookupRawCtl",  #173 (line in Coconut source)
    "lookupRawCtlRecv",  #174 (line in Coconut source)
    "fromDNSMessage"]  #175 (line in Coconut source)
