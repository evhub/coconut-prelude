#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb8773f99

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Network/DNS/Lookup.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.DNS.Lookup (the dns package): looking up names.

    from prelude.Network.DNS import (
        defaultResolvConf, lookupA, makeResolvSeed, withResolver
    )

    @do
    async def main() -> IO[Unit]:
        seed = await makeResolvSeed(defaultResolvConf)
        return withResolver(seed, lookupA$(?, "example.com")).__bind__(print)

An answer without any records is a Right of an empty list, and a name that
isn't there is a Left(NameError_()).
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.base.classes import asTypeOf  #19 (line in Coconut source)
from prelude.base.do_notation import do  #20 (line in Coconut source)
from prelude.base.foldable import mapM  #21 (line in Coconut source)
from prelude.base.foldable import sequenceA  #21 (line in Coconut source)
from prelude.base.io import IO  #22 (line in Coconut source)
from prelude.base.types import Either  #23 (line in Coconut source)
from prelude.base.types import Left  #23 (line in Coconut source)
from prelude.base.types import Right  #23 (line in Coconut source)
from prelude.Data.IP import IPv4  #24 (line in Coconut source)
from prelude.Data.IP import IPv6  #24 (line in Coconut source)
from prelude.Data.String import fromString  #25 (line in Coconut source)
from prelude.Network.DNS.LookupRaw import lookup  #26 (line in Coconut source)
from prelude.Network.DNS.LookupRaw import lookupAuth  #26 (line in Coconut source)
from prelude.Network.DNS.Resolver import Entry  #27 (line in Coconut source)
from prelude.Network.DNS.Resolver import Resolver  #27 (line in Coconut source)
from prelude.Network.DNS.Types import A  #28 (line in Coconut source)
from prelude.Network.DNS.Types import AAAA  #28 (line in Coconut source)
from prelude.Network.DNS.Types import DNSError  #28 (line in Coconut source)
from prelude.Network.DNS.Types import Domain  #28 (line in Coconut source)
from prelude.Network.DNS.Types import MX  #28 (line in Coconut source)
from prelude.Network.DNS.Types import Mailbox  #28 (line in Coconut source)
from prelude.Network.DNS.Types import NS  #28 (line in Coconut source)
from prelude.Network.DNS.Types import PTR  #28 (line in Coconut source)
from prelude.Network.DNS.Types import RD_A  #28 (line in Coconut source)
from prelude.Network.DNS.Types import RD_AAAA  #28 (line in Coconut source)
from prelude.Network.DNS.Types import RD_MX  #28 (line in Coconut source)
from prelude.Network.DNS.Types import RD_NS  #28 (line in Coconut source)
from prelude.Network.DNS.Types import RD_PTR  #28 (line in Coconut source)
from prelude.Network.DNS.Types import RD_SOA  #28 (line in Coconut source)
from prelude.Network.DNS.Types import RD_SRV  #28 (line in Coconut source)
from prelude.Network.DNS.Types import RD_TXT  #28 (line in Coconut source)
from prelude.Network.DNS.Types import SOA  #28 (line in Coconut source)
from prelude.Network.DNS.Types import SRV  #28 (line in Coconut source)
from prelude.Network.DNS.Types import TXT  #28 (line in Coconut source)
from prelude.Network.DNS.Types import UnexpectedRDATA  #28 (line in Coconut source)


#: IO (Either DNSError [a])
_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #53 (line in Coconut source)
if TYPE_CHECKING:  #53 (line in Coconut source)
    _Found = _coconut.TypeAliasType("_Found", 'IO[Either[DNSError, T.List[_coconut_typevar_X_0]]]', type_params=(_coconut_typevar_X_0,))  # type: _coconut.typing.TypeAlias  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    _Found = _coconut_type_alias('_Found', 'IO[Either[DNSError, T.List[_coconut_typevar_X_0]]]', _coconut.globals(), None, None, (_coconut_typevar_X_0,))  #53 (line in Coconut source)



@_coconut_tco  #56 (line in Coconut source)
def _only(  #56 (line in Coconut source)
    kind: T.Any,  #57 (line in Coconut source)
    convert: _coconut.typing.Callable[[T.Any], T.Any],  #58 (line in Coconut source)
    entry: Entry  #59 (line in Coconut source)
    ) -> Either[DNSError, T.Any]:  #60 (line in Coconut source)
    """The records of an answer, which should all be of the same kind."""  #61 (line in Coconut source)
    return _coconut_tail_call_of(entry.__bind__)(  #62 (line in Coconut source)
        lambda rds: (  #63 (line in Coconut source)
            Right([convert(rd) for rd in rds])  #64 (line in Coconut source)
            if all(((isinstance)(rd, kind) for rd in rds))  #65 (line in Coconut source)
            else Left(UnexpectedRDATA())))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_only)  #56 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def lookupA(resolver: Resolver, dom: Domain) -> _Found[IPv4]:  #71 (line in Coconut source)
    """lookupA :: Resolver -> Domain -> IO (Either DNSError [IPv4])"""  #72 (line in Coconut source)
    return _coconut_tail_call_of(lookup(resolver, dom, A).__fmap__)(_coconut_lambda_partial(_only, RD_A, ((lambda _coconut_obj: _coconut_obj.address) if TYPE_CHECKING else _coconut.operator.attrgetter("address"))))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupA)  #71 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def lookupAAAA(resolver: Resolver, dom: Domain) -> _Found[IPv6]:  #76 (line in Coconut source)
    """lookupAAAA :: Resolver -> Domain -> IO (Either DNSError [IPv6])"""  #77 (line in Coconut source)
    return _coconut_tail_call_of(lookup(resolver, dom, AAAA).__fmap__)(_coconut_lambda_partial(_only, RD_AAAA, ((lambda _coconut_obj: _coconut_obj.address) if TYPE_CHECKING else _coconut.operator.attrgetter("address"))))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupAAAA)  #76 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def lookupMX(resolver: Resolver, dom: Domain) -> _Found[(_coconut.typing.Tuple[Domain, int])]:  #81 (line in Coconut source)
    """
    lookupMX :: Resolver -> Domain -> IO (Either DNSError [(Domain, Int)])
    -- where its mail goes, and in which order to try them: from the lowest number
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(lookup(resolver, dom, MX).__fmap__)(_coconut_lambda_partial(_only, RD_MX, lambda rd: (rd.exchange, rd.preference)))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupMX)  #81 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def lookupAviaMX(resolver: Resolver, dom: Domain) -> _Found[IPv4]:  #89 (line in Coconut source)
    """
    lookupAviaMX :: Resolver -> Domain -> IO (Either DNSError [IPv4])
    -- the addresses of where its mail goes
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(_via_mx)(resolver, dom, _coconut_partial(lookupA, resolver))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupAviaMX)  #89 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def lookupAAAAviaMX(resolver: Resolver, dom: Domain) -> _Found[IPv6]:  #97 (line in Coconut source)
    """lookupAAAAviaMX :: Resolver -> Domain -> IO (Either DNSError [IPv6])"""  #98 (line in Coconut source)
    return _coconut_tail_call_of(_via_mx)(resolver, dom, _coconut_partial(lookupAAAA, resolver))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupAAAAviaMX)  #97 (line in Coconut source)


@do  #102 (line in Coconut source)
@_coconut_lazy_annotated  #103 (line in Coconut source)
async def _via_mx(  #103 (line in Coconut source)
    resolver: Resolver,  #104 (line in Coconut source)
    dom: Domain,  #105 (line in Coconut source)
    func: _coconut.typing.Callable[[Domain], _Found[T.Any]]  #106 (line in Coconut source)
    ) -> _Found[T.Any]:  #107 (line in Coconut source)
    _coconut_case_match_to_0 = await lookupMX(resolver, dom)  #108 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #109 (line in Coconut source)
    if TYPE_CHECKING:  #109 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #109 (line in Coconut source)
        _coconut_match_set_name_hosts = _coconut.unmatched  #109 (line in Coconut source)
        hosts = _coconut.unmatched  #109 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #109 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #109 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #109 (line in Coconut source)
            _coconut_match_set_name_hosts = _coconut_match_temp_0[0]  #109 (line in Coconut source)
            _coconut_case_match_check_0 = True  #109 (line in Coconut source)
    if _coconut_case_match_check_0:  #109 (line in Coconut source)
        hosts = _coconut_match_set_name_hosts  #109 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #109 (line in Coconut source)
        found = await mapM(func, [host for host, _ in hosts])  #110 (line in Coconut source)
        return IO.__pure__(  #111 (line in Coconut source)
            asTypeOf(sequenceA(found), Right(())).__fmap__(_coconut_base_compose(flatten, (list, 0, False))))  #112 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #114 (line in Coconut source)
        if TYPE_CHECKING:  #114 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #114 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #114 (line in Coconut source)
            err = _coconut.unmatched  #114 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #114 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #114 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #114 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_1[0]  #114 (line in Coconut source)
                _coconut_case_match_check_0 = True  #114 (line in Coconut source)
        if _coconut_case_match_check_0:  #114 (line in Coconut source)
            err = _coconut_match_set_name_err  #114 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #114 (line in Coconut source)
            return IO.__pure__(Left(err))  #115 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #108 (line in Coconut source)
        if TYPE_CHECKING:  #108 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #108 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #108 (line in Coconut source)
                _coconut.match_already_handled()  #108 (line in Coconut source)
            else:  #108 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #108 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #108 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def lookupNS(resolver: Resolver, dom: Domain) -> _Found[Domain]:  #118 (line in Coconut source)
    """
    lookupNS :: Resolver -> Domain -> IO (Either DNSError [Domain])
    -- its zone's servers
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(lookup(resolver, dom, NS).__fmap__)(_coconut_lambda_partial(_only, RD_NS, ((lambda _coconut_obj: _coconut_obj.name) if TYPE_CHECKING else _coconut.operator.attrgetter("name"))))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupNS)  #118 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def lookupNSAuth(resolver: Resolver, dom: Domain) -> _Found[Domain]:  #126 (line in Coconut source)
    """
    lookupNSAuth :: Resolver -> Domain -> IO (Either DNSError [Domain])
    -- the servers to ask instead, according to one that isn't the zone's own, such
    --  as that of the zone above it
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(lookupAuth(resolver, dom, NS).__fmap__)(_coconut_lambda_partial(_only, RD_NS, ((lambda _coconut_obj: _coconut_obj.name) if TYPE_CHECKING else _coconut.operator.attrgetter("name"))))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupNSAuth)  #126 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def lookupTXT(resolver: Resolver, dom: Domain) -> _Found[bytes]:  #135 (line in Coconut source)
    """lookupTXT :: Resolver -> Domain -> IO (Either DNSError [ByteString])"""  #136 (line in Coconut source)
    return _coconut_tail_call_of(lookup(resolver, dom, TXT).__fmap__)(_coconut_lambda_partial(_only, RD_TXT, ((lambda _coconut_obj: _coconut_obj.text) if TYPE_CHECKING else _coconut.operator.attrgetter("text"))))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupTXT)  #135 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def lookupSOA(  #140 (line in Coconut source)
    resolver: Resolver,  #141 (line in Coconut source)
    dom: Domain  #142 (line in Coconut source)
    ) -> _Found[(_coconut.typing.Tuple[Domain, Mailbox, int, int, int, int, int])]:  #143 (line in Coconut source)
    """
    lookupSOA :: Resolver -> Domain -> IO (Either DNSError [(Domain, Mailbox, Word32, Word32, Word32, Word32, Word32)])
    -- the main server, who is responsible, the serial number, and the seconds until
    --  another server should look for changes, try that again, and give up, and for
    --  which it can be kept that a name isn't there
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(lookup(resolver, dom, SOA).__fmap__)(_coconut_partial(_only, RD_SOA, tuple))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupSOA)  #140 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def lookupPTR(resolver: Resolver, dom: Domain) -> _Found[Domain]:  #153 (line in Coconut source)
    """
    lookupPTR :: Resolver -> Domain -> IO (Either DNSError [Domain])
    -- lookupPTR(resolver, "1.2.0.192.in-addr.arpa")
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(lookup(resolver, dom, PTR).__fmap__)(_coconut_lambda_partial(_only, RD_PTR, ((lambda _coconut_obj: _coconut_obj.name) if TYPE_CHECKING else _coconut.operator.attrgetter("name"))))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupPTR)  #153 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def lookupRDNS(resolver: Resolver, ip: str) -> _Found[Domain]:  #161 (line in Coconut source)
    """
    lookupRDNS :: Resolver -> Domain -> IO (Either DNSError [Domain])
    -- the names of an address: lookupRDNS(resolver, "192.0.2.1"). (Haskell's is only
    --  for IPv4)
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(lookupPTR)(resolver, _reversed_name(ip))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupRDNS)  #161 (line in Coconut source)


def _reversed_name(ip: str) -> Domain:  #170 (line in Coconut source)
    return (((".".join((reversed)(ip.split(".")))) + (".in-addr.arpa"))  #171 (line in Coconut source)
        if ":" not in ip  #172 (line in Coconut source)
        else f"{'.'.join(reversed(f'{fromString(ip, IPv6).word:032x}'))}.ip6.arpa")  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reversed_name)  #170 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def lookupSRV(resolver: Resolver, dom: Domain) -> _Found[(_coconut.typing.Tuple[int, int, int, Domain])]:  #177 (line in Coconut source)
    """
    lookupSRV :: Resolver -> Domain -> IO (Either DNSError [(Word16, Word16, Word16, Domain)])
    -- where a service is, as in lookupSRV(resolver, "_sip._tcp.example.com"): the
    --  priority (the lowest is first), the weight among those with the same priority, the
    --  port, and the host
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(lookup(resolver, dom, SRV).__fmap__)(_coconut_partial(_only, RD_SRV, tuple))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupSRV)  #177 (line in Coconut source)


__all__ = [  #187 (line in Coconut source)
    "lookupA",  #188 (line in Coconut source)
    "lookupAAAA",  #189 (line in Coconut source)
    "lookupMX",  #190 (line in Coconut source)
    "lookupAviaMX",  #191 (line in Coconut source)
    "lookupAAAAviaMX",  #192 (line in Coconut source)
    "lookupNS",  #193 (line in Coconut source)
    "lookupNSAuth",  #194 (line in Coconut source)
    "lookupTXT",  #195 (line in Coconut source)
    "lookupSOA",  #196 (line in Coconut source)
    "lookupPTR",  #197 (line in Coconut source)
    "lookupRDNS",  #198 (line in Coconut source)
    "lookupSRV"]  #199 (line in Coconut source)
