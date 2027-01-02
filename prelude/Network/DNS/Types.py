#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x36824337

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Network/DNS/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.DNS.Types (the dns package): messages, and what's in them.

A Domain is a str in the form that's written in zones' files, whose special
characters are escaped: a dot that's in a label is \\., and a byte that can't be
printed is \\ and three digits. In the names that come from a server, there's
always a dot at the end. A Mailbox is a Domain with an @ after its first label.

Haskell's constants (A, NoErr, NSID, ...) are values here too, but the
constructors of sum types are called: FlagSet(), QR_Query(), NameError_().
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)
from base64 import b32encode  #14 (line in Coconut source)
from base64 import b64encode  #14 (line in Coconut source)
from datetime import datetime  #15 (line in Coconut source)
from datetime import timedelta  #15 (line in Coconut source)

from prelude.base.deriving import Bounded  #17 (line in Coconut source)
from prelude.base.deriving import Enum  #17 (line in Coconut source)
from prelude.base.deriving import Ord  #17 (line in Coconut source)
from prelude.base.deriving import deriving  #17 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import maybe  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.Data.CaseInsensitive import CI  #19 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #20 (line in Coconut source)
from prelude.Data.IP import IPv4  #21 (line in Coconut source)
from prelude.Data.IP import IPv6  #21 (line in Coconut source)


#: type Domain = ByteString
if TYPE_CHECKING:  #25 (line in Coconut source)
    Domain = _coconut.TypeAliasType("Domain", 'str')  # type: _coconut.typing.TypeAlias  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    Domain = _coconut_type_alias('Domain', 'str', _coconut.globals())  #25 (line in Coconut source)


#: type Mailbox = ByteString
if TYPE_CHECKING:  #28 (line in Coconut source)
    Mailbox = _coconut.TypeAliasType("Mailbox", 'str')  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    Mailbox = _coconut_type_alias('Mailbox', 'str', _coconut.globals())  #28 (line in Coconut source)


# Types of records:


@deriving(Ord)  #33 (line in Coconut source)
class TYPE(_coconut.NamedTuple("TYPE", [("fromTYPE", 'int')])):  #34 (line in Coconut source)
    """
    newtype TYPE = TYPE { fromTYPE :: Word16 }
    -- a type of record: the ones that have names here, or any other number
    """  #38 (line in Coconut source)

    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('fromTYPE',)  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        fromTYPE: int  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fromTYPE,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

    def __show__(self) -> str:  #40 (line in Coconut source)
        return (f"TYPE{self.fromTYPE}" if (__coconut_none_coalesce_0__ := _type_names.get(self.fromTYPE)) is None else __coconut_none_coalesce_0__)  #40 (line in Coconut source)


    @_coconut_tco  #42 (line in Coconut source)
    def __repr__(self) -> str:  #42 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #42 (line in Coconut source)


    #: toTYPE :: Word16 -> TYPE

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fromTYPE',))  #42 (line in Coconut source)

toTYPE = TYPE  #46 (line in Coconut source)

#: A :: TYPE -- an IPv4 address
A: TYPE = TYPE(1)  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)
#: NS :: TYPE -- a name server
NS: TYPE = TYPE(2)  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)
#: CNAME :: TYPE -- an alias
CNAME: TYPE = TYPE(5)  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)
#: SOA :: TYPE -- where a zone's authority starts
SOA: TYPE = TYPE(6)  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)
#: NULL :: TYPE -- anything, for experiments (RFC 1035)
NULL: TYPE = TYPE(10)  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)
#: PTR :: TYPE -- a pointer to a name
PTR: TYPE = TYPE(12)  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)
#: MX :: TYPE -- where mail goes
MX: TYPE = TYPE(15)  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)
#: TXT :: TYPE -- text
TXT: TYPE = TYPE(16)  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)
#: RP :: TYPE -- who is responsible (RFC 1183)
RP: TYPE = TYPE(17)  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)
#: AAAA :: TYPE -- an IPv6 address
AAAA: TYPE = TYPE(28)  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)
#: SRV :: TYPE -- where a service is (RFC 2782)
SRV: TYPE = TYPE(33)  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)
#: DNAME :: TYPE -- an alias of everything below (RFC 6672)
DNAME: TYPE = TYPE(39)  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)
#: OPT :: TYPE -- EDNS's options (RFC 6891)
OPT: TYPE = TYPE(41)  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)
#: DS :: TYPE -- who signs a zone (RFC 4034)
DS: TYPE = TYPE(43)  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)
#: RRSIG :: TYPE -- a signature (RFC 4034)
RRSIG: TYPE = TYPE(46)  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)
#: NSEC :: TYPE -- the next name (RFC 4034)
NSEC: TYPE = TYPE(47)  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)
#: DNSKEY :: TYPE -- a zone's key (RFC 4034)
DNSKEY: TYPE = TYPE(48)  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)
#: NSEC3 :: TYPE -- the next name's hash (RFC 5155)
NSEC3: TYPE = TYPE(50)  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)
#: NSEC3PARAM :: TYPE -- how names are hashed (RFC 5155)
NSEC3PARAM: TYPE = TYPE(51)  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)
#: TLSA :: TYPE -- a service's certificate (RFC 6698)
TLSA: TYPE = TYPE(52)  #87 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #87 (line in Coconut source)
#: CDS :: TYPE -- a child's DS (RFC 7344)
CDS: TYPE = TYPE(59)  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)
#: CDNSKEY :: TYPE -- a child's DNSKEY (RFC 7344)
CDNSKEY: TYPE = TYPE(60)  #91 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)
#: CSYNC :: TYPE -- what a child wants its parent to have (RFC 7477)
CSYNC: TYPE = TYPE(62)  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)
#: AXFR :: TYPE -- a whole zone (RFC 5936)
AXFR: TYPE = TYPE(252)  #95 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #95 (line in Coconut source)
#: ANY :: TYPE -- every record there is
ANY: TYPE = TYPE(255)  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)
#: CAA :: TYPE -- which authorities may make certificates (RFC 6844)
CAA: TYPE = TYPE(257)  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)

_type_names: T.Dict[int, str] = {  #101 (line in Coconut source)
    1: "A",  #102 (line in Coconut source)
    2: "NS",  #103 (line in Coconut source)
    5: "CNAME",  #104 (line in Coconut source)
    6: "SOA",  #105 (line in Coconut source)
    10: "NULL",  #106 (line in Coconut source)
    12: "PTR",  #107 (line in Coconut source)
    15: "MX",  #108 (line in Coconut source)
    16: "TXT",  #109 (line in Coconut source)
    17: "RP",  #110 (line in Coconut source)
    28: "AAAA",  #111 (line in Coconut source)
    33: "SRV",  #112 (line in Coconut source)
    39: "DNAME",  #113 (line in Coconut source)
    41: "OPT",  #114 (line in Coconut source)
    43: "DS",  #115 (line in Coconut source)
    46: "RRSIG",  #116 (line in Coconut source)
    47: "NSEC",  #117 (line in Coconut source)
    48: "DNSKEY",  #118 (line in Coconut source)
    50: "NSEC3",  #119 (line in Coconut source)
    51: "NSEC3PARAM",  #120 (line in Coconut source)
    52: "TLSA",  #121 (line in Coconut source)
    59: "CDS",  #122 (line in Coconut source)
    60: "CDNSKEY",  #123 (line in Coconut source)
    62: "CSYNC",  #124 (line in Coconut source)
    252: "AXFR",  #125 (line in Coconut source)
    255: "ANY",  #126 (line in Coconut source)
    257: "CAA"}  #127 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)

# Results:


class RCODE(_coconut.NamedTuple("RCODE", [("fromRCODE", 'int')])):  #133 (line in Coconut source)
    """
    newtype RCODE = RCODE { fromRCODE :: Word16 }
    -- what a response says about how it went
    """  #137 (line in Coconut source)

    __slots__ = ()  #133 (line in Coconut source)
    _coconut_is_data = True  #133 (line in Coconut source)
    __match_args__ = ('fromRCODE',)  #133 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #133 (line in Coconut source)
    def __eq__(self, other):  #133 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #133 (line in Coconut source)
    def __hash__(self):  #133 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #133 (line in Coconut source)
    if not TYPE_CHECKING:  #133 (line in Coconut source)
        fromRCODE: int  #133 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #133 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #133 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #133 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #133 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fromRCODE,) = _coconut.data_field_getters(1)  #133 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #133 (line in Coconut source)

    def __show__(self) -> str:  #139 (line in Coconut source)
        return ((f"RCODE {self.fromRCODE}" if (__coconut_none_coalesce_1__ := _rcode_names.get(self.fromRCODE)) is None else __coconut_none_coalesce_1__))  #140 (line in Coconut source)


    @_coconut_tco  #143 (line in Coconut source)
    def __repr__(self) -> str:  #143 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #143 (line in Coconut source)


    def __fromEnum__(self) -> int:  #145 (line in Coconut source)
        return self.fromRCODE  #145 (line in Coconut source)


    @staticmethod  #147 (line in Coconut source)
    def __toEnum__(n: int) -> RCODE:  #148 (line in Coconut source)
        return RCODE(n)  #148 (line in Coconut source)


    #: toRCODE :: Word16 -> RCODE

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fromRCODE',))  #148 (line in Coconut source)

toRCODE = RCODE  #152 (line in Coconut source)

#: NoErr :: RCODE -- it all went well
NoErr: RCODE = RCODE(0)  #155 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #155 (line in Coconut source)
#: FormatErr :: RCODE -- the server couldn't read the question
FormatErr: RCODE = RCODE(1)  #157 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #157 (line in Coconut source)
#: ServFail :: RCODE -- something is wrong with the server
ServFail: RCODE = RCODE(2)  #159 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #159 (line in Coconut source)
#: NameErr :: RCODE -- there's no such name
NameErr: RCODE = RCODE(3)  #161 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #161 (line in Coconut source)
#: NotImpl :: RCODE -- the server can't do that
NotImpl: RCODE = RCODE(4)  #163 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #163 (line in Coconut source)
#: Refused :: RCODE -- the server won't do that
Refused: RCODE = RCODE(5)  #165 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #165 (line in Coconut source)
#: YXDomain :: RCODE -- a name is there that shouldn't be
YXDomain: RCODE = RCODE(6)  #167 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #167 (line in Coconut source)
#: YXRRSet :: RCODE -- records are there that shouldn't be
YXRRSet: RCODE = RCODE(7)  #169 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #169 (line in Coconut source)
#: NXRRSet :: RCODE -- records that should be there aren't
NXRRSet: RCODE = RCODE(8)  #171 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #171 (line in Coconut source)
#: NotAuth :: RCODE -- the server isn't the zone's, or nobody that may do that asked
NotAuth: RCODE = RCODE(9)  #173 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #173 (line in Coconut source)
#: NotZone :: RCODE -- a name isn't in the zone
NotZone: RCODE = RCODE(10)  #175 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #175 (line in Coconut source)
#: BadVers :: RCODE -- no such version of EDNS, or a bad signature
BadVers: RCODE = RCODE(16)  #177 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #177 (line in Coconut source)
#: BadKey :: RCODE
BadKey: RCODE = RCODE(17)  #179 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #179 (line in Coconut source)
#: BadTime :: RCODE
BadTime: RCODE = RCODE(18)  #181 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #181 (line in Coconut source)
#: BadMode :: RCODE
BadMode: RCODE = RCODE(19)  #183 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #183 (line in Coconut source)
#: BadName :: RCODE
BadName: RCODE = RCODE(20)  #185 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #185 (line in Coconut source)
#: BadAlg :: RCODE
BadAlg: RCODE = RCODE(21)  #187 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #187 (line in Coconut source)
#: BadTrunc :: RCODE
BadTrunc: RCODE = RCODE(22)  #189 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #189 (line in Coconut source)
#: BadCookie :: RCODE
BadCookie: RCODE = RCODE(23)  #191 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #191 (line in Coconut source)
#: BadRCODE :: RCODE -- a message whose EDNS makes no sense: no server sends this
BadRCODE: RCODE = RCODE(0x1001)  #193 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #193 (line in Coconut source)

_rcode_names: T.Dict[int, str] = {  #195 (line in Coconut source)
    0: "NoError",  #196 (line in Coconut source)
    1: "FormErr",  #197 (line in Coconut source)
    2: "ServFail",  #198 (line in Coconut source)
    3: "NXDomain",  #199 (line in Coconut source)
    4: "NotImp",  #200 (line in Coconut source)
    5: "Refused",  #201 (line in Coconut source)
    6: "YXDomain",  #202 (line in Coconut source)
    7: "YXRRSet",  #203 (line in Coconut source)
    9: "NotAuth",  #204 (line in Coconut source)
    10: "NotZone",  #205 (line in Coconut source)
    16: "BadVers",  #206 (line in Coconut source)
    17: "BadKey",  #207 (line in Coconut source)
    18: "BadTime",  #208 (line in Coconut source)
    19: "BadMode",  #209 (line in Coconut source)
    20: "BadName",  #210 (line in Coconut source)
    21: "BadAlg",  #211 (line in Coconut source)
    22: "BadTrunc",  #212 (line in Coconut source)
    23: "BadCookie"}  #213 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #195 (line in Coconut source)

# What can go wrong:


class DNSError(Exception):  #219 (line in Coconut source)
    """
    data DNSError = SequenceNumberMismatch | QuestionMismatch | ...
    -- each constructor is a class of its own
    """  #223 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #225 (line in Coconut source)
        return (type(self) is type(other) and self.args == T.cast(DNSError, other).args)  #226 (line in Coconut source)


    def __hash__(self) -> int:  #229 (line in Coconut source)
        return hash((type(self), self.args))  #229 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #229 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #229 (line in Coconut source)

class SequenceNumberMismatch(DNSError):  #232 (line in Coconut source)
    """The response's number isn't the question's: maybe a delayed answer, or a forged one."""  #233 (line in Coconut source)


class QuestionMismatch(DNSError):  #236 (line in Coconut source)
    """The response's question isn't the one that was asked."""  #237 (line in Coconut source)


class InvalidAXFRLookup(DNSError):  #240 (line in Coconut source)
    """A whole zone can't be looked up like a name."""  #241 (line in Coconut source)


class RetryLimitExceeded(DNSError):  #244 (line in Coconut source)
    """The server didn't answer, however often it was asked."""  #245 (line in Coconut source)


class TimeoutExpired(DNSError):  #248 (line in Coconut source)
    """The server didn't answer over TCP in time."""  #249 (line in Coconut source)


class UnexpectedRDATA(DNSError):  #252 (line in Coconut source)
    """An answer has something else than its type says."""  #253 (line in Coconut source)


class IllegalDomain(DNSError):  #256 (line in Coconut source)
    """A domain that nobody should ask for, such as one without any dots."""  #257 (line in Coconut source)


class FormatError(DNSError):  #260 (line in Coconut source)
    """The server couldn't read the question."""  #261 (line in Coconut source)


class ServerFailure(DNSError):  #264 (line in Coconut source)
    """Something is wrong with the server."""  #265 (line in Coconut source)


class NameError_(DNSError):  #268 (line in Coconut source)
    """NameError: there's no such name."""  #269 (line in Coconut source)


class NotImplemented_(DNSError):  #272 (line in Coconut source)
    """NotImplemented: the server can't do that."""  #273 (line in Coconut source)


class OperationRefused(DNSError):  #276 (line in Coconut source)
    """The server won't do that."""  #277 (line in Coconut source)


class BadOptRecord(DNSError):  #280 (line in Coconut source)
    """The server doesn't know this version of EDNS."""  #281 (line in Coconut source)


class BadConfiguration(DNSError):  #284 (line in Coconut source)
    """There are no servers to ask."""  #285 (line in Coconut source)


class NetworkFailure(DNSError):  #288 (line in Coconut source)
    """NetworkFailure IOException: the network didn't work."""  #289 (line in Coconut source)

    def __init__(self, error: OSError) -> None:  #291 (line in Coconut source)
        super().__init__(error)  #292 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #294 (line in Coconut source)
        # (exceptions are only the same as themselves in Python)
        return (_coconut.isinstance)(other, NetworkFailure) and str(self) == str(other)  #296 (line in Coconut source)


    def __hash__(self) -> int:  #298 (line in Coconut source)
        return hash(str(self))  #298 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #298 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #298 (line in Coconut source)

class DecodeError(DNSError):  #301 (line in Coconut source)
    """DecodeError String: the message isn't one."""  #302 (line in Coconut source)

    def __init__(self, message: str) -> None:  #304 (line in Coconut source)
        super().__init__(message)  #305 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #305 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #305 (line in Coconut source)

class UnknownDNSError(DNSError):  #308 (line in Coconut source)
    """The server says something that isn't in this list."""  #309 (line in Coconut source)


# EDNS:


@deriving(Ord)  #315 (line in Coconut source)
class OptCode(_coconut.NamedTuple("OptCode", [("fromOptCode", 'int')])):  #316 (line in Coconut source)
    """
    newtype OptCode = OptCode { fromOptCode :: Word16 }
    -- the number of an option of EDNS
    """  #320 (line in Coconut source)

    __slots__ = ()  #316 (line in Coconut source)
    _coconut_is_data = True  #316 (line in Coconut source)
    __match_args__ = ('fromOptCode',)  #316 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #316 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #316 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #316 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #316 (line in Coconut source)
    def __eq__(self, other):  #316 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #316 (line in Coconut source)
    def __hash__(self):  #316 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #316 (line in Coconut source)
    if not TYPE_CHECKING:  #316 (line in Coconut source)
        fromOptCode: int  #316 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #316 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #316 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #316 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #316 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fromOptCode,) = _coconut.data_field_getters(1)  #316 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #316 (line in Coconut source)

    def __show__(self) -> str:  #322 (line in Coconut source)
        return ((f"OptCode{self.fromOptCode}" if (__coconut_none_coalesce_2__ := _option_names.get(self.fromOptCode)) is None else __coconut_none_coalesce_2__))  #323 (line in Coconut source)


    @_coconut_tco  #326 (line in Coconut source)
    def __repr__(self) -> str:  #326 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #326 (line in Coconut source)


    #: toOptCode :: Word16 -> OptCode

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fromOptCode',))  #326 (line in Coconut source)

toOptCode = OptCode  #330 (line in Coconut source)

#: NSID :: OptCode -- which server it is (RFC 5001)
NSID: OptCode = OptCode(3)  #333 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #333 (line in Coconut source)
#: DAU :: OptCode -- the algorithms that are understood (RFC 6975)
DAU: OptCode = OptCode(5)  #335 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #335 (line in Coconut source)
#: DHU :: OptCode
DHU: OptCode = OptCode(6)  #337 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #337 (line in Coconut source)
#: N3U :: OptCode
N3U: OptCode = OptCode(7)  #339 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #339 (line in Coconut source)
#: ClientSubnet :: OptCode -- where the client is (RFC 7871)
ClientSubnet: OptCode = OptCode(8)  #341 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #341 (line in Coconut source)

_option_names: T.Dict[int, str] = {  #343 (line in Coconut source)
    3: "NSID",  #344 (line in Coconut source)
    5: "DAU",  #345 (line in Coconut source)
    6: "DHU",  #346 (line in Coconut source)
    7: "N3U",  #347 (line in Coconut source)
    8: "ClientSubnet"}  #348 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #343 (line in Coconut source)


class _coconut_union_OData(_coconut.union_base):  #352 (line in Coconut source)
    """
    data OData
    -- an option of EDNS. A subnet that isn't as it should be (too few bytes, or too
    --  many, or bits that should be zeros) is an OD_ECSgeneric
    """  #357 (line in Coconut source)
    __slots__ = ()  #352 (line in Coconut source)
    if TYPE_CHECKING:  #352 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[OD_NSID], _coconut.typing.Type[OD_DAU], _coconut.typing.Type[OD_DHU], _coconut.typing.Type[OD_N3U], _coconut.typing.Type[OD_ClientSubnet], _coconut.typing.Type[OD_ECSgeneric], _coconut.typing.Type[UnknownOData]], ...]]'  #352 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_OData]]'  #352 (line in Coconut source)
    else:  #352 (line in Coconut source)
        _coconut_union_variants = ('OD_NSID', 'OD_DAU', 'OD_DHU', 'OD_N3U', 'OD_ClientSubnet', 'OD_ECSgeneric', 'UnknownOData')  #352 (line in Coconut source)

    @_coconut_tco  #373 (line in Coconut source)
    def __show__(self: OData) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #373 (line in Coconut source)
        return _coconut_tail_call_of(_show_option)(self)  #373 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #352 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_OData = _coconut.class_named(_coconut_py_str('OData'))(_coconut_union_OData)  #352 (line in Coconut source)
class OD_NSID(_coconut_union_OData, _coconut.NamedTuple("OD_NSID", [("nsid", 'bytes')]), _coconut.union_variant):  #358 (line in Coconut source)
    __slots__ = ()  #358 (line in Coconut source)
    _coconut_is_data = True  #358 (line in Coconut source)
    __match_args__ = ('nsid',)  #358 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #358 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #358 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #358 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #358 (line in Coconut source)
    def __eq__(self, other):  #358 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #358 (line in Coconut source)
    def __hash__(self):  #358 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #358 (line in Coconut source)
    if not TYPE_CHECKING:  #358 (line in Coconut source)
        nsid: bytes  #358 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #358 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #358 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #358 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #358 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #358 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (nsid,) = _coconut.data_field_getters(1)  #358 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #358 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('nsid',))  #358 (line in Coconut source)

class OD_DAU(_coconut_union_OData, _coconut.NamedTuple("OD_DAU", [("algorithms", '_coconut.typing.Sequence[int]')]), _coconut.union_variant):  #360 (line in Coconut source)
    __slots__ = ()  #360 (line in Coconut source)
    _coconut_is_data = True  #360 (line in Coconut source)
    __match_args__ = ('algorithms',)  #360 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #360 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #360 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #360 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #360 (line in Coconut source)
    def __eq__(self, other):  #360 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #360 (line in Coconut source)
    def __hash__(self):  #360 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #360 (line in Coconut source)
    if not TYPE_CHECKING:  #360 (line in Coconut source)
        algorithms: _coconut.typing.Sequence[int]  #360 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #360 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #360 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #360 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #360 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #360 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (algorithms,) = _coconut.data_field_getters(1)  #360 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #360 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('algorithms',))  #360 (line in Coconut source)

class OD_DHU(_coconut_union_OData, _coconut.NamedTuple("OD_DHU", [("algorithms", '_coconut.typing.Sequence[int]')]), _coconut.union_variant):  #362 (line in Coconut source)
    __slots__ = ()  #362 (line in Coconut source)
    _coconut_is_data = True  #362 (line in Coconut source)
    __match_args__ = ('algorithms',)  #362 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #362 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #362 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #362 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #362 (line in Coconut source)
    def __eq__(self, other):  #362 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #362 (line in Coconut source)
    def __hash__(self):  #362 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #362 (line in Coconut source)
    if not TYPE_CHECKING:  #362 (line in Coconut source)
        algorithms: _coconut.typing.Sequence[int]  #362 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #362 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #362 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #362 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #362 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #362 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (algorithms,) = _coconut.data_field_getters(1)  #362 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #362 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('algorithms',))  #362 (line in Coconut source)

class OD_N3U(_coconut_union_OData, _coconut.NamedTuple("OD_N3U", [("algorithms", '_coconut.typing.Sequence[int]')]), _coconut.union_variant):  #364 (line in Coconut source)
    __slots__ = ()  #364 (line in Coconut source)
    _coconut_is_data = True  #364 (line in Coconut source)
    __match_args__ = ('algorithms',)  #364 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #364 (line in Coconut source)
    def __eq__(self, other):  #364 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #364 (line in Coconut source)
    def __hash__(self):  #364 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #364 (line in Coconut source)
    if not TYPE_CHECKING:  #364 (line in Coconut source)
        algorithms: _coconut.typing.Sequence[int]  #364 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #364 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #364 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #364 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #364 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #364 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (algorithms,) = _coconut.data_field_getters(1)  #364 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #364 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('algorithms',))  #364 (line in Coconut source)

class OD_ClientSubnet(_coconut_union_OData, _coconut.NamedTuple("OD_ClientSubnet", [("srcBits", 'int'), ("scpBits", 'int'), ("address", '_coconut.typing.Union[IPv4, IPv6]')]), _coconut.union_variant):  #366 (line in Coconut source)
    __slots__ = ()  #366 (line in Coconut source)
    _coconut_is_data = True  #366 (line in Coconut source)
    __match_args__ = ('srcBits', 'scpBits', 'address')  #366 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #366 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #366 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #366 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #366 (line in Coconut source)
    def __eq__(self, other):  #366 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #366 (line in Coconut source)
    def __hash__(self):  #366 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #366 (line in Coconut source)
    if not TYPE_CHECKING:  #366 (line in Coconut source)
        srcBits: int  #366 (line in Coconut source)
        scpBits: int  #366 (line in Coconut source)
        address: _coconut.typing.Union[IPv4, IPv6]  #366 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #366 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #366 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #366 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #366 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #366 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (srcBits, scpBits, address,) = _coconut.data_field_getters(3)  #366 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #366 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('srcBits', 'scpBits', 'address'))  #366 (line in Coconut source)

class OD_ECSgeneric(_coconut_union_OData, _coconut.NamedTuple("OD_ECSgeneric", [("family", 'int'), ("srcBits", 'int'), ("scpBits", 'int'), ("address", 'bytes')]), _coconut.union_variant):  #368 (line in Coconut source)
    __slots__ = ()  #368 (line in Coconut source)
    _coconut_is_data = True  #368 (line in Coconut source)
    __match_args__ = ('family', 'srcBits', 'scpBits', 'address')  #368 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #368 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #368 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #368 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #368 (line in Coconut source)
    def __eq__(self, other):  #368 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #368 (line in Coconut source)
    def __hash__(self):  #368 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #368 (line in Coconut source)
    if not TYPE_CHECKING:  #368 (line in Coconut source)
        family: int  #368 (line in Coconut source)
        srcBits: int  #368 (line in Coconut source)
        scpBits: int  #368 (line in Coconut source)
        address: bytes  #368 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #368 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #368 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #368 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #368 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #368 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (family, srcBits, scpBits, address,) = _coconut.data_field_getters(4)  #368 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #368 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('family', 'srcBits', 'scpBits', 'address'))  #368 (line in Coconut source)

class UnknownOData(_coconut_union_OData, _coconut.NamedTuple("UnknownOData", [("code", 'int'), ("value", 'bytes')]), _coconut.union_variant):  #370 (line in Coconut source)
    __slots__ = ()  #370 (line in Coconut source)
    _coconut_is_data = True  #370 (line in Coconut source)
    __match_args__ = ('code', 'value')  #370 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #370 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #370 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #370 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #370 (line in Coconut source)
    def __eq__(self, other):  #370 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #370 (line in Coconut source)
    def __hash__(self):  #370 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #370 (line in Coconut source)
    if not TYPE_CHECKING:  #370 (line in Coconut source)
        code: int  #370 (line in Coconut source)
        value: bytes  #370 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #370 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #370 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #370 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #370 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #370 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (code, value,) = _coconut.data_field_getters(2)  #370 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #370 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('code', 'value'))  #370 (line in Coconut source)

if TYPE_CHECKING:  #352 (line in Coconut source)
    OData: _coconut.typing.TypeAlias = OD_NSID | OD_DAU | OD_DHU | OD_N3U | OD_ClientSubnet | OD_ECSgeneric | UnknownOData  #352 (line in Coconut source)
else:  #352 (line in Coconut source)
    _coconut_union_OData.__union_variants__ = (OD_NSID, OD_DAU, OD_DHU, OD_N3U, OD_ClientSubnet, OD_ECSgeneric, UnknownOData)  #352 (line in Coconut source)
    _coconut_union_OData.__union__ = _coconut_union_OData  #352 (line in Coconut source)
    OData = _coconut_union_OData  #352 (line in Coconut source)

if TYPE_CHECKING:  #376 (line in Coconut source)
    @_coconut_tco  #376 (line in Coconut source)
    def odataToOptCode(option: OData) -> OptCode:  #376 (line in Coconut source)
        """odataToOptCode :: OData -> OptCode"""  #376 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #376 (line in Coconut source)
            if _coconut.isinstance(option, OD_NSID) or _coconut.isinstance(option, OD_DAU) or _coconut.isinstance(option, OD_DHU) or _coconut.isinstance(option, OD_N3U) or _coconut.isinstance(option, OD_ClientSubnet) or _coconut.isinstance(option, OD_ECSgeneric) or _coconut.isinstance(option, UnknownOData):  #376 (line in Coconut source)
                pass  #376 (line in Coconut source)
            else:  #376 (line in Coconut source)
                _coconut.match_must_be_total(option)  #376 (line in Coconut source)
        if _coconut.isinstance(option, OD_NSID):  #379 (line in Coconut source)
            return NSID  #379 (line in Coconut source)
        if _coconut.isinstance(option, OD_DAU):  #380 (line in Coconut source)
            return DAU  #380 (line in Coconut source)
        if _coconut.isinstance(option, OD_DHU):  #381 (line in Coconut source)
            return DHU  #381 (line in Coconut source)
        if _coconut.isinstance(option, OD_N3U):  #382 (line in Coconut source)
            return N3U  #382 (line in Coconut source)
        if _coconut.isinstance(option, OD_ClientSubnet):  #383 (line in Coconut source)
            return ClientSubnet  #383 (line in Coconut source)
        if _coconut.isinstance(option, OD_ECSgeneric):  #384 (line in Coconut source)
            return ClientSubnet  #384 (line in Coconut source)
        if _coconut.isinstance(option, UnknownOData):  #385 (line in Coconut source)
            code = option.code  #385 (line in Coconut source)
            return OptCode(code)  #385 (line in Coconut source)


        raise _coconut.NotImplementedError  #376 (line in Coconut source)
else:  #376 (line in Coconut source)
    @_coconut_tco  #376 (line in Coconut source)
    @_coconut_match_params('1 option', {"option": 'OData', "return": 'OptCode'})  #376 (line in Coconut source)
    def odataToOptCode(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #376 (line in Coconut source)
        """odataToOptCode :: OData -> OptCode"""  #376 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #376 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #376 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #376 (line in Coconut source)
        if not _coconut_match_check_0:  #379 (line in Coconut source)
            if _coconut_match_args_len == 1:  #379 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #379 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, OD_NSID):  #379 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is OD_NSID and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, OD_NSID, 'OD_NSID', 1)  #379 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #379 (line in Coconut source)
                        if not _coconut_match_kwargs:  #379 (line in Coconut source)
                            _coconut_match_check_0 = True  #379 (line in Coconut source)
            if _coconut_match_check_0:  #379 (line in Coconut source)

                return NSID  #379 (line in Coconut source)

        if not _coconut_match_check_0:  #380 (line in Coconut source)
            if _coconut_match_args_len == 1:  #380 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #380 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, OD_DAU):  #380 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is OD_DAU and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, OD_DAU, 'OD_DAU', 1)  #380 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #380 (line in Coconut source)
                        if not _coconut_match_kwargs:  #380 (line in Coconut source)
                            _coconut_match_check_0 = True  #380 (line in Coconut source)
            if _coconut_match_check_0:  #380 (line in Coconut source)

                return DAU  #380 (line in Coconut source)

        if not _coconut_match_check_0:  #381 (line in Coconut source)
            if _coconut_match_args_len == 1:  #381 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #381 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, OD_DHU):  #381 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is OD_DHU and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, OD_DHU, 'OD_DHU', 1)  #381 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #381 (line in Coconut source)
                        if not _coconut_match_kwargs:  #381 (line in Coconut source)
                            _coconut_match_check_0 = True  #381 (line in Coconut source)
            if _coconut_match_check_0:  #381 (line in Coconut source)

                return DHU  #381 (line in Coconut source)

        if not _coconut_match_check_0:  #382 (line in Coconut source)
            if _coconut_match_args_len == 1:  #382 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #382 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, OD_N3U):  #382 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is OD_N3U and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, OD_N3U, 'OD_N3U', 1)  #382 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #382 (line in Coconut source)
                        if not _coconut_match_kwargs:  #382 (line in Coconut source)
                            _coconut_match_check_0 = True  #382 (line in Coconut source)
            if _coconut_match_check_0:  #382 (line in Coconut source)

                return N3U  #382 (line in Coconut source)

        if not _coconut_match_check_0:  #383 (line in Coconut source)
            if _coconut_match_args_len == 1:  #383 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #383 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, OD_ClientSubnet):  #383 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is OD_ClientSubnet and _coconut.len(_coconut_match_temp_8) == 3 else _coconut_match_data_fields(_coconut_match_temp_8, OD_ClientSubnet, 'OD_ClientSubnet', 3)  #383 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #383 (line in Coconut source)
                        if not _coconut_match_kwargs:  #383 (line in Coconut source)
                            _coconut_match_check_0 = True  #383 (line in Coconut source)
            if _coconut_match_check_0:  #383 (line in Coconut source)

                return ClientSubnet  #383 (line in Coconut source)

        if not _coconut_match_check_0:  #384 (line in Coconut source)
            if _coconut_match_args_len == 1:  #384 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #384 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, OD_ECSgeneric):  #384 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is OD_ECSgeneric and _coconut.len(_coconut_match_temp_10) == 4 else _coconut_match_data_fields(_coconut_match_temp_10, OD_ECSgeneric, 'OD_ECSgeneric', 4)  #384 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #384 (line in Coconut source)
                        if not _coconut_match_kwargs:  #384 (line in Coconut source)
                            _coconut_match_check_0 = True  #384 (line in Coconut source)
            if _coconut_match_check_0:  #384 (line in Coconut source)

                return ClientSubnet  #384 (line in Coconut source)

        if not _coconut_match_check_0:  #385 (line in Coconut source)
            if _coconut_match_args_len == 1:  #385 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #385 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, UnknownOData):  #385 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is UnknownOData and _coconut.len(_coconut_match_temp_12) == 2 else _coconut_match_data_fields(_coconut_match_temp_12, UnknownOData, 'UnknownOData', 2)  #385 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #385 (line in Coconut source)
                        _coconut_match_set_name_code = _coconut_match_temp_13[0]  #385 (line in Coconut source)
                        if not _coconut_match_kwargs:  #385 (line in Coconut source)
                            _coconut_match_check_0 = True  #385 (line in Coconut source)
            if _coconut_match_check_0:  #385 (line in Coconut source)
                code = _coconut_match_set_name_code  #385 (line in Coconut source)

                return _coconut_tail_call_of(OptCode)(code)  #385 (line in Coconut source)



        if _coconut_match_check_0 is False:  #376 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def odataToOptCode', _coconut_match_args, _coconut_match_kwargs)  #376 (line in Coconut source)




if TYPE_CHECKING:  #388 (line in Coconut source)
    def _show_option(option: OData) -> str:  #388 (line in Coconut source)

        if _coconut.isinstance(option, OD_NSID):  #390 (line in Coconut source)
            nsid = option.nsid  #390 (line in Coconut source)
            printable = "".join([chr(c) if 32 <= c < 127 else "?" for c in nsid])  #391 (line in Coconut source)
            return f"NSID {nsid.hex()};{printable}"  #392 (line in Coconut source)
        if _coconut.isinstance(option, OD_ClientSubnet):  #393 (line in Coconut source)
            _coconut_case_src_0 = option.srcBits  #393 (line in Coconut source)
            _coconut_case_scp_0 = option.scpBits  #393 (line in Coconut source)
            _coconut_case_address_0 = option.address  #393 (line in Coconut source)
            return f"{1 if (isinstance)(_coconut_case_address_0, IPv4) else 2} {_coconut_case_src_0} {_coconut_case_scp_0} {_coconut_case_address_0!r}"  #394 (line in Coconut source)
        if _coconut.isinstance(option, OD_ECSgeneric):  #395 (line in Coconut source)
            family = option.family  #395 (line in Coconut source)
            _coconut_case_src_1 = option.srcBits  #395 (line in Coconut source)
            _coconut_case_scp_1 = option.scpBits  #395 (line in Coconut source)
            _coconut_case_address_1 = option.address  #395 (line in Coconut source)
            return f"{family} {_coconut_case_src_1} {_coconut_case_scp_1} {_coconut_case_address_1.hex()}"  #396 (line in Coconut source)
        if _coconut.isinstance(option, UnknownOData):  #397 (line in Coconut source)
            code = option.code  #397 (line in Coconut source)
            value = option.value  #397 (line in Coconut source)
            return f"UnknownOData {code} {value.hex()}"  #397 (line in Coconut source)
        # (the lists of algorithms)
        return f"{odataToOptCode(option)!r} {','.join(_coconut.map(str, T.cast(T.Any, option).algorithms))}"  #400 (line in Coconut source)


else:  #388 (line in Coconut source)
    @_coconut_match_params('0 option', {"option": 'OData', "return": 'str'})  #388 (line in Coconut source)
    def _show_option(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #388 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #388 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #388 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #388 (line in Coconut source)
        if not _coconut_match_check_1:  #390 (line in Coconut source)
            if _coconut_match_args_len == 1:  #390 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #390 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, OD_NSID):  #390 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is OD_NSID and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, OD_NSID, 'OD_NSID', 1)  #390 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #390 (line in Coconut source)
                        _coconut_match_set_name_nsid = _coconut_match_temp_15[0]  #390 (line in Coconut source)
                        if not _coconut_match_kwargs:  #390 (line in Coconut source)
                            _coconut_match_check_1 = True  #390 (line in Coconut source)
            if _coconut_match_check_1:  #390 (line in Coconut source)
                nsid = _coconut_match_set_name_nsid  #390 (line in Coconut source)

                printable = "".join([chr(c) if 32 <= c < 127 else "?" for c in nsid])  #391 (line in Coconut source)
                return f"NSID {nsid.hex()};{printable}"  #392 (line in Coconut source)

        if not _coconut_match_check_1:  #393 (line in Coconut source)
            if _coconut_match_args_len == 1:  #393 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #393 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, OD_ClientSubnet):  #393 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is OD_ClientSubnet and _coconut.len(_coconut_match_temp_16) == 3 else _coconut_match_data_fields(_coconut_match_temp_16, OD_ClientSubnet, 'OD_ClientSubnet', 3)  #393 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #393 (line in Coconut source)
                        _coconut_match_set_name_src = _coconut_match_temp_17[0]  #393 (line in Coconut source)
                        _coconut_match_set_name_scp = _coconut_match_temp_17[1]  #393 (line in Coconut source)
                        _coconut_match_set_name_address = _coconut_match_temp_17[2]  #393 (line in Coconut source)
                        if not _coconut_match_kwargs:  #393 (line in Coconut source)
                            _coconut_match_check_1 = True  #393 (line in Coconut source)
            if _coconut_match_check_1:  #393 (line in Coconut source)
                src = _coconut_match_set_name_src  #393 (line in Coconut source)
                scp = _coconut_match_set_name_scp  #393 (line in Coconut source)
                address = _coconut_match_set_name_address  #393 (line in Coconut source)

                return f"{1 if (isinstance)(address, IPv4) else 2} {src} {scp} {address!r}"  #394 (line in Coconut source)

        if not _coconut_match_check_1:  #395 (line in Coconut source)
            if _coconut_match_args_len == 1:  #395 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #395 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, OD_ECSgeneric):  #395 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is OD_ECSgeneric and _coconut.len(_coconut_match_temp_18) == 4 else _coconut_match_data_fields(_coconut_match_temp_18, OD_ECSgeneric, 'OD_ECSgeneric', 4)  #395 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #395 (line in Coconut source)
                        _coconut_match_set_name_family = _coconut_match_temp_19[0]  #395 (line in Coconut source)
                        _coconut_match_set_name_src = _coconut_match_temp_19[1]  #395 (line in Coconut source)
                        _coconut_match_set_name_scp = _coconut_match_temp_19[2]  #395 (line in Coconut source)
                        _coconut_match_set_name_address = _coconut_match_temp_19[3]  #395 (line in Coconut source)
                        if not _coconut_match_kwargs:  #395 (line in Coconut source)
                            _coconut_match_check_1 = True  #395 (line in Coconut source)
            if _coconut_match_check_1:  #395 (line in Coconut source)
                family = _coconut_match_set_name_family  #395 (line in Coconut source)
                src = _coconut_match_set_name_src  #395 (line in Coconut source)
                scp = _coconut_match_set_name_scp  #395 (line in Coconut source)
                address = _coconut_match_set_name_address  #395 (line in Coconut source)

                return f"{family} {src} {scp} {address.hex()}"  #396 (line in Coconut source)

        if not _coconut_match_check_1:  #397 (line in Coconut source)
            if _coconut_match_args_len == 1:  #397 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #397 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, UnknownOData):  #397 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is UnknownOData and _coconut.len(_coconut_match_temp_20) == 2 else _coconut_match_data_fields(_coconut_match_temp_20, UnknownOData, 'UnknownOData', 2)  #397 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #397 (line in Coconut source)
                        _coconut_match_set_name_code = _coconut_match_temp_21[0]  #397 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_21[1]  #397 (line in Coconut source)
                        if not _coconut_match_kwargs:  #397 (line in Coconut source)
                            _coconut_match_check_1 = True  #397 (line in Coconut source)
            if _coconut_match_check_1:  #397 (line in Coconut source)
                code = _coconut_match_set_name_code  #397 (line in Coconut source)
                value = _coconut_match_set_name_value  #397 (line in Coconut source)

                return f"UnknownOData {code} {value.hex()}"  #397 (line in Coconut source)


        if not _coconut_match_check_1:  #399 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("option" in _coconut_match_kwargs)):  #399 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("option")  #399 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_22  #399 (line in Coconut source)
                if not _coconut_match_kwargs:  #399 (line in Coconut source)
                    _coconut_match_check_1 = True  #399 (line in Coconut source)
            if _coconut_match_check_1:  #399 (line in Coconut source)
                option = _coconut_match_set_name_option  #399 (line in Coconut source)

                return f"{odataToOptCode(option)!r} {','.join(_coconut.map(str, T.cast(T.Any, option).algorithms))}"  #400 (line in Coconut source)



        if _coconut_match_check_1 is False:  #388 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_option', _coconut_match_args, _coconut_match_kwargs)  #388 (line in Coconut source)




class EDNS(_coconut.NamedTuple("EDNS", [("ednsVersion", 'int'), ("ednsUdpSize", 'int'), ("ednsDnssecOk", 'bool'), ("ednsOptions", '_coconut.typing.Sequence[OData]')])):  #403 (line in Coconut source)
    """
    data EDNS = EDNS
        { ednsVersion :: Word8
        , ednsUdpSize :: Word16   -- how much can be received at once
        , ednsDnssecOk :: Bool    -- whether to send signatures
        , ednsOptions :: [OData]
        }
    """  #416 (line in Coconut source)


    #: defaultEDNS :: EDNS
    #: -- version 0, with messages that fit into IPv6's packets
    __slots__ = ()  #403 (line in Coconut source)
    _coconut_is_data = True  #403 (line in Coconut source)
    __match_args__ = ('ednsVersion', 'ednsUdpSize', 'ednsDnssecOk', 'ednsOptions')  #403 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #403 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #403 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #403 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #403 (line in Coconut source)
    def __eq__(self, other):  #403 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #403 (line in Coconut source)
    def __hash__(self):  #403 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #403 (line in Coconut source)
    if not TYPE_CHECKING:  #403 (line in Coconut source)
        ednsVersion: int  #403 (line in Coconut source)
        ednsUdpSize: int  #403 (line in Coconut source)
        ednsDnssecOk: bool  #403 (line in Coconut source)
        ednsOptions: _coconut.typing.Sequence[OData]  #403 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #403 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #403 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #403 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #403 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #403 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ednsVersion, ednsUdpSize, ednsDnssecOk, ednsOptions,) = _coconut.data_field_getters(4)  #403 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #403 (line in Coconut source)
    def __new__(cls,  #403 (line in Coconut source)
        ednsVersion: int=0,  #404 (line in Coconut source)
        ednsUdpSize: int=1232,  #405 (line in Coconut source)
        ednsDnssecOk: bool=False,  #406 (line in Coconut source)
        ednsOptions: _coconut.typing.Sequence[OData]=[]):  #407 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ednsVersion, ednsUdpSize, ednsDnssecOk, ednsOptions))  #403 (line in Coconut source)
    if not TYPE_CHECKING:  #403 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #403 (line in Coconut source)
        _field_defaults = {"ednsVersion": __new__.__defaults__[0], "ednsUdpSize": __new__.__defaults__[1], "ednsDnssecOk": __new__.__defaults__[2], "ednsOptions": __new__.__defaults__[3]}  #403 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ednsVersion', 'ednsUdpSize', 'ednsDnssecOk', 'ednsOptions'))  #403 (line in Coconut source)

defaultEDNS: EDNS = EDNS()  #421 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #421 (line in Coconut source)

#: maxUdpSize :: Word16
maxUdpSize: int = 16384  #424 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #424 (line in Coconut source)

#: minUdpSize :: Word16
minUdpSize: int = 512  #427 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #427 (line in Coconut source)


class _coconut_union_AnyEDNSheader(_coconut.union_base):  #430 (line in Coconut source)
    """
    data EDNSheader = EDNSheader EDNS | NoEDNS | InvalidEDNS
    -- whether a message has EDNS, which is InvalidEDNS if there's more than one, or
    --  it makes no sense
    """  #435 (line in Coconut source)
    __slots__ = ()  #430 (line in Coconut source)
    if TYPE_CHECKING:  #430 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[EDNSheader], _coconut.typing.Type[NoEDNS], _coconut.typing.Type[InvalidEDNS]], ...]]'  #430 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AnyEDNSheader]]'  #430 (line in Coconut source)
    else:  #430 (line in Coconut source)
        _coconut_union_variants = ('EDNSheader', 'NoEDNS', 'InvalidEDNS')  #430 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_AnyEDNSheader = _coconut.class_named(_coconut_py_str('AnyEDNSheader'))(_coconut_union_AnyEDNSheader)  #430 (line in Coconut source)
class EDNSheader(_coconut_union_AnyEDNSheader, _coconut.NamedTuple("EDNSheader", [("edns", 'EDNS')]), _coconut.union_variant):  #436 (line in Coconut source)
    __slots__ = ()  #436 (line in Coconut source)
    _coconut_is_data = True  #436 (line in Coconut source)
    __match_args__ = ('edns',)  #436 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #436 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #436 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #436 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #436 (line in Coconut source)
    def __eq__(self, other):  #436 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #436 (line in Coconut source)
    def __hash__(self):  #436 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #436 (line in Coconut source)
    if not TYPE_CHECKING:  #436 (line in Coconut source)
        edns: EDNS  #436 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #436 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #436 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #436 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #436 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #436 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (edns,) = _coconut.data_field_getters(1)  #436 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #436 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('edns',))  #436 (line in Coconut source)

class NoEDNS(_coconut_union_AnyEDNSheader, _coconut.collections.namedtuple("NoEDNS", ()), _coconut.union_variant):  #438 (line in Coconut source)
    __slots__ = ()  #438 (line in Coconut source)
    _coconut_is_data = True  #438 (line in Coconut source)
    __match_args__ = ()  #438 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #438 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #438 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #438 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #438 (line in Coconut source)
    def __eq__(self, other):  #438 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #438 (line in Coconut source)
    def __hash__(self):  #438 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #438 (line in Coconut source)
    if not TYPE_CHECKING:  #438 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #438 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #438 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #438 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #438 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #438 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #438 (line in Coconut source)


class InvalidEDNS(_coconut_union_AnyEDNSheader, _coconut.collections.namedtuple("InvalidEDNS", ()), _coconut.union_variant):  #440 (line in Coconut source)
    __slots__ = ()  #440 (line in Coconut source)
    _coconut_is_data = True  #440 (line in Coconut source)
    __match_args__ = ()  #440 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #440 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #440 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #440 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #440 (line in Coconut source)
    def __eq__(self, other):  #440 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #440 (line in Coconut source)
    def __hash__(self):  #440 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #440 (line in Coconut source)
    if not TYPE_CHECKING:  #440 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #440 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #440 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #440 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #440 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #440 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #440 (line in Coconut source)



if TYPE_CHECKING:  #430 (line in Coconut source)
    AnyEDNSheader: _coconut.typing.TypeAlias = EDNSheader | NoEDNS | InvalidEDNS  #430 (line in Coconut source)
else:  #430 (line in Coconut source)
    _coconut_union_AnyEDNSheader.__union_variants__ = (EDNSheader, NoEDNS, InvalidEDNS)  #430 (line in Coconut source)
    _coconut_union_AnyEDNSheader.__union__ = _coconut_union_AnyEDNSheader  #430 (line in Coconut source)
    AnyEDNSheader = _coconut_union_AnyEDNSheader  #430 (line in Coconut source)

_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #443 (line in Coconut source)
_coconut_typevar_Y_0 = _coconut.typing.TypeVar("_coconut_typevar_Y_0", infer_variance=True)  #443 (line in Coconut source)

def ifEDNS(eh: AnyEDNSheader, yes: _coconut_typevar_X_0, no: _coconut_typevar_Y_0) -> _coconut.typing.Union[_coconut_typevar_X_0, _coconut_typevar_Y_0]:  #443 (line in Coconut source)
    """ifEDNS :: EDNSheader -> a -> a -> a"""  #444 (line in Coconut source)
    return yes if (_coconut.isinstance)(eh, EDNSheader) else no  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifEDNS)  #443 (line in Coconut source)


if TYPE_CHECKING:  #448 (line in Coconut source)
    _coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #448 (line in Coconut source)
    _coconut_typevar_Y_1 = _coconut.typing.TypeVar("_coconut_typevar_Y_1", infer_variance=True)  #448 (line in Coconut source)
    @_coconut_tco  #448 (line in Coconut source)
    def mapEDNS(eh: AnyEDNSheader, func: _coconut.typing.Callable[[EDNS], _coconut_typevar_X_1], default: _coconut_typevar_Y_1) -> _coconut.typing.Union[_coconut_typevar_X_1, _coconut_typevar_Y_1]:  #448 (line in Coconut source)
        """mapEDNS :: EDNSheader -> (EDNS -> a) -> a -> a"""  #448 (line in Coconut source)

        if _coconut.isinstance(eh, EDNSheader):  #451 (line in Coconut source)
            edns = eh.edns  #451 (line in Coconut source)
            return func(edns)  #451 (line in Coconut source)
        return default  #452 (line in Coconut source)


# Messages:


else:  #448 (line in Coconut source)
    @_coconut_tco  #448 (line in Coconut source)
    @_coconut_match_params('1 eh, func, default', {"eh": 'AnyEDNSheader'})  #448 (line in Coconut source)
    def mapEDNS(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #448 (line in Coconut source)
        """mapEDNS :: EDNSheader -> (EDNS -> a) -> a -> a"""  #448 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #448 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #448 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #448 (line in Coconut source)
        if not _coconut_match_check_2:  #451 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #451 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #451 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[1]  #451 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, EDNSheader):  #451 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is EDNSheader and _coconut.len(_coconut_match_temp_23) == 1 else _coconut_match_data_fields(_coconut_match_temp_23, EDNSheader, 'EDNSheader', 1)  #451 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #451 (line in Coconut source)
                        _coconut_match_set_name_edns = _coconut_match_temp_24[0]  #451 (line in Coconut source)
                        if not _coconut_match_kwargs:  #451 (line in Coconut source)
                            _coconut_match_check_2 = True  #451 (line in Coconut source)
            if _coconut_match_check_2:  #451 (line in Coconut source)
                edns = _coconut_match_set_name_edns  #451 (line in Coconut source)
                func = _coconut_match_set_name_func  #451 (line in Coconut source)

                return _coconut_tail_call_of(func)(edns)  #451 (line in Coconut source)

        if not _coconut_match_check_2:  #452 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("default" in _coconut_match_kwargs)):  #452 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("default")  #452 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_match_temp_25  #452 (line in Coconut source)
                if not _coconut_match_kwargs:  #452 (line in Coconut source)
                    _coconut_match_check_2 = True  #452 (line in Coconut source)
            if _coconut_match_check_2:  #452 (line in Coconut source)
                default = _coconut_match_set_name_default  #452 (line in Coconut source)

                return default  #452 (line in Coconut source)






        if _coconut_match_check_2 is False:  #448 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapEDNS[X, Y]', _coconut_match_args, _coconut_match_kwargs)  #448 (line in Coconut source)




@deriving(Enum, Bounded)  #458 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('QorR'))  #459 (line in Coconut source)
class _coconut_union_QorR(_coconut.union_base):  #459 (line in Coconut source)
    """data QorR = QR_Query | QR_Response"""  #460 (line in Coconut source)
    __slots__ = ()  #459 (line in Coconut source)
    if TYPE_CHECKING:  #459 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[QR_Query], _coconut.typing.Type[QR_Response]], ...]]'  #459 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_QorR]]'  #459 (line in Coconut source)
    else:  #459 (line in Coconut source)
        _coconut_union_variants = ('QR_Query', 'QR_Response')  #459 (line in Coconut source)
class QR_Query(_coconut_union_QorR, _coconut.collections.namedtuple("QR_Query", ()), _coconut.union_variant):  #461 (line in Coconut source)
    __slots__ = ()  #461 (line in Coconut source)
    _coconut_is_data = True  #461 (line in Coconut source)
    __match_args__ = ()  #461 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #461 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #461 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #461 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #461 (line in Coconut source)
    def __eq__(self, other):  #461 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #461 (line in Coconut source)
    def __hash__(self):  #461 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #461 (line in Coconut source)
    if not TYPE_CHECKING:  #461 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #461 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #461 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #461 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #461 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #461 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #461 (line in Coconut source)


class QR_Response(_coconut_union_QorR, _coconut.collections.namedtuple("QR_Response", ()), _coconut.union_variant):  #463 (line in Coconut source)
    __slots__ = ()  #463 (line in Coconut source)
    _coconut_is_data = True  #463 (line in Coconut source)
    __match_args__ = ()  #463 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #463 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #463 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #463 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #463 (line in Coconut source)
    def __eq__(self, other):  #463 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #463 (line in Coconut source)
    def __hash__(self):  #463 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #463 (line in Coconut source)
    if not TYPE_CHECKING:  #463 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #463 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #463 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #463 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #463 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #463 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #463 (line in Coconut source)



if TYPE_CHECKING:  #459 (line in Coconut source)
    QorR: _coconut.typing.TypeAlias = QR_Query | QR_Response  #459 (line in Coconut source)
else:  #459 (line in Coconut source)
    _coconut_union_QorR.__union_variants__ = (QR_Query, QR_Response)  #459 (line in Coconut source)
    _coconut_union_QorR.__union__ = _coconut_union_QorR  #459 (line in Coconut source)
    QorR = _coconut_union_QorR  #459 (line in Coconut source)

@deriving(Enum, Bounded)  #466 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('OPCODE'))  #467 (line in Coconut source)
class _coconut_union_OPCODE(_coconut.union_base):  #467 (line in Coconut source)
    """
    data OPCODE = OP_STD | OP_INV | OP_SSR | OP_NOTIFY | OP_UPDATE
    -- a question, an inverse one, asking for the server's status, telling it of a
    --  change, or making one
    """  #472 (line in Coconut source)
    __slots__ = ()  #467 (line in Coconut source)
    if TYPE_CHECKING:  #467 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[OP_STD], _coconut.typing.Type[OP_INV], _coconut.typing.Type[OP_SSR], _coconut.typing.Type[OP_NOTIFY], _coconut.typing.Type[OP_UPDATE]], ...]]'  #467 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_OPCODE]]'  #467 (line in Coconut source)
    else:  #467 (line in Coconut source)
        _coconut_union_variants = ('OP_STD', 'OP_INV', 'OP_SSR', 'OP_NOTIFY', 'OP_UPDATE')  #467 (line in Coconut source)
class OP_STD(_coconut_union_OPCODE, _coconut.collections.namedtuple("OP_STD", ()), _coconut.union_variant):  #473 (line in Coconut source)
    __slots__ = ()  #473 (line in Coconut source)
    _coconut_is_data = True  #473 (line in Coconut source)
    __match_args__ = ()  #473 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #473 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #473 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #473 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #473 (line in Coconut source)
    def __eq__(self, other):  #473 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #473 (line in Coconut source)
    def __hash__(self):  #473 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #473 (line in Coconut source)
    if not TYPE_CHECKING:  #473 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #473 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #473 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #473 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #473 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #473 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #473 (line in Coconut source)


class OP_INV(_coconut_union_OPCODE, _coconut.collections.namedtuple("OP_INV", ()), _coconut.union_variant):  #475 (line in Coconut source)
    __slots__ = ()  #475 (line in Coconut source)
    _coconut_is_data = True  #475 (line in Coconut source)
    __match_args__ = ()  #475 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #475 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #475 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #475 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #475 (line in Coconut source)
    def __eq__(self, other):  #475 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #475 (line in Coconut source)
    def __hash__(self):  #475 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #475 (line in Coconut source)
    if not TYPE_CHECKING:  #475 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #475 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #475 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #475 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #475 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #475 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #475 (line in Coconut source)


class OP_SSR(_coconut_union_OPCODE, _coconut.collections.namedtuple("OP_SSR", ()), _coconut.union_variant):  #477 (line in Coconut source)
    __slots__ = ()  #477 (line in Coconut source)
    _coconut_is_data = True  #477 (line in Coconut source)
    __match_args__ = ()  #477 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #477 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #477 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #477 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #477 (line in Coconut source)
    def __eq__(self, other):  #477 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #477 (line in Coconut source)
    def __hash__(self):  #477 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #477 (line in Coconut source)
    if not TYPE_CHECKING:  #477 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #477 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #477 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #477 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #477 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #477 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #477 (line in Coconut source)


class OP_NOTIFY(_coconut_union_OPCODE, _coconut.collections.namedtuple("OP_NOTIFY", ()), _coconut.union_variant):  #479 (line in Coconut source)
    __slots__ = ()  #479 (line in Coconut source)
    _coconut_is_data = True  #479 (line in Coconut source)
    __match_args__ = ()  #479 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #479 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #479 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #479 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #479 (line in Coconut source)
    def __eq__(self, other):  #479 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #479 (line in Coconut source)
    def __hash__(self):  #479 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #479 (line in Coconut source)
    if not TYPE_CHECKING:  #479 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #479 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #479 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #479 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #479 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #479 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #479 (line in Coconut source)


class OP_UPDATE(_coconut_union_OPCODE, _coconut.collections.namedtuple("OP_UPDATE", ()), _coconut.union_variant):  #481 (line in Coconut source)
    __slots__ = ()  #481 (line in Coconut source)
    _coconut_is_data = True  #481 (line in Coconut source)
    __match_args__ = ()  #481 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #481 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #481 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #481 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #481 (line in Coconut source)
    def __eq__(self, other):  #481 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #481 (line in Coconut source)
    def __hash__(self):  #481 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #481 (line in Coconut source)
    if not TYPE_CHECKING:  #481 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #481 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #481 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #481 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #481 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #481 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #481 (line in Coconut source)



if TYPE_CHECKING:  #467 (line in Coconut source)
    OPCODE: _coconut.typing.TypeAlias = OP_STD | OP_INV | OP_SSR | OP_NOTIFY | OP_UPDATE  #467 (line in Coconut source)
else:  #467 (line in Coconut source)
    _coconut_union_OPCODE.__union_variants__ = (OP_STD, OP_INV, OP_SSR, OP_NOTIFY, OP_UPDATE)  #467 (line in Coconut source)
    _coconut_union_OPCODE.__union__ = _coconut_union_OPCODE  #467 (line in Coconut source)
    OPCODE = _coconut_union_OPCODE  #467 (line in Coconut source)

_opcodes: T.Dict[int, OPCODE] = {  #484 (line in Coconut source)
    0: OP_STD(),  #485 (line in Coconut source)
    1: OP_INV(),  #486 (line in Coconut source)
    2: OP_SSR(),  #487 (line in Coconut source)
    4: OP_NOTIFY(),  #488 (line in Coconut source)
    5: OP_UPDATE()}  #489 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #484 (line in Coconut source)


@_coconut_tco  #493 (line in Coconut source)
def toOPCODE(n: int) -> Maybe[OPCODE]:  #493 (line in Coconut source)
    """toOPCODE :: Word16 -> Maybe OPCODE"""  #494 (line in Coconut source)
    if n in _opcodes:  #495 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_opcodes[n])  #495 (line in Coconut source)
    return nothing  #495 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toOPCODE)  #493 (line in Coconut source)


def fromOPCODE(op: OPCODE) -> int:  #498 (line in Coconut source)
    """fromOPCODE :: OPCODE -> Word16"""  #499 (line in Coconut source)
    return {code: n for n, code in _opcodes.items()}[op]  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromOPCODE)  #498 (line in Coconut source)


class DNSFlags(_coconut.NamedTuple("DNSFlags", [("qOrR", 'QorR'), ("opcode", 'OPCODE'), ("authAnswer", 'bool'), ("trunCation", 'bool'), ("recDesired", 'bool'), ("recAvailable", 'bool'), ("rcode", 'RCODE'), ("authenData", 'bool'), ("chkDisable", 'bool')])):  #503 (line in Coconut source)
    """
    data DNSFlags = DNSFlags
        { qOrR :: QorR
        , opcode :: OPCODE
        , authAnswer :: Bool     -- AA: it's from the zone's own server
        , trunCation :: Bool     -- TC: it didn't fit, so ask again over TCP
        , recDesired :: Bool     -- RD: ask others too
        , recAvailable :: Bool   -- RA: the server does ask others
        , rcode :: RCODE
        , authenData :: Bool     -- AD: the server checked the signatures
        , chkDisable :: Bool     -- CD: the server shouldn't
        }
    """  #526 (line in Coconut source)


    #: defaultDNSFlags :: DNSFlags
    __slots__ = ()  #503 (line in Coconut source)
    _coconut_is_data = True  #503 (line in Coconut source)
    __match_args__ = ('qOrR', 'opcode', 'authAnswer', 'trunCation', 'recDesired', 'recAvailable', 'rcode', 'authenData', 'chkDisable')  #503 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #503 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #503 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #503 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #503 (line in Coconut source)
    def __eq__(self, other):  #503 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #503 (line in Coconut source)
    def __hash__(self):  #503 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #503 (line in Coconut source)
    if not TYPE_CHECKING:  #503 (line in Coconut source)
        qOrR: QorR  #503 (line in Coconut source)
        opcode: OPCODE  #503 (line in Coconut source)
        authAnswer: bool  #503 (line in Coconut source)
        trunCation: bool  #503 (line in Coconut source)
        recDesired: bool  #503 (line in Coconut source)
        recAvailable: bool  #503 (line in Coconut source)
        rcode: RCODE  #503 (line in Coconut source)
        authenData: bool  #503 (line in Coconut source)
        chkDisable: bool  #503 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #503 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #503 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #503 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #503 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #503 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (qOrR, opcode, authAnswer, trunCation, recDesired, recAvailable, rcode, authenData, chkDisable,) = _coconut.data_field_getters(9)  #503 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #503 (line in Coconut source)
    def __new__(cls,  #503 (line in Coconut source)
        qOrR: QorR=QR_Query(),  #504 (line in Coconut source)
        opcode: OPCODE=OP_STD(),  #505 (line in Coconut source)
        authAnswer: bool=False,  #506 (line in Coconut source)
        trunCation: bool=False,  #507 (line in Coconut source)
        recDesired: bool=True,  #508 (line in Coconut source)
        recAvailable: bool=False,  #509 (line in Coconut source)
        rcode: RCODE=NoErr,  #510 (line in Coconut source)
        authenData: bool=False,  #511 (line in Coconut source)
        chkDisable: bool=False):  #512 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (qOrR, opcode, authAnswer, trunCation, recDesired, recAvailable, rcode, authenData, chkDisable))  #503 (line in Coconut source)
    if not TYPE_CHECKING:  #503 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8]}  #503 (line in Coconut source)
        _field_defaults = {"qOrR": __new__.__defaults__[0], "opcode": __new__.__defaults__[1], "authAnswer": __new__.__defaults__[2], "trunCation": __new__.__defaults__[3], "recDesired": __new__.__defaults__[4], "recAvailable": __new__.__defaults__[5], "rcode": __new__.__defaults__[6], "authenData": __new__.__defaults__[7], "chkDisable": __new__.__defaults__[8]}  #503 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('qOrR', 'opcode', 'authAnswer', 'trunCation', 'recDesired', 'recAvailable', 'rcode', 'authenData', 'chkDisable'))  #503 (line in Coconut source)

defaultDNSFlags: DNSFlags = DNSFlags()  #530 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #530 (line in Coconut source)

#: type Identifier = Word16
if TYPE_CHECKING:  #533 (line in Coconut source)
    Identifier = _coconut.TypeAliasType("Identifier", 'int')  # type: _coconut.typing.TypeAlias  #533 (line in Coconut source)
else:  #533 (line in Coconut source)
    Identifier = _coconut_type_alias('Identifier', 'int', _coconut.globals())  #533 (line in Coconut source)



class DNSHeader(_coconut.NamedTuple("DNSHeader", [("identifier", 'Identifier'), ("flags", 'DNSFlags')])):  #536 (line in Coconut source)
    """data DNSHeader = DNSHeader { identifier :: Identifier, flags :: DNSFlags }"""  #537 (line in Coconut source)


    __slots__ = ()  #536 (line in Coconut source)
    _coconut_is_data = True  #536 (line in Coconut source)
    __match_args__ = ('identifier', 'flags')  #536 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #536 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #536 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #536 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #536 (line in Coconut source)
    def __eq__(self, other):  #536 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #536 (line in Coconut source)
    def __hash__(self):  #536 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #536 (line in Coconut source)
    if not TYPE_CHECKING:  #536 (line in Coconut source)
        identifier: Identifier  #536 (line in Coconut source)
        flags: DNSFlags  #536 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #536 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #536 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #536 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #536 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #536 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (identifier, flags,) = _coconut.data_field_getters(2)  #536 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #536 (line in Coconut source)
    def __new__(cls, identifier: Identifier=0, flags: DNSFlags=defaultDNSFlags):  #536 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (identifier, flags))  #536 (line in Coconut source)
    if not TYPE_CHECKING:  #536 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #536 (line in Coconut source)
        _field_defaults = {"identifier": __new__.__defaults__[0], "flags": __new__.__defaults__[1]}  #536 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('identifier', 'flags'))  #536 (line in Coconut source)

class Question(_coconut.NamedTuple("Question", [("qname", 'Domain'), ("qtype", 'TYPE')])):  #540 (line in Coconut source)
    """data Question = Question { qname :: Domain, qtype :: TYPE }"""  #541 (line in Coconut source)


    #: type CLASS = Word16
    __slots__ = ()  #540 (line in Coconut source)
    _coconut_is_data = True  #540 (line in Coconut source)
    __match_args__ = ('qname', 'qtype')  #540 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #540 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #540 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #540 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #540 (line in Coconut source)
    def __eq__(self, other):  #540 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #540 (line in Coconut source)
    def __hash__(self):  #540 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #540 (line in Coconut source)
    if not TYPE_CHECKING:  #540 (line in Coconut source)
        qname: Domain  #540 (line in Coconut source)
        qtype: TYPE  #540 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #540 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #540 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #540 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #540 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #540 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (qname, qtype,) = _coconut.data_field_getters(2)  #540 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #540 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('qname', 'qtype'))  #540 (line in Coconut source)

if TYPE_CHECKING:  #545 (line in Coconut source)
    CLASS = _coconut.TypeAliasType("CLASS", 'int')  # type: _coconut.typing.TypeAlias  #545 (line in Coconut source)
else:  #545 (line in Coconut source)
    CLASS = _coconut_type_alias('CLASS', 'int', _coconut.globals())  #545 (line in Coconut source)


#: classIN :: CLASS
#: -- the internet
classIN: CLASS = 1  #549 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #549 (line in Coconut source)

#: type TTL = Word32
#: -- for how many seconds something can be kept
if TYPE_CHECKING:  #553 (line in Coconut source)
    TTL = _coconut.TypeAliasType("TTL", 'int')  # type: _coconut.typing.TypeAlias  #553 (line in Coconut source)
else:  #553 (line in Coconut source)
    TTL = _coconut_type_alias('TTL', 'int', _coconut.globals())  #553 (line in Coconut source)



class RDREP_RRSIG(_coconut.NamedTuple("RDREP_RRSIG", [("rrsigType", 'TYPE'), ("rrsigKeyAlg", 'int'), ("rrsigNumLabels", 'int'), ("rrsigTTL", 'int'), ("rrsigExpiration", 'int'), ("rrsigInception", 'int'), ("rrsigKeyTag", 'int'), ("rrsigZone", 'Domain'), ("rrsigValue", 'bytes')])):  #556 (line in Coconut source)
    """
    data RD_RRSIG = RDREP_RRSIG
        { rrsigType :: TYPE         -- what it signs
        , rrsigKeyAlg :: Word8
        , rrsigNumLabels :: Word8
        , rrsigTTL :: Word32
        , rrsigExpiration :: Int64  -- in seconds since 1970
        , rrsigInception :: Int64
        , rrsigKeyTag :: Word16
        , rrsigZone :: Domain
        , rrsigValue :: ByteString
        }
    """  #579 (line in Coconut source)

    __slots__ = ()  #556 (line in Coconut source)
    _coconut_is_data = True  #556 (line in Coconut source)
    __match_args__ = ('rrsigType', 'rrsigKeyAlg', 'rrsigNumLabels', 'rrsigTTL', 'rrsigExpiration', 'rrsigInception', 'rrsigKeyTag', 'rrsigZone', 'rrsigValue')  #556 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #556 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #556 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #556 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #556 (line in Coconut source)
    def __eq__(self, other):  #556 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #556 (line in Coconut source)
    def __hash__(self):  #556 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #556 (line in Coconut source)
    if not TYPE_CHECKING:  #556 (line in Coconut source)
        rrsigType: TYPE  #556 (line in Coconut source)
        rrsigKeyAlg: int  #556 (line in Coconut source)
        rrsigNumLabels: int  #556 (line in Coconut source)
        rrsigTTL: int  #556 (line in Coconut source)
        rrsigExpiration: int  #556 (line in Coconut source)
        rrsigInception: int  #556 (line in Coconut source)
        rrsigKeyTag: int  #556 (line in Coconut source)
        rrsigZone: Domain  #556 (line in Coconut source)
        rrsigValue: bytes  #556 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #556 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #556 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #556 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #556 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #556 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rrsigType, rrsigKeyAlg, rrsigNumLabels, rrsigTTL, rrsigExpiration, rrsigInception, rrsigKeyTag, rrsigZone, rrsigValue,) = _coconut.data_field_getters(9)  #556 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #556 (line in Coconut source)

    def __show__(self) -> str:  #581 (line in Coconut source)
        return " ".join([  #581 (line in Coconut source)
                repr(self.rrsigType),  #583 (line in Coconut source)
                str(self.rrsigKeyAlg),  #584 (line in Coconut source)
                str(self.rrsigNumLabels),  #585 (line in Coconut source)
                str(self.rrsigTTL),  #586 (line in Coconut source)
                _show_time(self.rrsigExpiration),  #587 (line in Coconut source)
                _show_time(self.rrsigInception),  #588 (line in Coconut source)
                str(self.rrsigKeyTag),  #589 (line in Coconut source)
                self.rrsigZone,  #590 (line in Coconut source)
                _base64(self.rrsigValue)])  #591 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rrsigType', 'rrsigKeyAlg', 'rrsigNumLabels', 'rrsigTTL', 'rrsigExpiration', 'rrsigInception', 'rrsigKeyTag', 'rrsigZone', 'rrsigValue'))  #581 (line in Coconut source)

@_coconut_tco  #596 (line in Coconut source)
def _show_time(seconds: int) -> str:  #596 (line in Coconut source)
    return _coconut_tail_call_of((datetime(1970, 1, 1) + timedelta(seconds=seconds)  #597 (line in Coconut source)
        ).strftime)("%Y%m%d%H%M%S")  #598 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_time)  #596 (line in Coconut source)


def dnsTime(tdns: int, tnow: int) -> int:  #601 (line in Coconut source)
    """
    dnsTime :: Word32 -> Int64 -> Int64
    -- the time that a 32-bit number stands for, which is the one nearest to a time
    """  #605 (line in Coconut source)
    _coconut_where_delta_0 = (tdns - tnow) % 2**32  #607 (line in Coconut source)


    return tnow + _coconut_where_delta_0 - (2**32 if _coconut_where_delta_0 > 0x7fffffff else 0)  #606 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dnsTime)  #601 (line in Coconut source)


class _coconut_union_RData(_coconut.union_base):  #610 (line in Coconut source)
    """
    data RData
    -- what a record says. One is shown as it would be in a zone's file
    """  #614 (line in Coconut source)
    __slots__ = ()  #610 (line in Coconut source)
    if TYPE_CHECKING:  #610 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[RD_A], _coconut.typing.Type[RD_NS], _coconut.typing.Type[RD_CNAME], _coconut.typing.Type[RD_SOA], _coconut.typing.Type[RD_NULL], _coconut.typing.Type[RD_PTR], _coconut.typing.Type[RD_MX], _coconut.typing.Type[RD_TXT], _coconut.typing.Type[RD_RP], _coconut.typing.Type[RD_AAAA], _coconut.typing.Type[RD_SRV], _coconut.typing.Type[RD_DNAME], _coconut.typing.Type[RD_OPT], _coconut.typing.Type[RD_DS], _coconut.typing.Type[RD_RRSIG], _coconut.typing.Type[RD_NSEC], _coconut.typing.Type[RD_DNSKEY], _coconut.typing.Type[RD_NSEC3], _coconut.typing.Type[RD_NSEC3PARAM], _coconut.typing.Type[RD_TLSA], _coconut.typing.Type[RD_CDS], _coconut.typing.Type[RD_CDNSKEY], _coconut.typing.Type[RD_CAA], _coconut.typing.Type[UnknownRData]], ...]]'  #610 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RData]]'  #610 (line in Coconut source)
    else:  #610 (line in Coconut source)
        _coconut_union_variants = ('RD_A', 'RD_NS', 'RD_CNAME', 'RD_SOA', 'RD_NULL', 'RD_PTR', 'RD_MX', 'RD_TXT', 'RD_RP', 'RD_AAAA', 'RD_SRV', 'RD_DNAME', 'RD_OPT', 'RD_DS', 'RD_RRSIG', 'RD_NSEC', 'RD_DNSKEY', 'RD_NSEC3', 'RD_NSEC3PARAM', 'RD_TLSA', 'RD_CDS', 'RD_CDNSKEY', 'RD_CAA', 'UnknownRData')  #610 (line in Coconut source)

    def __show__(self: RData) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #679 (line in Coconut source)
        return " ".join(_shown(self))  #679 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #610 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RData = _coconut.class_named(_coconut_py_str('RData'))(_coconut_union_RData)  #610 (line in Coconut source)
class RD_A(_coconut_union_RData, _coconut.NamedTuple("RD_A", [("address", 'IPv4')]), _coconut.union_variant):  #615 (line in Coconut source)
    __slots__ = ()  #615 (line in Coconut source)
    _coconut_is_data = True  #615 (line in Coconut source)
    __match_args__ = ('address',)  #615 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #615 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #615 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #615 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #615 (line in Coconut source)
    def __eq__(self, other):  #615 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #615 (line in Coconut source)
    def __hash__(self):  #615 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #615 (line in Coconut source)
    if not TYPE_CHECKING:  #615 (line in Coconut source)
        address: IPv4  #615 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #615 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #615 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #615 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #615 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #615 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (address,) = _coconut.data_field_getters(1)  #615 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #615 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('address',))  #615 (line in Coconut source)

class RD_NS(_coconut_union_RData, _coconut.NamedTuple("RD_NS", [("name", 'Domain')]), _coconut.union_variant):  #617 (line in Coconut source)
    __slots__ = ()  #617 (line in Coconut source)
    _coconut_is_data = True  #617 (line in Coconut source)
    __match_args__ = ('name',)  #617 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #617 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #617 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #617 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #617 (line in Coconut source)
    def __eq__(self, other):  #617 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #617 (line in Coconut source)
    def __hash__(self):  #617 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #617 (line in Coconut source)
    if not TYPE_CHECKING:  #617 (line in Coconut source)
        name: Domain  #617 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #617 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #617 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #617 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #617 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #617 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #617 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #617 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #617 (line in Coconut source)

class RD_CNAME(_coconut_union_RData, _coconut.NamedTuple("RD_CNAME", [("name", 'Domain')]), _coconut.union_variant):  #619 (line in Coconut source)
    __slots__ = ()  #619 (line in Coconut source)
    _coconut_is_data = True  #619 (line in Coconut source)
    __match_args__ = ('name',)  #619 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #619 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #619 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #619 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #619 (line in Coconut source)
    def __eq__(self, other):  #619 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #619 (line in Coconut source)
    def __hash__(self):  #619 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #619 (line in Coconut source)
    if not TYPE_CHECKING:  #619 (line in Coconut source)
        name: Domain  #619 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #619 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #619 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #619 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #619 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #619 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #619 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #619 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #619 (line in Coconut source)

class RD_SOA(_coconut_union_RData, _coconut.NamedTuple("RD_SOA", [("mname", 'Domain'), ("rname", 'Mailbox'), ("serial", 'int'), ("refresh", 'int'), ("retry", 'int'), ("expire", 'int'), ("minimum", 'int')]), _coconut.union_variant):  #621 (line in Coconut source)
    __slots__ = ()  #621 (line in Coconut source)
    _coconut_is_data = True  #621 (line in Coconut source)
    __match_args__ = ('mname', 'rname', 'serial', 'refresh', 'retry', 'expire', 'minimum')  #621 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #621 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #621 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #621 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #621 (line in Coconut source)
    def __eq__(self, other):  #621 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #621 (line in Coconut source)
    def __hash__(self):  #621 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #621 (line in Coconut source)
    if not TYPE_CHECKING:  #621 (line in Coconut source)
        mname: Domain  #621 (line in Coconut source)
        rname: Mailbox  #621 (line in Coconut source)
        serial: int  #621 (line in Coconut source)
        refresh: int  #621 (line in Coconut source)
        retry: int  #621 (line in Coconut source)
        expire: int  #621 (line in Coconut source)
        minimum: int  #621 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #621 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #621 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #621 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #621 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #621 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mname, rname, serial, refresh, retry, expire, minimum,) = _coconut.data_field_getters(7)  #621 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #621 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mname', 'rname', 'serial', 'refresh', 'retry', 'expire', 'minimum'))  #621 (line in Coconut source)

class RD_NULL(_coconut_union_RData, _coconut.NamedTuple("RD_NULL", [("value", 'bytes')]), _coconut.union_variant):  #631 (line in Coconut source)
    __slots__ = ()  #631 (line in Coconut source)
    _coconut_is_data = True  #631 (line in Coconut source)
    __match_args__ = ('value',)  #631 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #631 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #631 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #631 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #631 (line in Coconut source)
    def __eq__(self, other):  #631 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #631 (line in Coconut source)
    def __hash__(self):  #631 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #631 (line in Coconut source)
    if not TYPE_CHECKING:  #631 (line in Coconut source)
        value: bytes  #631 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #631 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #631 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #631 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #631 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #631 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #631 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #631 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #631 (line in Coconut source)

class RD_PTR(_coconut_union_RData, _coconut.NamedTuple("RD_PTR", [("name", 'Domain')]), _coconut.union_variant):  #633 (line in Coconut source)
    __slots__ = ()  #633 (line in Coconut source)
    _coconut_is_data = True  #633 (line in Coconut source)
    __match_args__ = ('name',)  #633 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #633 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #633 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #633 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #633 (line in Coconut source)
    def __eq__(self, other):  #633 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #633 (line in Coconut source)
    def __hash__(self):  #633 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #633 (line in Coconut source)
    if not TYPE_CHECKING:  #633 (line in Coconut source)
        name: Domain  #633 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #633 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #633 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #633 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #633 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #633 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #633 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #633 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #633 (line in Coconut source)

class RD_MX(_coconut_union_RData, _coconut.NamedTuple("RD_MX", [("preference", 'int'), ("exchange", 'Domain')]), _coconut.union_variant):  #635 (line in Coconut source)
    __slots__ = ()  #635 (line in Coconut source)
    _coconut_is_data = True  #635 (line in Coconut source)
    __match_args__ = ('preference', 'exchange')  #635 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #635 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #635 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #635 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #635 (line in Coconut source)
    def __eq__(self, other):  #635 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #635 (line in Coconut source)
    def __hash__(self):  #635 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #635 (line in Coconut source)
    if not TYPE_CHECKING:  #635 (line in Coconut source)
        preference: int  #635 (line in Coconut source)
        exchange: Domain  #635 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #635 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #635 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #635 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #635 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #635 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (preference, exchange,) = _coconut.data_field_getters(2)  #635 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #635 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('preference', 'exchange'))  #635 (line in Coconut source)

class RD_TXT(_coconut_union_RData, _coconut.NamedTuple("RD_TXT", [("text", 'bytes')]), _coconut.union_variant):  #637 (line in Coconut source)
    __slots__ = ()  #637 (line in Coconut source)
    _coconut_is_data = True  #637 (line in Coconut source)
    __match_args__ = ('text',)  #637 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #637 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #637 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #637 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #637 (line in Coconut source)
    def __eq__(self, other):  #637 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #637 (line in Coconut source)
    def __hash__(self):  #637 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #637 (line in Coconut source)
    if not TYPE_CHECKING:  #637 (line in Coconut source)
        text: bytes  #637 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #637 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #637 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #637 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #637 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #637 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #637 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #637 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #637 (line in Coconut source)

class RD_RP(_coconut_union_RData, _coconut.NamedTuple("RD_RP", [("mailbox", 'Mailbox'), ("name", 'Domain')]), _coconut.union_variant):  #639 (line in Coconut source)
    __slots__ = ()  #639 (line in Coconut source)
    _coconut_is_data = True  #639 (line in Coconut source)
    __match_args__ = ('mailbox', 'name')  #639 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #639 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #639 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #639 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #639 (line in Coconut source)
    def __eq__(self, other):  #639 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #639 (line in Coconut source)
    def __hash__(self):  #639 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #639 (line in Coconut source)
    if not TYPE_CHECKING:  #639 (line in Coconut source)
        mailbox: Mailbox  #639 (line in Coconut source)
        name: Domain  #639 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #639 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #639 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #639 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #639 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #639 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mailbox, name,) = _coconut.data_field_getters(2)  #639 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #639 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mailbox', 'name'))  #639 (line in Coconut source)

class RD_AAAA(_coconut_union_RData, _coconut.NamedTuple("RD_AAAA", [("address", 'IPv6')]), _coconut.union_variant):  #641 (line in Coconut source)
    __slots__ = ()  #641 (line in Coconut source)
    _coconut_is_data = True  #641 (line in Coconut source)
    __match_args__ = ('address',)  #641 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #641 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #641 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #641 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #641 (line in Coconut source)
    def __eq__(self, other):  #641 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #641 (line in Coconut source)
    def __hash__(self):  #641 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #641 (line in Coconut source)
    if not TYPE_CHECKING:  #641 (line in Coconut source)
        address: IPv6  #641 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #641 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #641 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #641 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #641 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #641 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (address,) = _coconut.data_field_getters(1)  #641 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #641 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('address',))  #641 (line in Coconut source)

class RD_SRV(_coconut_union_RData, _coconut.NamedTuple("RD_SRV", [("priority", 'int'), ("weight", 'int'), ("port", 'int'), ("target", 'Domain')]), _coconut.union_variant):  #643 (line in Coconut source)
    __slots__ = ()  #643 (line in Coconut source)
    _coconut_is_data = True  #643 (line in Coconut source)
    __match_args__ = ('priority', 'weight', 'port', 'target')  #643 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #643 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #643 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #643 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #643 (line in Coconut source)
    def __eq__(self, other):  #643 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #643 (line in Coconut source)
    def __hash__(self):  #643 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #643 (line in Coconut source)
    if not TYPE_CHECKING:  #643 (line in Coconut source)
        priority: int  #643 (line in Coconut source)
        weight: int  #643 (line in Coconut source)
        port: int  #643 (line in Coconut source)
        target: Domain  #643 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #643 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #643 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #643 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #643 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #643 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (priority, weight, port, target,) = _coconut.data_field_getters(4)  #643 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #643 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('priority', 'weight', 'port', 'target'))  #643 (line in Coconut source)

class RD_DNAME(_coconut_union_RData, _coconut.NamedTuple("RD_DNAME", [("name", 'Domain')]), _coconut.union_variant):  #645 (line in Coconut source)
    __slots__ = ()  #645 (line in Coconut source)
    _coconut_is_data = True  #645 (line in Coconut source)
    __match_args__ = ('name',)  #645 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #645 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #645 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #645 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #645 (line in Coconut source)
    def __eq__(self, other):  #645 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #645 (line in Coconut source)
    def __hash__(self):  #645 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #645 (line in Coconut source)
    if not TYPE_CHECKING:  #645 (line in Coconut source)
        name: Domain  #645 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #645 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #645 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #645 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #645 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #645 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #645 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #645 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #645 (line in Coconut source)

class RD_OPT(_coconut_union_RData, _coconut.NamedTuple("RD_OPT", [("options", '_coconut.typing.Sequence[OData]')]), _coconut.union_variant):  #647 (line in Coconut source)
    __slots__ = ()  #647 (line in Coconut source)
    _coconut_is_data = True  #647 (line in Coconut source)
    __match_args__ = ('options',)  #647 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #647 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #647 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #647 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #647 (line in Coconut source)
    def __eq__(self, other):  #647 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #647 (line in Coconut source)
    def __hash__(self):  #647 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #647 (line in Coconut source)
    if not TYPE_CHECKING:  #647 (line in Coconut source)
        options: _coconut.typing.Sequence[OData]  #647 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #647 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #647 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #647 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #647 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #647 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (options,) = _coconut.data_field_getters(1)  #647 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #647 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('options',))  #647 (line in Coconut source)

class RD_DS(_coconut_union_RData, _coconut.NamedTuple("RD_DS", [("keyTag", 'int'), ("algorithm", 'int'), ("digestType", 'int'), ("digest", 'bytes')]), _coconut.union_variant):  #649 (line in Coconut source)
    __slots__ = ()  #649 (line in Coconut source)
    _coconut_is_data = True  #649 (line in Coconut source)
    __match_args__ = ('keyTag', 'algorithm', 'digestType', 'digest')  #649 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #649 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #649 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #649 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #649 (line in Coconut source)
    def __eq__(self, other):  #649 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #649 (line in Coconut source)
    def __hash__(self):  #649 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #649 (line in Coconut source)
    if not TYPE_CHECKING:  #649 (line in Coconut source)
        keyTag: int  #649 (line in Coconut source)
        algorithm: int  #649 (line in Coconut source)
        digestType: int  #649 (line in Coconut source)
        digest: bytes  #649 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #649 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #649 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #649 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #649 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #649 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (keyTag, algorithm, digestType, digest,) = _coconut.data_field_getters(4)  #649 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #649 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('keyTag', 'algorithm', 'digestType', 'digest'))  #649 (line in Coconut source)

class RD_RRSIG(_coconut_union_RData, _coconut.NamedTuple("RD_RRSIG", [("signature", 'RDREP_RRSIG')]), _coconut.union_variant):  #651 (line in Coconut source)
    __slots__ = ()  #651 (line in Coconut source)
    _coconut_is_data = True  #651 (line in Coconut source)
    __match_args__ = ('signature',)  #651 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #651 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #651 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #651 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #651 (line in Coconut source)
    def __eq__(self, other):  #651 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #651 (line in Coconut source)
    def __hash__(self):  #651 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #651 (line in Coconut source)
    if not TYPE_CHECKING:  #651 (line in Coconut source)
        signature: RDREP_RRSIG  #651 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #651 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #651 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #651 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #651 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #651 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (signature,) = _coconut.data_field_getters(1)  #651 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #651 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('signature',))  #651 (line in Coconut source)

class RD_NSEC(_coconut_union_RData, _coconut.NamedTuple("RD_NSEC", [("next", 'Domain'), ("types", '_coconut.typing.Sequence[TYPE]')]), _coconut.union_variant):  #653 (line in Coconut source)
    __slots__ = ()  #653 (line in Coconut source)
    _coconut_is_data = True  #653 (line in Coconut source)
    __match_args__ = ('next', 'types')  #653 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #653 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #653 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #653 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #653 (line in Coconut source)
    def __eq__(self, other):  #653 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #653 (line in Coconut source)
    def __hash__(self):  #653 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #653 (line in Coconut source)
    if not TYPE_CHECKING:  #653 (line in Coconut source)
        next: Domain  #653 (line in Coconut source)
        types: _coconut.typing.Sequence[TYPE]  #653 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #653 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #653 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #653 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #653 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #653 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (next, types,) = _coconut.data_field_getters(2)  #653 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #653 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('next', 'types'))  #653 (line in Coconut source)

class RD_DNSKEY(_coconut_union_RData, _coconut.NamedTuple("RD_DNSKEY", [("flags", 'int'), ("protocol", 'int'), ("algorithm", 'int'), ("key", 'bytes')]), _coconut.union_variant):  #655 (line in Coconut source)
    __slots__ = ()  #655 (line in Coconut source)
    _coconut_is_data = True  #655 (line in Coconut source)
    __match_args__ = ('flags', 'protocol', 'algorithm', 'key')  #655 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #655 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #655 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #655 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #655 (line in Coconut source)
    def __eq__(self, other):  #655 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #655 (line in Coconut source)
    def __hash__(self):  #655 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #655 (line in Coconut source)
    if not TYPE_CHECKING:  #655 (line in Coconut source)
        flags: int  #655 (line in Coconut source)
        protocol: int  #655 (line in Coconut source)
        algorithm: int  #655 (line in Coconut source)
        key: bytes  #655 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #655 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #655 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #655 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #655 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #655 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (flags, protocol, algorithm, key,) = _coconut.data_field_getters(4)  #655 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #655 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('flags', 'protocol', 'algorithm', 'key'))  #655 (line in Coconut source)

class RD_NSEC3(_coconut_union_RData, _coconut.NamedTuple("RD_NSEC3", [("algorithm", 'int'), ("flags", 'int'), ("iterations", 'int'), ("salt", 'bytes'), ("next", 'bytes'), ("types", '_coconut.typing.Sequence[TYPE]')]), _coconut.union_variant):  #657 (line in Coconut source)
    __slots__ = ()  #657 (line in Coconut source)
    _coconut_is_data = True  #657 (line in Coconut source)
    __match_args__ = ('algorithm', 'flags', 'iterations', 'salt', 'next', 'types')  #657 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #657 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #657 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #657 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #657 (line in Coconut source)
    def __eq__(self, other):  #657 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #657 (line in Coconut source)
    def __hash__(self):  #657 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #657 (line in Coconut source)
    if not TYPE_CHECKING:  #657 (line in Coconut source)
        algorithm: int  #657 (line in Coconut source)
        flags: int  #657 (line in Coconut source)
        iterations: int  #657 (line in Coconut source)
        salt: bytes  #657 (line in Coconut source)
        next: bytes  #657 (line in Coconut source)
        types: _coconut.typing.Sequence[TYPE]  #657 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #657 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #657 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #657 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #657 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #657 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (algorithm, flags, iterations, salt, next, types,) = _coconut.data_field_getters(6)  #657 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #657 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('algorithm', 'flags', 'iterations', 'salt', 'next', 'types'))  #657 (line in Coconut source)

class RD_NSEC3PARAM(_coconut_union_RData, _coconut.NamedTuple("RD_NSEC3PARAM", [("algorithm", 'int'), ("flags", 'int'), ("iterations", 'int'), ("salt", 'bytes')]), _coconut.union_variant):  #666 (line in Coconut source)
    __slots__ = ()  #666 (line in Coconut source)
    _coconut_is_data = True  #666 (line in Coconut source)
    __match_args__ = ('algorithm', 'flags', 'iterations', 'salt')  #666 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #666 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #666 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #666 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #666 (line in Coconut source)
    def __eq__(self, other):  #666 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #666 (line in Coconut source)
    def __hash__(self):  #666 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #666 (line in Coconut source)
    if not TYPE_CHECKING:  #666 (line in Coconut source)
        algorithm: int  #666 (line in Coconut source)
        flags: int  #666 (line in Coconut source)
        iterations: int  #666 (line in Coconut source)
        salt: bytes  #666 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #666 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #666 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #666 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #666 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #666 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (algorithm, flags, iterations, salt,) = _coconut.data_field_getters(4)  #666 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #666 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('algorithm', 'flags', 'iterations', 'salt'))  #666 (line in Coconut source)

class RD_TLSA(_coconut_union_RData, _coconut.NamedTuple("RD_TLSA", [("usage", 'int'), ("selector", 'int'), ("matching", 'int'), ("association", 'bytes')]), _coconut.union_variant):  #668 (line in Coconut source)
    __slots__ = ()  #668 (line in Coconut source)
    _coconut_is_data = True  #668 (line in Coconut source)
    __match_args__ = ('usage', 'selector', 'matching', 'association')  #668 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #668 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #668 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #668 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #668 (line in Coconut source)
    def __eq__(self, other):  #668 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #668 (line in Coconut source)
    def __hash__(self):  #668 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #668 (line in Coconut source)
    if not TYPE_CHECKING:  #668 (line in Coconut source)
        usage: int  #668 (line in Coconut source)
        selector: int  #668 (line in Coconut source)
        matching: int  #668 (line in Coconut source)
        association: bytes  #668 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #668 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #668 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #668 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #668 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #668 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (usage, selector, matching, association,) = _coconut.data_field_getters(4)  #668 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #668 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('usage', 'selector', 'matching', 'association'))  #668 (line in Coconut source)

class RD_CDS(_coconut_union_RData, _coconut.NamedTuple("RD_CDS", [("keyTag", 'int'), ("algorithm", 'int'), ("digestType", 'int'), ("digest", 'bytes')]), _coconut.union_variant):  #670 (line in Coconut source)
    __slots__ = ()  #670 (line in Coconut source)
    _coconut_is_data = True  #670 (line in Coconut source)
    __match_args__ = ('keyTag', 'algorithm', 'digestType', 'digest')  #670 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #670 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #670 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #670 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #670 (line in Coconut source)
    def __eq__(self, other):  #670 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #670 (line in Coconut source)
    def __hash__(self):  #670 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #670 (line in Coconut source)
    if not TYPE_CHECKING:  #670 (line in Coconut source)
        keyTag: int  #670 (line in Coconut source)
        algorithm: int  #670 (line in Coconut source)
        digestType: int  #670 (line in Coconut source)
        digest: bytes  #670 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #670 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #670 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #670 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #670 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #670 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (keyTag, algorithm, digestType, digest,) = _coconut.data_field_getters(4)  #670 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #670 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('keyTag', 'algorithm', 'digestType', 'digest'))  #670 (line in Coconut source)

class RD_CDNSKEY(_coconut_union_RData, _coconut.NamedTuple("RD_CDNSKEY", [("flags", 'int'), ("protocol", 'int'), ("algorithm", 'int'), ("key", 'bytes')]), _coconut.union_variant):  #672 (line in Coconut source)
    __slots__ = ()  #672 (line in Coconut source)
    _coconut_is_data = True  #672 (line in Coconut source)
    __match_args__ = ('flags', 'protocol', 'algorithm', 'key')  #672 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #672 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #672 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #672 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #672 (line in Coconut source)
    def __eq__(self, other):  #672 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #672 (line in Coconut source)
    def __hash__(self):  #672 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #672 (line in Coconut source)
    if not TYPE_CHECKING:  #672 (line in Coconut source)
        flags: int  #672 (line in Coconut source)
        protocol: int  #672 (line in Coconut source)
        algorithm: int  #672 (line in Coconut source)
        key: bytes  #672 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #672 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #672 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #672 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #672 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #672 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (flags, protocol, algorithm, key,) = _coconut.data_field_getters(4)  #672 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #672 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('flags', 'protocol', 'algorithm', 'key'))  #672 (line in Coconut source)

class RD_CAA(_coconut_union_RData, _coconut.NamedTuple("RD_CAA", [("flags", 'int'), ("tag", 'CI[bytes]'), ("value", 'bytes')]), _coconut.union_variant):  #674 (line in Coconut source)
    __slots__ = ()  #674 (line in Coconut source)
    _coconut_is_data = True  #674 (line in Coconut source)
    __match_args__ = ('flags', 'tag', 'value')  #674 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #674 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #674 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #674 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #674 (line in Coconut source)
    def __eq__(self, other):  #674 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #674 (line in Coconut source)
    def __hash__(self):  #674 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #674 (line in Coconut source)
    if not TYPE_CHECKING:  #674 (line in Coconut source)
        flags: int  #674 (line in Coconut source)
        tag: CI[bytes]  #674 (line in Coconut source)
        value: bytes  #674 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #674 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #674 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #674 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #674 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #674 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (flags, tag, value,) = _coconut.data_field_getters(3)  #674 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #674 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('flags', 'tag', 'value'))  #674 (line in Coconut source)

class UnknownRData(_coconut_union_RData, _coconut.NamedTuple("UnknownRData", [("value", 'bytes')]), _coconut.union_variant):  #676 (line in Coconut source)
    __slots__ = ()  #676 (line in Coconut source)
    _coconut_is_data = True  #676 (line in Coconut source)
    __match_args__ = ('value',)  #676 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #676 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #676 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #676 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #676 (line in Coconut source)
    def __eq__(self, other):  #676 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #676 (line in Coconut source)
    def __hash__(self):  #676 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #676 (line in Coconut source)
    if not TYPE_CHECKING:  #676 (line in Coconut source)
        value: bytes  #676 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #676 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #676 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #676 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #676 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #676 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #676 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #676 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #676 (line in Coconut source)

if TYPE_CHECKING:  #610 (line in Coconut source)
    RData: _coconut.typing.TypeAlias = RD_A | RD_NS | RD_CNAME | RD_SOA | RD_NULL | RD_PTR | RD_MX | RD_TXT | RD_RP | RD_AAAA | RD_SRV | RD_DNAME | RD_OPT | RD_DS | RD_RRSIG | RD_NSEC | RD_DNSKEY | RD_NSEC3 | RD_NSEC3PARAM | RD_TLSA | RD_CDS | RD_CDNSKEY | RD_CAA | UnknownRData  #610 (line in Coconut source)
else:  #610 (line in Coconut source)
    _coconut_union_RData.__union_variants__ = (RD_A, RD_NS, RD_CNAME, RD_SOA, RD_NULL, RD_PTR, RD_MX, RD_TXT, RD_RP, RD_AAAA, RD_SRV, RD_DNAME, RD_OPT, RD_DS, RD_RRSIG, RD_NSEC, RD_DNSKEY, RD_NSEC3, RD_NSEC3PARAM, RD_TLSA, RD_CDS, RD_CDNSKEY, RD_CAA, UnknownRData)  #610 (line in Coconut source)
    _coconut_union_RData.__union__ = _coconut_union_RData  #610 (line in Coconut source)
    RData = _coconut_union_RData  #610 (line in Coconut source)

if TYPE_CHECKING:  #682 (line in Coconut source)
    def _shown(rd: RData) -> _coconut.typing.Sequence[str]:  #682 (line in Coconut source)
        """The words of a record, as a zone's file has them."""  #682 (line in Coconut source)

        if (_coconut.isinstance(rd, RD_NULL) or _coconut.isinstance(rd, UnknownRData)):  #685 (line in Coconut source)
            _coconut_case_value_0 = _coconut_sentinel  #685 (line in Coconut source)
            return ["\\#", str(len(_coconut_case_value_0)), _coconut_case_value_0.hex()]  #685 (line in Coconut source)
        if _coconut.isinstance(rd, RD_TXT):  #686 (line in Coconut source)
            text = rd.text  #686 (line in Coconut source)
            return [_quoted(text),]  #686 (line in Coconut source)
        if _coconut.isinstance(rd, RD_OPT):  #687 (line in Coconut source)
            options = rd.options  #687 (line in Coconut source)
            return [f"[{','.join([o.__show__() for o in options])}]",]  #687 (line in Coconut source)
        if _coconut.isinstance(rd, RD_RRSIG):  #688 (line in Coconut source)
            signature = rd.signature  #688 (line in Coconut source)
            return [signature.__show__(),]  #688 (line in Coconut source)
        if _coconut.isinstance(rd, RD_NSEC):  #689 (line in Coconut source)
            _coconut_case_name_0 = rd.next  #689 (line in Coconut source)
            _coconut_case_types_0 = rd.types  #689 (line in Coconut source)
            return [_coconut_case_name_0, *map(repr, _coconut_case_types_0)]  #689 (line in Coconut source)
        if (_coconut.isinstance(rd, RD_DNSKEY) or _coconut.isinstance(rd, RD_CDNSKEY)):  #690 (line in Coconut source)
            _coconut_case_f_0 = p = _coconut_case_a_0 = key = _coconut_sentinel  #690 (line in Coconut source)
            return [str(_coconut_case_f_0), str(p), str(_coconut_case_a_0), _base64(key)]  #691 (line in Coconut source)
        if _coconut.isinstance(rd, RD_NSEC3):  #693 (line in Coconut source)
            _coconut_case_a_1 = rd.algorithm  #694 (line in Coconut source)
            _coconut_case_f_1 = rd.flags  #694 (line in Coconut source)
            _coconut_case_n_0 = rd.iterations  #694 (line in Coconut source)
            _coconut_case_salt_0 = rd.salt  #694 (line in Coconut source)
            _coconut_case_name_1 = rd.next  #694 (line in Coconut source)
            _coconut_case_types_1 = rd.types  #694 (line in Coconut source)
            return [str(_coconut_case_a_1), str(_coconut_case_f_1), str(_coconut_case_n_0), _coconut_case_salt_0.hex() or "-", _base32hex(_coconut_case_name_1), *map(repr, _coconut_case_types_1)]  #694 (line in Coconut source)
        if _coconut.isinstance(rd, RD_NSEC3PARAM):  #696 (line in Coconut source)
            _coconut_case_a_2 = rd.algorithm  #696 (line in Coconut source)
            _coconut_case_f_2 = rd.flags  #696 (line in Coconut source)
            _coconut_case_n_1 = rd.iterations  #696 (line in Coconut source)
            _coconut_case_salt_1 = rd.salt  #696 (line in Coconut source)
            return [str(_coconut_case_a_2), str(_coconut_case_f_2), str(_coconut_case_n_1), _coconut_case_salt_1.hex() or "-"]  #696 (line in Coconut source)
        if _coconut.isinstance(rd, RD_CAA):  #697 (line in Coconut source)
            flags = rd.flags  #697 (line in Coconut source)
            tag = rd.tag  #697 (line in Coconut source)
            _coconut_case_value_1 = rd.value  #698 (line in Coconut source)
            return [str(flags), tag.original.decode("latin-1"), _quoted(_coconut_case_value_1)]  #698 (line in Coconut source)
        # the rest have only names, numbers, addresses, and digests
        return [  #701 (line in Coconut source)
            x.hex() if (_coconut.isinstance)(x, bytes) else str(x) if (_coconut.isinstance)(x, str) else repr(x)  #702 (line in Coconut source)
            for x in tuple.__iter__(T.cast(T.Any, rd))]  #703 (line in Coconut source)


else:  #682 (line in Coconut source)
    @_coconut_match_params('0 rd', {"rd": 'RData', "return": '_coconut.typing.Sequence[str]'})  #682 (line in Coconut source)
    def _shown(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #682 (line in Coconut source)
        """The words of a record, as a zone's file has them."""  #682 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #682 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #682 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #682 (line in Coconut source)
        if not _coconut_match_check_3:  #685 (line in Coconut source)
            if _coconut_match_args_len == 1:  #685 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #685 (line in Coconut source)
                if not _coconut_match_kwargs:  #685 (line in Coconut source)
                    _coconut_match_check_3 = True  #685 (line in Coconut source)
            if _coconut_match_check_3:  #685 (line in Coconut source)
                _coconut_match_check_3 = False  #685 (line in Coconut source)
                if not _coconut_match_check_3:  #685 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, RD_NULL):  #685 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is RD_NULL and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, RD_NULL, 'RD_NULL', 1)  #685 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #685 (line in Coconut source)
                            _coconut_match_set_name_value = _coconut_match_temp_27[0]  #685 (line in Coconut source)
                            _coconut_match_check_3 = True  #685 (line in Coconut source)
                    if _coconut_match_check_3:  #685 (line in Coconut source)
                        value = _coconut_match_set_name_value  #685 (line in Coconut source)

                if not _coconut_match_check_3:  #685 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_26  #685 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_28, UnknownRData):  #685 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is UnknownRData and _coconut.len(_coconut_match_temp_28) == 1 else _coconut_match_data_fields(_coconut_match_temp_28, UnknownRData, 'UnknownRData', 1)  #685 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #685 (line in Coconut source)
                            _coconut_match_set_name_value = _coconut_match_temp_29[0]  #685 (line in Coconut source)
                            _coconut_match_check_3 = True  #685 (line in Coconut source)
                    if _coconut_match_check_3:  #685 (line in Coconut source)
                        value = _coconut_match_set_name_value  #685 (line in Coconut source)

            if _coconut_match_check_3:  #685 (line in Coconut source)

                return ["\\#", str(len(value)), value.hex()]  #685 (line in Coconut source)

        if not _coconut_match_check_3:  #686 (line in Coconut source)
            if _coconut_match_args_len == 1:  #686 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #686 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, RD_TXT):  #686 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is RD_TXT and _coconut.len(_coconut_match_temp_30) == 1 else _coconut_match_data_fields(_coconut_match_temp_30, RD_TXT, 'RD_TXT', 1)  #686 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #686 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_31[0]  #686 (line in Coconut source)
                        if not _coconut_match_kwargs:  #686 (line in Coconut source)
                            _coconut_match_check_3 = True  #686 (line in Coconut source)
            if _coconut_match_check_3:  #686 (line in Coconut source)
                text = _coconut_match_set_name_text  #686 (line in Coconut source)

                return [_quoted(text),]  #686 (line in Coconut source)

        if not _coconut_match_check_3:  #687 (line in Coconut source)
            if _coconut_match_args_len == 1:  #687 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #687 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, RD_OPT):  #687 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is RD_OPT and _coconut.len(_coconut_match_temp_32) == 1 else _coconut_match_data_fields(_coconut_match_temp_32, RD_OPT, 'RD_OPT', 1)  #687 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #687 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_33[0]  #687 (line in Coconut source)
                        if not _coconut_match_kwargs:  #687 (line in Coconut source)
                            _coconut_match_check_3 = True  #687 (line in Coconut source)
            if _coconut_match_check_3:  #687 (line in Coconut source)
                options = _coconut_match_set_name_options  #687 (line in Coconut source)

                return [f"[{','.join([o.__show__() for o in options])}]",]  #687 (line in Coconut source)

        if not _coconut_match_check_3:  #688 (line in Coconut source)
            if _coconut_match_args_len == 1:  #688 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #688 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, RD_RRSIG):  #688 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is RD_RRSIG and _coconut.len(_coconut_match_temp_34) == 1 else _coconut_match_data_fields(_coconut_match_temp_34, RD_RRSIG, 'RD_RRSIG', 1)  #688 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #688 (line in Coconut source)
                        _coconut_match_set_name_signature = _coconut_match_temp_35[0]  #688 (line in Coconut source)
                        if not _coconut_match_kwargs:  #688 (line in Coconut source)
                            _coconut_match_check_3 = True  #688 (line in Coconut source)
            if _coconut_match_check_3:  #688 (line in Coconut source)
                signature = _coconut_match_set_name_signature  #688 (line in Coconut source)

                return [signature.__show__(),]  #688 (line in Coconut source)

        if not _coconut_match_check_3:  #689 (line in Coconut source)
            if _coconut_match_args_len == 1:  #689 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #689 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, RD_NSEC):  #689 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is RD_NSEC and _coconut.len(_coconut_match_temp_36) == 2 else _coconut_match_data_fields(_coconut_match_temp_36, RD_NSEC, 'RD_NSEC', 2)  #689 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #689 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_37[0]  #689 (line in Coconut source)
                        _coconut_match_set_name_types = _coconut_match_temp_37[1]  #689 (line in Coconut source)
                        if not _coconut_match_kwargs:  #689 (line in Coconut source)
                            _coconut_match_check_3 = True  #689 (line in Coconut source)
            if _coconut_match_check_3:  #689 (line in Coconut source)
                name = _coconut_match_set_name_name  #689 (line in Coconut source)
                types = _coconut_match_set_name_types  #689 (line in Coconut source)

                return [name, *map(repr, types)]  #689 (line in Coconut source)

        if not _coconut_match_check_3:  #690 (line in Coconut source)
            if _coconut_match_args_len == 1:  #690 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #690 (line in Coconut source)
                if not _coconut_match_kwargs:  #690 (line in Coconut source)
                    _coconut_match_check_3 = True  #690 (line in Coconut source)
            if _coconut_match_check_3:  #690 (line in Coconut source)
                _coconut_match_check_3 = False  #690 (line in Coconut source)
                if not _coconut_match_check_3:  #690 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_38, RD_DNSKEY):  #690 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is RD_DNSKEY and _coconut.len(_coconut_match_temp_38) == 4 else _coconut_match_data_fields(_coconut_match_temp_38, RD_DNSKEY, 'RD_DNSKEY', 4)  #690 (line in Coconut source)
                        if _coconut_match_temp_39 is not None:  #690 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_39[0]  #690 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_39[1]  #690 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_39[2]  #690 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_match_temp_39[3]  #690 (line in Coconut source)
                            _coconut_match_check_3 = True  #690 (line in Coconut source)
                    if _coconut_match_check_3:  #690 (line in Coconut source)
                        f = _coconut_match_set_name_f  #690 (line in Coconut source)
                        p = _coconut_match_set_name_p  #690 (line in Coconut source)
                        a = _coconut_match_set_name_a  #690 (line in Coconut source)
                        key = _coconut_match_set_name_key  #690 (line in Coconut source)

                if not _coconut_match_check_3:  #690 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_temp_38  #690 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_40, RD_CDNSKEY):  #690 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is RD_CDNSKEY and _coconut.len(_coconut_match_temp_40) == 4 else _coconut_match_data_fields(_coconut_match_temp_40, RD_CDNSKEY, 'RD_CDNSKEY', 4)  #690 (line in Coconut source)
                        if _coconut_match_temp_41 is not None:  #690 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_41[0]  #690 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_41[1]  #690 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_41[2]  #690 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_match_temp_41[3]  #690 (line in Coconut source)
                            _coconut_match_check_3 = True  #690 (line in Coconut source)
                    if _coconut_match_check_3:  #690 (line in Coconut source)
                        f = _coconut_match_set_name_f  #690 (line in Coconut source)
                        p = _coconut_match_set_name_p  #690 (line in Coconut source)
                        a = _coconut_match_set_name_a  #690 (line in Coconut source)
                        key = _coconut_match_set_name_key  #690 (line in Coconut source)

            if _coconut_match_check_3:  #690 (line in Coconut source)

                return [str(f), str(p), str(a), _base64(key)]  #691 (line in Coconut source)

        if not _coconut_match_check_3:  #693 (line in Coconut source)
            if _coconut_match_args_len == 1:  #693 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #693 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, RD_NSEC3):  #693 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is RD_NSEC3 and _coconut.len(_coconut_match_temp_42) == 6 else _coconut_match_data_fields(_coconut_match_temp_42, RD_NSEC3, 'RD_NSEC3', 6)  #693 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #693 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_43[0]  #693 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_43[1]  #693 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_43[2]  #693 (line in Coconut source)
                        _coconut_match_set_name_salt = _coconut_match_temp_43[3]  #693 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_43[4]  #693 (line in Coconut source)
                        _coconut_match_set_name_types = _coconut_match_temp_43[5]  #693 (line in Coconut source)
                        if not _coconut_match_kwargs:  #693 (line in Coconut source)
                            _coconut_match_check_3 = True  #693 (line in Coconut source)
            if _coconut_match_check_3:  #693 (line in Coconut source)
                a = _coconut_match_set_name_a  #693 (line in Coconut source)
                f = _coconut_match_set_name_f  #693 (line in Coconut source)
                n = _coconut_match_set_name_n  #693 (line in Coconut source)
                salt = _coconut_match_set_name_salt  #693 (line in Coconut source)
                name = _coconut_match_set_name_name  #693 (line in Coconut source)
                types = _coconut_match_set_name_types  #693 (line in Coconut source)

                return [str(a), str(f), str(n), salt.hex() or "-", _base32hex(name), *map(repr, types)]  #694 (line in Coconut source)

        if not _coconut_match_check_3:  #696 (line in Coconut source)
            if _coconut_match_args_len == 1:  #696 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #696 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, RD_NSEC3PARAM):  #696 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is RD_NSEC3PARAM and _coconut.len(_coconut_match_temp_44) == 4 else _coconut_match_data_fields(_coconut_match_temp_44, RD_NSEC3PARAM, 'RD_NSEC3PARAM', 4)  #696 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #696 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_45[0]  #696 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_45[1]  #696 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_45[2]  #696 (line in Coconut source)
                        _coconut_match_set_name_salt = _coconut_match_temp_45[3]  #696 (line in Coconut source)
                        if not _coconut_match_kwargs:  #696 (line in Coconut source)
                            _coconut_match_check_3 = True  #696 (line in Coconut source)
            if _coconut_match_check_3:  #696 (line in Coconut source)
                a = _coconut_match_set_name_a  #696 (line in Coconut source)
                f = _coconut_match_set_name_f  #696 (line in Coconut source)
                n = _coconut_match_set_name_n  #696 (line in Coconut source)
                salt = _coconut_match_set_name_salt  #696 (line in Coconut source)

                return [str(a), str(f), str(n), salt.hex() or "-"]  #696 (line in Coconut source)

        if not _coconut_match_check_3:  #697 (line in Coconut source)
            if _coconut_match_args_len == 1:  #697 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #697 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, RD_CAA):  #697 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is RD_CAA and _coconut.len(_coconut_match_temp_46) == 3 else _coconut_match_data_fields(_coconut_match_temp_46, RD_CAA, 'RD_CAA', 3)  #697 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #697 (line in Coconut source)
                        _coconut_match_set_name_flags = _coconut_match_temp_47[0]  #697 (line in Coconut source)
                        _coconut_match_set_name_tag = _coconut_match_temp_47[1]  #697 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_47[2]  #697 (line in Coconut source)
                        if not _coconut_match_kwargs:  #697 (line in Coconut source)
                            _coconut_match_check_3 = True  #697 (line in Coconut source)
            if _coconut_match_check_3:  #697 (line in Coconut source)
                flags = _coconut_match_set_name_flags  #697 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #697 (line in Coconut source)
                value = _coconut_match_set_name_value  #697 (line in Coconut source)

                return [str(flags), tag.original.decode("latin-1"), _quoted(value)]  #698 (line in Coconut source)


        if not _coconut_match_check_3:  #701 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("rd" in _coconut_match_kwargs)):  #701 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("rd")  #701 (line in Coconut source)
                _coconut_match_set_name_rd = _coconut_match_temp_48  #701 (line in Coconut source)
                if not _coconut_match_kwargs:  #701 (line in Coconut source)
                    _coconut_match_check_3 = True  #701 (line in Coconut source)
            if _coconut_match_check_3:  #701 (line in Coconut source)
                rd = _coconut_match_set_name_rd  #701 (line in Coconut source)

                return [x.hex() if (_coconut.isinstance)(x, bytes) else str(x) if (_coconut.isinstance)(x, str) else repr(x)  #702 (line in Coconut source)
                    for x in tuple.__iter__(T.cast(T.Any, rd))]  #703 (line in Coconut source)



        if _coconut_match_check_3 is False:  #682 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown', _coconut_match_args, _coconut_match_kwargs)  #682 (line in Coconut source)




def _quoted(text: bytes) -> str:  #707 (line in Coconut source)
    def _coconut_where_escape_0(c: int) -> str:  #708 (line in Coconut source)
        return (f"\\{chr(c)}"  #710 (line in Coconut source)
            if c in b'"\\'  #711 (line in Coconut source)
            else chr(c)  #712 (line in Coconut source)
            if 32 <= c < 127  #713 (line in Coconut source)
            else f"\\{c:03}")  #714 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_escape_0, None, lambda: {"int": lambda: int, "str": lambda: str})  #709 (line in Coconut source)


    return f'"{"".join(map(_coconut_where_escape_0, text))}"'  #708 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quoted)  #707 (line in Coconut source)


@_coconut_tco  #718 (line in Coconut source)
def _base64(value: bytes) -> str:  #718 (line in Coconut source)
    return _coconut_tail_call_of(b64encode(value).decode)()  #718 (line in Coconut source)


#: from the letters and digits of base 32 to those of its other alphabet, which are in order
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_base64)  #718 (line in Coconut source)


_hex_digits: T.Dict[int, _coconut.typing.Optional[int]] = str.maketrans(  #722 (line in Coconut source)
    "ABCDEFGHIJKLMNOPQRSTUVWXYZ234567", "0123456789ABCDEFGHIJKLMNOPQRSTUV", "=")  #723 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #722 (line in Coconut source)


@_coconut_tco  #727 (line in Coconut source)
def _base32hex(value: bytes) -> str:  #727 (line in Coconut source)
    return _coconut_tail_call_of(b32encode(value).decode().translate)(_hex_digits)  #728 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_base32hex)  #727 (line in Coconut source)


class ResourceRecord(_coconut.NamedTuple("ResourceRecord", [("rrname", 'Domain'), ("rrtype", 'TYPE'), ("rrclass", 'CLASS'), ("rrttl", 'TTL'), ("rdata", 'RData')])):  #732 (line in Coconut source)
    """
    data ResourceRecord = ResourceRecord
        { rrname :: Domain
        , rrtype :: TYPE
        , rrclass :: CLASS
        , rrttl :: TTL
        , rdata :: RData
        }
    """  #747 (line in Coconut source)


    #: type Answers = [ResourceRecord]
    __slots__ = ()  #732 (line in Coconut source)
    _coconut_is_data = True  #732 (line in Coconut source)
    __match_args__ = ('rrname', 'rrtype', 'rrclass', 'rrttl', 'rdata')  #732 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #732 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #732 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #732 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #732 (line in Coconut source)
    def __eq__(self, other):  #732 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #732 (line in Coconut source)
    def __hash__(self):  #732 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #732 (line in Coconut source)
    if not TYPE_CHECKING:  #732 (line in Coconut source)
        rrname: Domain  #732 (line in Coconut source)
        rrtype: TYPE  #732 (line in Coconut source)
        rrclass: CLASS  #732 (line in Coconut source)
        rrttl: TTL  #732 (line in Coconut source)
        rdata: RData  #732 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #732 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #732 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #732 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #732 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #732 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rrname, rrtype, rrclass, rrttl, rdata,) = _coconut.data_field_getters(5)  #732 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #732 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rrname', 'rrtype', 'rrclass', 'rrttl', 'rdata'))  #732 (line in Coconut source)

if TYPE_CHECKING:  #751 (line in Coconut source)
    Answers = _coconut.TypeAliasType("Answers", '_coconut.typing.Sequence[ResourceRecord]')  # type: _coconut.typing.TypeAlias  #751 (line in Coconut source)
else:  #751 (line in Coconut source)
    Answers = _coconut_type_alias('Answers', '_coconut.typing.Sequence[ResourceRecord]', _coconut.globals())  #751 (line in Coconut source)


#: type AuthorityRecords = [ResourceRecord]
if TYPE_CHECKING:  #754 (line in Coconut source)
    AuthorityRecords = _coconut.TypeAliasType("AuthorityRecords", '_coconut.typing.Sequence[ResourceRecord]')  # type: _coconut.typing.TypeAlias  #754 (line in Coconut source)
else:  #754 (line in Coconut source)
    AuthorityRecords = _coconut_type_alias('AuthorityRecords', '_coconut.typing.Sequence[ResourceRecord]', _coconut.globals())  #754 (line in Coconut source)


#: type AdditionalRecords = [ResourceRecord]
if TYPE_CHECKING:  #757 (line in Coconut source)
    AdditionalRecords = _coconut.TypeAliasType("AdditionalRecords", '_coconut.typing.Sequence[ResourceRecord]')  # type: _coconut.typing.TypeAlias  #757 (line in Coconut source)
else:  #757 (line in Coconut source)
    AdditionalRecords = _coconut_type_alias('AdditionalRecords', '_coconut.typing.Sequence[ResourceRecord]', _coconut.globals())  #757 (line in Coconut source)



class DNSMessage(_coconut.NamedTuple("DNSMessage", [("header", 'DNSHeader'), ("ednsHeader", 'AnyEDNSheader'), ("question", '_coconut.typing.Sequence[Question]'), ("answer", 'Answers'), ("authority", 'AuthorityRecords'), ("additional", 'AdditionalRecords')])):  #760 (line in Coconut source)
    """
    data DNSMessage = DNSMessage
        { header :: DNSHeader
        , ednsHeader :: EDNSheader
        , question :: [Question]
        , answer :: Answers                -- to the question
        , authority :: AuthorityRecords    -- who would know
        , additional :: AdditionalRecords  -- what else may help
        }
    """  #777 (line in Coconut source)


    #: defaultQuery :: DNSMessage
    __slots__ = ()  #760 (line in Coconut source)
    _coconut_is_data = True  #760 (line in Coconut source)
    __match_args__ = ('header', 'ednsHeader', 'question', 'answer', 'authority', 'additional')  #760 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #760 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #760 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #760 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #760 (line in Coconut source)
    def __eq__(self, other):  #760 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #760 (line in Coconut source)
    def __hash__(self):  #760 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #760 (line in Coconut source)
    if not TYPE_CHECKING:  #760 (line in Coconut source)
        header: DNSHeader  #760 (line in Coconut source)
        ednsHeader: AnyEDNSheader  #760 (line in Coconut source)
        question: _coconut.typing.Sequence[Question]  #760 (line in Coconut source)
        answer: Answers  #760 (line in Coconut source)
        authority: AuthorityRecords  #760 (line in Coconut source)
        additional: AdditionalRecords  #760 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #760 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #760 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #760 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #760 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #760 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (header, ednsHeader, question, answer, authority, additional,) = _coconut.data_field_getters(6)  #760 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #760 (line in Coconut source)
    def __new__(cls,  #760 (line in Coconut source)
        header: DNSHeader=DNSHeader(),  #761 (line in Coconut source)
        ednsHeader: AnyEDNSheader=NoEDNS(),  #762 (line in Coconut source)
        question: _coconut.typing.Sequence[Question]=[],  #763 (line in Coconut source)
        answer: Answers=[],  #764 (line in Coconut source)
        authority: AuthorityRecords=[],  #765 (line in Coconut source)
        additional: AdditionalRecords=[]):  #766 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (header, ednsHeader, question, answer, authority, additional))  #760 (line in Coconut source)
    if not TYPE_CHECKING:  #760 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #760 (line in Coconut source)
        _field_defaults = {"header": __new__.__defaults__[0], "ednsHeader": __new__.__defaults__[1], "question": __new__.__defaults__[2], "answer": __new__.__defaults__[3], "authority": __new__.__defaults__[4], "additional": __new__.__defaults__[5]}  #760 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('header', 'ednsHeader', 'question', 'answer', 'authority', 'additional'))  #760 (line in Coconut source)

defaultQuery: DNSMessage = DNSMessage(ednsHeader=EDNSheader(defaultEDNS))  #781 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #781 (line in Coconut source)

#: defaultResponse :: DNSMessage
defaultResponse: DNSMessage = DNSMessage(  #784 (line in Coconut source)
    DNSHeader(0, DNSFlags(QR_Response(), authAnswer=True, recAvailable=True)))  #785 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #784 (line in Coconut source)


# What to change in a question:


class _coconut_union_FlagOp(_coconut.union_base):  #792 (line in Coconut source)
    """
    data FlagOp = FlagSet | FlagClear | FlagReset | FlagKeep
    -- sets a flag, clears it, gives it its default, or leaves it to the next
    --  FlagOp (a Monoid of the first that isn't FlagKeep)
    """  #797 (line in Coconut source)
    __slots__ = ()  #792 (line in Coconut source)
    if TYPE_CHECKING:  #792 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FlagSet], _coconut.typing.Type[FlagClear], _coconut.typing.Type[FlagReset], _coconut.typing.Type[FlagKeep]], ...]]'  #792 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FlagOp]]'  #792 (line in Coconut source)
    else:  #792 (line in Coconut source)
        _coconut_union_variants = ('FlagSet', 'FlagClear', 'FlagReset', 'FlagKeep')  #792 (line in Coconut source)

    def __mappend__(self: FlagOp, other: FlagOp) -> FlagOp:  # pyright: ignore[reportGeneralTypeIssues]  #807 (line in Coconut source)
        return (other if (_coconut.isinstance)(self, FlagKeep) else self)  #808 (line in Coconut source)


    @staticmethod  #811 (line in Coconut source)
    def __mempty__() -> FlagOp:  #812 (line in Coconut source)
        return FlagKeep()  #812 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #792 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FlagOp = _coconut.class_named(_coconut_py_str('FlagOp'))(_coconut_union_FlagOp)  #792 (line in Coconut source)
class FlagSet(_coconut_union_FlagOp, _coconut.collections.namedtuple("FlagSet", ()), _coconut.union_variant):  #798 (line in Coconut source)
    __slots__ = ()  #798 (line in Coconut source)
    _coconut_is_data = True  #798 (line in Coconut source)
    __match_args__ = ()  #798 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #798 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #798 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #798 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #798 (line in Coconut source)
    def __eq__(self, other):  #798 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #798 (line in Coconut source)
    def __hash__(self):  #798 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #798 (line in Coconut source)
    if not TYPE_CHECKING:  #798 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #798 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #798 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #798 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #798 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #798 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #798 (line in Coconut source)


class FlagClear(_coconut_union_FlagOp, _coconut.collections.namedtuple("FlagClear", ()), _coconut.union_variant):  #800 (line in Coconut source)
    __slots__ = ()  #800 (line in Coconut source)
    _coconut_is_data = True  #800 (line in Coconut source)
    __match_args__ = ()  #800 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #800 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #800 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #800 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #800 (line in Coconut source)
    def __eq__(self, other):  #800 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #800 (line in Coconut source)
    def __hash__(self):  #800 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #800 (line in Coconut source)
    if not TYPE_CHECKING:  #800 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #800 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #800 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #800 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #800 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #800 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #800 (line in Coconut source)


class FlagReset(_coconut_union_FlagOp, _coconut.collections.namedtuple("FlagReset", ()), _coconut.union_variant):  #802 (line in Coconut source)
    __slots__ = ()  #802 (line in Coconut source)
    _coconut_is_data = True  #802 (line in Coconut source)
    __match_args__ = ()  #802 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #802 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #802 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #802 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #802 (line in Coconut source)
    def __eq__(self, other):  #802 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #802 (line in Coconut source)
    def __hash__(self):  #802 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #802 (line in Coconut source)
    if not TYPE_CHECKING:  #802 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #802 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #802 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #802 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #802 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #802 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #802 (line in Coconut source)


class FlagKeep(_coconut_union_FlagOp, _coconut.collections.namedtuple("FlagKeep", ()), _coconut.union_variant):  #804 (line in Coconut source)
    __slots__ = ()  #804 (line in Coconut source)
    _coconut_is_data = True  #804 (line in Coconut source)
    __match_args__ = ()  #804 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #804 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #804 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #804 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #804 (line in Coconut source)
    def __eq__(self, other):  #804 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #804 (line in Coconut source)
    def __hash__(self):  #804 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #804 (line in Coconut source)
    if not TYPE_CHECKING:  #804 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #804 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #804 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #804 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #804 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #804 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #804 (line in Coconut source)


if TYPE_CHECKING:  #792 (line in Coconut source)
    FlagOp: _coconut.typing.TypeAlias = FlagSet | FlagClear | FlagReset | FlagKeep  #792 (line in Coconut source)
else:  #792 (line in Coconut source)
    _coconut_union_FlagOp.__union_variants__ = (FlagSet, FlagClear, FlagReset, FlagKeep)  #792 (line in Coconut source)
    _coconut_union_FlagOp.__union__ = _coconut_union_FlagOp  #792 (line in Coconut source)
    FlagOp = _coconut_union_FlagOp  #792 (line in Coconut source)

class _coconut_union_ODataOp(_coconut.union_base):  #815 (line in Coconut source)
    """
    data ODataOp = ODataAdd [OData] | ODataSet [OData]
    -- adds options, or replaces them all
    """  #819 (line in Coconut source)
    __slots__ = ()  #815 (line in Coconut source)
    if TYPE_CHECKING:  #815 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ODataAdd], _coconut.typing.Type[ODataSet]], ...]]'  #815 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ODataOp]]'  #815 (line in Coconut source)
    else:  #815 (line in Coconut source)
        _coconut_union_variants = ('ODataAdd', 'ODataSet')  #815 (line in Coconut source)

    if TYPE_CHECKING:  #825 (line in Coconut source)
        def __mappend__(self: ODataOp, other: ODataOp) -> ODataOp:  # pyright: ignore[reportGeneralTypeIssues]  #825 (line in Coconut source)

            if _coconut.isinstance(self, ODataAdd) and _coconut.isinstance(other, ODataAdd):  #827 (line in Coconut source)
                _coconut_case_xs_0 = self.options  #827 (line in Coconut source)
                _coconut_case_ys_0 = other.options  #827 (line in Coconut source)
                return ODataAdd([*_coconut_case_xs_0, *_coconut_case_ys_0])  #827 (line in Coconut source)
            if _coconut.isinstance(self, ODataAdd) and _coconut.isinstance(other, ODataSet):  #828 (line in Coconut source)
                _coconut_case_xs_1 = self.options  #828 (line in Coconut source)
                _coconut_case_ys_1 = other.options  #828 (line in Coconut source)
                return ODataSet([*_coconut_case_xs_1, *_coconut_case_ys_1])  #828 (line in Coconut source)
            op = _coconut_sentinel  #829 (line in Coconut source)
            return op  #829 (line in Coconut source)

    else:  #825 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'ODataOp', "return": 'ODataOp'}, classdict=_coconut.locals())  #825 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #825 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #825 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #825 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #825 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #825 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #825 (line in Coconut source)
            if not _coconut_match_check_4:  #827 (line in Coconut source)
                if not TYPE_CHECKING:  #827 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], ODataAdd)) if _coconut_match_args_len == 2 else False  #827 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #827 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #827 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_args[0]  #827 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_args[1]  #827 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_49, ODataAdd))) and (_coconut.isinstance(_coconut_match_temp_50, ODataAdd)):  #827 (line in Coconut source)
                            _coconut_match_temp_51 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is ODataAdd and _coconut.len(_coconut_match_temp_49) == 1 else _coconut_match_data_fields(_coconut_match_temp_49, ODataAdd, 'ODataAdd', 1)  #827 (line in Coconut source)
                            _coconut_match_temp_52 = _coconut_match_temp_50 if _coconut_type(_coconut_match_temp_50) is ODataAdd and _coconut.len(_coconut_match_temp_50) == 1 else _coconut_match_data_fields(_coconut_match_temp_50, ODataAdd, 'ODataAdd', 1)  #827 (line in Coconut source)
                            if (_coconut_match_temp_51 is not None) and (_coconut_match_temp_52 is not None):  #827 (line in Coconut source)
                                _coconut_match_set_name_xs = _coconut_match_temp_51[0]  #827 (line in Coconut source)
                                _coconut_match_set_name_ys = _coconut_match_temp_52[0]  #827 (line in Coconut source)
                                if not _coconut_match_kwargs:  #827 (line in Coconut source)
                                    _coconut_match_check_4 = True  #827 (line in Coconut source)
                    if _coconut_match_check_4:  #827 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #827 (line in Coconut source)
                        ys = _coconut_match_set_name_ys  #827 (line in Coconut source)

                        return ODataAdd([*xs, *ys])  #827 (line in Coconut source)

            if not _coconut_match_check_4:  #828 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #828 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #828 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_args[0]  #828 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_args[1]  #828 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_53, ODataAdd))) and (_coconut.isinstance(_coconut_match_temp_54, ODataSet)):  #828 (line in Coconut source)
                            _coconut_match_temp_55 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is ODataAdd and _coconut.len(_coconut_match_temp_53) == 1 else _coconut_match_data_fields(_coconut_match_temp_53, ODataAdd, 'ODataAdd', 1)  #828 (line in Coconut source)
                            _coconut_match_temp_56 = _coconut_match_temp_54 if _coconut_type(_coconut_match_temp_54) is ODataSet and _coconut.len(_coconut_match_temp_54) == 1 else _coconut_match_data_fields(_coconut_match_temp_54, ODataSet, 'ODataSet', 1)  #828 (line in Coconut source)
                            if (_coconut_match_temp_55 is not None) and (_coconut_match_temp_56 is not None):  #828 (line in Coconut source)
                                _coconut_match_set_name_xs = _coconut_match_temp_55[0]  #828 (line in Coconut source)
                                _coconut_match_set_name_ys = _coconut_match_temp_56[0]  #828 (line in Coconut source)
                                if not _coconut_match_kwargs:  #828 (line in Coconut source)
                                    _coconut_match_check_4 = True  #828 (line in Coconut source)
                    if _coconut_match_check_4:  #828 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #828 (line in Coconut source)
                        ys = _coconut_match_set_name_ys  #828 (line in Coconut source)

                        return ODataSet([*xs, *ys])  #828 (line in Coconut source)

            if not _coconut_match_check_4:  #829 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("op" not in _coconut_match_kwargs):  #829 (line in Coconut source)
                    _coconut_match_set_name_op = _coconut_match_args[0]  #829 (line in Coconut source)
                    if not _coconut_match_kwargs:  #829 (line in Coconut source)
                        _coconut_match_check_4 = True  #829 (line in Coconut source)
                if _coconut_match_check_4:  #829 (line in Coconut source)
                    op = _coconut_match_set_name_op  #829 (line in Coconut source)

                    return op  #829 (line in Coconut source)


            if _coconut_match_check_4 is False:  #825 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__', _coconut_match_args, _coconut_match_kwargs)  #825 (line in Coconut source)




    @staticmethod  #831 (line in Coconut source)
    def __mempty__() -> ODataOp:  #832 (line in Coconut source)
        return ODataAdd([])  #832 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #815 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ODataOp = _coconut.class_named(_coconut_py_str('ODataOp'))(_coconut_union_ODataOp)  #815 (line in Coconut source)
class ODataAdd(_coconut_union_ODataOp, _coconut.NamedTuple("ODataAdd", [("options", '_coconut.typing.Sequence[OData]')]), _coconut.union_variant):  #820 (line in Coconut source)
    __slots__ = ()  #820 (line in Coconut source)
    _coconut_is_data = True  #820 (line in Coconut source)
    __match_args__ = ('options',)  #820 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #820 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #820 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #820 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #820 (line in Coconut source)
    def __eq__(self, other):  #820 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #820 (line in Coconut source)
    def __hash__(self):  #820 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #820 (line in Coconut source)
    if not TYPE_CHECKING:  #820 (line in Coconut source)
        options: _coconut.typing.Sequence[OData]  #820 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #820 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #820 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #820 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #820 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #820 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (options,) = _coconut.data_field_getters(1)  #820 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #820 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('options',))  #820 (line in Coconut source)

class ODataSet(_coconut_union_ODataOp, _coconut.NamedTuple("ODataSet", [("options", '_coconut.typing.Sequence[OData]')]), _coconut.union_variant):  #822 (line in Coconut source)
    __slots__ = ()  #822 (line in Coconut source)
    _coconut_is_data = True  #822 (line in Coconut source)
    __match_args__ = ('options',)  #822 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #822 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #822 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #822 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #822 (line in Coconut source)
    def __eq__(self, other):  #822 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #822 (line in Coconut source)
    def __hash__(self):  #822 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #822 (line in Coconut source)
    if not TYPE_CHECKING:  #822 (line in Coconut source)
        options: _coconut.typing.Sequence[OData]  #822 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #822 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #822 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #822 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #822 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #822 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (options,) = _coconut.data_field_getters(1)  #822 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #822 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('options',))  #822 (line in Coconut source)

if TYPE_CHECKING:  #815 (line in Coconut source)
    ODataOp: _coconut.typing.TypeAlias = ODataAdd | ODataSet  #815 (line in Coconut source)
else:  #815 (line in Coconut source)
    _coconut_union_ODataOp.__union_variants__ = (ODataAdd, ODataSet)  #815 (line in Coconut source)
    _coconut_union_ODataOp.__union__ = _coconut_union_ODataOp  #815 (line in Coconut source)
    ODataOp = _coconut_union_ODataOp  #815 (line in Coconut source)

def _one_of_each(options: _coconut.typing.Sequence[OData]) -> T.List[OData]:  #835 (line in Coconut source)
    """The first option with each code."""  #836 (line in Coconut source)
    _coconut_where_firsts_0 = {odataToOptCode(option): option for option in reversed(options)}  #844 (line in Coconut source)


    return (  #837 (line in Coconut source)
        (list)(  #842 (line in Coconut source)
        (map)(_coconut_where_firsts_0.__getitem__,  #841 (line in Coconut source)
        (dict.fromkeys)(  #840 (line in Coconut source)
        (map)(odataToOptCode, options)))))  #839 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one_of_each)  #835 (line in Coconut source)


class QueryControls(_coconut.NamedTuple("QueryControls", [("rdBit", 'FlagOp'), ("adBit", 'FlagOp'), ("cdBit", 'FlagOp'), ("extEn", 'FlagOp'), ("extVn", 'Maybe[int]'), ("extSz", 'Maybe[int]'), ("extDO", 'FlagOp'), ("extOd", 'ODataOp')])):  #847 (line in Coconut source)
    """
    data QueryControls
    -- a Monoid of changes to the header of a question, made by rdFlag and the others:
    --  rdFlag(FlagClear()) <> doFlag(FlagSet())
    """  #861 (line in Coconut source)

    __slots__ = ()  #847 (line in Coconut source)
    _coconut_is_data = True  #847 (line in Coconut source)
    __match_args__ = ('rdBit', 'adBit', 'cdBit', 'extEn', 'extVn', 'extSz', 'extDO', 'extOd')  #847 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #847 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #847 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #847 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #847 (line in Coconut source)
    def __eq__(self, other):  #847 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #847 (line in Coconut source)
    def __hash__(self):  #847 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #847 (line in Coconut source)
    if not TYPE_CHECKING:  #847 (line in Coconut source)
        rdBit: FlagOp  #847 (line in Coconut source)
        adBit: FlagOp  #847 (line in Coconut source)
        cdBit: FlagOp  #847 (line in Coconut source)
        extEn: FlagOp  #847 (line in Coconut source)
        extVn: Maybe[int]  #847 (line in Coconut source)
        extSz: Maybe[int]  #847 (line in Coconut source)
        extDO: FlagOp  #847 (line in Coconut source)
        extOd: ODataOp  #847 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #847 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #847 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #847 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #847 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #847 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rdBit, adBit, cdBit, extEn, extVn, extSz, extDO, extOd,) = _coconut.data_field_getters(8)  #847 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #847 (line in Coconut source)
    def __new__(cls,  #847 (line in Coconut source)
        rdBit: FlagOp=FlagKeep(),  #848 (line in Coconut source)
        adBit: FlagOp=FlagKeep(),  #849 (line in Coconut source)
        cdBit: FlagOp=FlagKeep(),  #850 (line in Coconut source)
        extEn: FlagOp=FlagKeep(),  #851 (line in Coconut source)
        extVn: Maybe[int]=nothing,  #852 (line in Coconut source)
        extSz: Maybe[int]=nothing,  #853 (line in Coconut source)
        extDO: FlagOp=FlagKeep(),  #854 (line in Coconut source)
        extOd: ODataOp=ODataAdd([])):  #855 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (rdBit, adBit, cdBit, extEn, extVn, extSz, extDO, extOd))  #847 (line in Coconut source)
    if not TYPE_CHECKING:  #847 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7]}  #847 (line in Coconut source)
        _field_defaults = {"rdBit": __new__.__defaults__[0], "adBit": __new__.__defaults__[1], "cdBit": __new__.__defaults__[2], "extEn": __new__.__defaults__[3], "extVn": __new__.__defaults__[4], "extSz": __new__.__defaults__[5], "extDO": __new__.__defaults__[6], "extOd": __new__.__defaults__[7]}  #847 (line in Coconut source)

    def __mappend__(self, other: QueryControls) -> QueryControls:  #863 (line in Coconut source)
        return QueryControls(  #863 (line in Coconut source)
            self.rdBit.__mappend__(other.rdBit),  #864 (line in Coconut source)
            self.adBit.__mappend__(other.adBit),  #865 (line in Coconut source)
            self.cdBit.__mappend__(other.cdBit),  #866 (line in Coconut source)
            self.extEn.__mappend__(other.extEn),  #867 (line in Coconut source)
            self.extVn if (isinstance)(self.extVn, Just) else other.extVn,  #868 (line in Coconut source)
            self.extSz if (isinstance)(self.extSz, Just) else other.extSz,  #869 (line in Coconut source)
            self.extDO.__mappend__(other.extDO),  #870 (line in Coconut source)
            self.extOd.__mappend__(other.extOd))  #871 (line in Coconut source)


    @staticmethod  #874 (line in Coconut source)
    def __mempty__() -> QueryControls:  #875 (line in Coconut source)
        return QueryControls()  #875 (line in Coconut source)


    def __show__(self) -> str:  #877 (line in Coconut source)
        _coconut_where_codes_0 = [repr(odataToOptCode(option)) for option in _one_of_each(self.extOd.options)]  #892 (line in Coconut source)


        return (",".join(  #889 (line in Coconut source)
            (_coconut.filter)(bool, [  #888 (line in Coconut source)
                _show_flag("rd", self.rdBit),  #879 (line in Coconut source)
                _show_flag("ad", self.adBit),  #880 (line in Coconut source)
                _show_flag("cd", self.cdBit),  #881 (line in Coconut source)
                _show_flag("edns.enabled", self.extEn),  #882 (line in Coconut source)
                maybe("", "edns.version:{}".format, self.extVn),  #883 (line in Coconut source)
                maybe("", "edns.udpsize:{}".format, self.extSz),  #884 (line in Coconut source)
                _show_flag("edns.dobit", self.extDO),  #885 (line in Coconut source)
                f"edns.options:[{','.join(_coconut_where_codes_0)}]" if _coconut_where_codes_0 else ""])))  #886 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rdBit', 'adBit', 'cdBit', 'extEn', 'extVn', 'extSz', 'extDO', 'extOd'))  #891 (line in Coconut source)

if TYPE_CHECKING:  #896 (line in Coconut source)
    def _show_flag(name: str, op: FlagOp) -> str:  #896 (line in Coconut source)

        if _coconut.isinstance(op, FlagSet):  #898 (line in Coconut source)
            return f"{name}:1"  #898 (line in Coconut source)
        if _coconut.isinstance(op, FlagClear):  #899 (line in Coconut source)
            return f"{name}:0"  #899 (line in Coconut source)
        return ""  #900 (line in Coconut source)


else:  #896 (line in Coconut source)
    @_coconut_match_params('2 name, op', {"name": 'str', "op": 'FlagOp', "return": 'str'})  #896 (line in Coconut source)
    def _show_flag(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #896 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #896 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #896 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #896 (line in Coconut source)
        if not _coconut_match_check_5:  #898 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #898 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #898 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1]  #898 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, FlagSet):  #898 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_temp_57 if _coconut_type(_coconut_match_temp_57) is FlagSet and _coconut.len(_coconut_match_temp_57) == 0 else _coconut_match_data_fields(_coconut_match_temp_57, FlagSet, 'FlagSet', 0)  #898 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #898 (line in Coconut source)
                        if not _coconut_match_kwargs:  #898 (line in Coconut source)
                            _coconut_match_check_5 = True  #898 (line in Coconut source)
            if _coconut_match_check_5:  #898 (line in Coconut source)
                name = _coconut_match_set_name_name  #898 (line in Coconut source)

                return f"{name}:1"  #898 (line in Coconut source)

        if not _coconut_match_check_5:  #899 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #899 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #899 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1]  #899 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, FlagClear):  #899 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_temp_59 if _coconut_type(_coconut_match_temp_59) is FlagClear and _coconut.len(_coconut_match_temp_59) == 0 else _coconut_match_data_fields(_coconut_match_temp_59, FlagClear, 'FlagClear', 0)  #899 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #899 (line in Coconut source)
                        if not _coconut_match_kwargs:  #899 (line in Coconut source)
                            _coconut_match_check_5 = True  #899 (line in Coconut source)
            if _coconut_match_check_5:  #899 (line in Coconut source)
                name = _coconut_match_set_name_name  #899 (line in Coconut source)

                return f"{name}:0"  #899 (line in Coconut source)

        if not _coconut_match_check_5:  #900 (line in Coconut source)
            if _coconut_match_args_len == 2:  #900 (line in Coconut source)
                if not _coconut_match_kwargs:  #900 (line in Coconut source)
                    _coconut_match_check_5 = True  #900 (line in Coconut source)
            if _coconut_match_check_5:  #900 (line in Coconut source)

                return ""  #900 (line in Coconut source)



        if _coconut_match_check_5 is False:  #896 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_flag', _coconut_match_args, _coconut_match_kwargs)  #896 (line in Coconut source)




def rdFlag(op: FlagOp) -> QueryControls:  #903 (line in Coconut source)
    """
    rdFlag :: FlagOp -> QueryControls
    -- whether the server should ask others
    """  #907 (line in Coconut source)
    return QueryControls(rdBit=op)  #908 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rdFlag)  #903 (line in Coconut source)


def adFlag(op: FlagOp) -> QueryControls:  #911 (line in Coconut source)
    """
    adFlag :: FlagOp -> QueryControls
    -- whether to say if the signatures were checked
    """  #915 (line in Coconut source)
    return QueryControls(adBit=op)  #916 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adFlag)  #911 (line in Coconut source)


def cdFlag(op: FlagOp) -> QueryControls:  #919 (line in Coconut source)
    """
    cdFlag :: FlagOp -> QueryControls
    -- whether the server shouldn't check signatures
    """  #923 (line in Coconut source)
    return QueryControls(cdBit=op)  #924 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cdFlag)  #919 (line in Coconut source)


def doFlag(op: FlagOp) -> QueryControls:  #927 (line in Coconut source)
    """
    doFlag :: FlagOp -> QueryControls
    -- whether to send the signatures
    """  #931 (line in Coconut source)
    return QueryControls(extDO=op)  #932 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doFlag)  #927 (line in Coconut source)


def ednsEnabled(op: FlagOp) -> QueryControls:  #935 (line in Coconut source)
    """ednsEnabled :: FlagOp -> QueryControls"""  #936 (line in Coconut source)
    return QueryControls(extEn=op)  #937 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ednsEnabled)  #935 (line in Coconut source)


def ednsSetVersion(version: Maybe[int]) -> QueryControls:  #940 (line in Coconut source)
    """ednsSetVersion :: Maybe Word8 -> QueryControls"""  #941 (line in Coconut source)
    return QueryControls(extVn=version)  #942 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ednsSetVersion)  #940 (line in Coconut source)


def ednsSetUdpSize(size: Maybe[int]) -> QueryControls:  #945 (line in Coconut source)
    """ednsSetUdpSize :: Maybe Word16 -> QueryControls"""  #946 (line in Coconut source)
    return QueryControls(extSz=size)  #947 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ednsSetUdpSize)  #945 (line in Coconut source)


def ednsSetOptions(op: ODataOp) -> QueryControls:  #950 (line in Coconut source)
    """ednsSetOptions :: ODataOp -> QueryControls"""  #951 (line in Coconut source)
    return QueryControls(extOd=op)  #952 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ednsSetOptions)  #950 (line in Coconut source)


if TYPE_CHECKING:  #955 (line in Coconut source)
    def _applied(op: FlagOp, default: bool) -> bool:  #955 (line in Coconut source)
        """The flag after a FlagOp."""  #955 (line in Coconut source)

        if _coconut.isinstance(op, FlagSet):  #958 (line in Coconut source)
            return True  #958 (line in Coconut source)
        if _coconut.isinstance(op, FlagClear):  #959 (line in Coconut source)
            return False  #959 (line in Coconut source)
        return default  #960 (line in Coconut source)


# Making messages:


else:  #955 (line in Coconut source)
    @_coconut_match_params('1 op, default', {"op": 'FlagOp', "default": 'bool', "return": 'bool'})  #955 (line in Coconut source)
    def _applied(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #955 (line in Coconut source)
        """The flag after a FlagOp."""  #955 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #955 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #955 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #955 (line in Coconut source)
        if not _coconut_match_check_6:  #958 (line in Coconut source)
            if _coconut_match_args_len == 2:  #958 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0]  #958 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_61, FlagSet):  #958 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_temp_61 if _coconut_type(_coconut_match_temp_61) is FlagSet and _coconut.len(_coconut_match_temp_61) == 0 else _coconut_match_data_fields(_coconut_match_temp_61, FlagSet, 'FlagSet', 0)  #958 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #958 (line in Coconut source)
                        if not _coconut_match_kwargs:  #958 (line in Coconut source)
                            _coconut_match_check_6 = True  #958 (line in Coconut source)
            if _coconut_match_check_6:  #958 (line in Coconut source)

                return True  #958 (line in Coconut source)

        if not _coconut_match_check_6:  #959 (line in Coconut source)
            if _coconut_match_args_len == 2:  #959 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0]  #959 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_63, FlagClear):  #959 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_temp_63 if _coconut_type(_coconut_match_temp_63) is FlagClear and _coconut.len(_coconut_match_temp_63) == 0 else _coconut_match_data_fields(_coconut_match_temp_63, FlagClear, 'FlagClear', 0)  #959 (line in Coconut source)
                    if _coconut_match_temp_64 is not None:  #959 (line in Coconut source)
                        if not _coconut_match_kwargs:  #959 (line in Coconut source)
                            _coconut_match_check_6 = True  #959 (line in Coconut source)
            if _coconut_match_check_6:  #959 (line in Coconut source)

                return False  #959 (line in Coconut source)

        if not _coconut_match_check_6:  #960 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("default" in _coconut_match_kwargs)):  #960 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("default")  #960 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_match_temp_65  #960 (line in Coconut source)
                if not _coconut_match_kwargs:  #960 (line in Coconut source)
                    _coconut_match_check_6 = True  #960 (line in Coconut source)
            if _coconut_match_check_6:  #960 (line in Coconut source)
                default = _coconut_match_set_name_default  #960 (line in Coconut source)

                return default  #960 (line in Coconut source)






        if _coconut_match_check_6 is False:  #955 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _applied', _coconut_match_args, _coconut_match_kwargs)  #955 (line in Coconut source)




@_coconut_tco  #966 (line in Coconut source)
def makeEmptyQuery(ctls: QueryControls) -> DNSMessage:  #966 (line in Coconut source)
    """
    makeEmptyQuery :: QueryControls -> DNSMessage
    -- without a question
    """  #970 (line in Coconut source)
    return _coconut_tail_call_of(defaultQuery._replace)(  #971 (line in Coconut source)
        header=DNSHeader(  #972 (line in Coconut source)
            0,  #973 (line in Coconut source)
            defaultDNSFlags._replace(  #974 (line in Coconut source)
                recDesired=_applied(ctls.rdBit, defaultDNSFlags.recDesired),  #975 (line in Coconut source)
                authenData=_applied(ctls.adBit, defaultDNSFlags.authenData),  #976 (line in Coconut source)
                chkDisable=_applied(ctls.cdBit, defaultDNSFlags.chkDisable))),  #977 (line in Coconut source)
        ednsHeader=NoEDNS() if (_coconut.isinstance)(ctls.extEn, FlagClear) else EDNSheader(  #980 (line in Coconut source)
            EDNS(  #981 (line in Coconut source)
                fromMaybe(defaultEDNS.ednsVersion, ctls.extVn),  #982 (line in Coconut source)
                fromMaybe(defaultEDNS.ednsUdpSize, ctls.extSz),  #983 (line in Coconut source)
                _applied(ctls.extDO, defaultEDNS.ednsDnssecOk),  #984 (line in Coconut source)
                _one_of_each(ctls.extOd.options))))  #985 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeEmptyQuery)  #966 (line in Coconut source)


@_coconut_tco  #991 (line in Coconut source)
def makeQuery(number: Identifier, q: Question, ctls: QueryControls) -> DNSMessage:  #991 (line in Coconut source)
    """
    makeQuery :: Identifier -> Question -> QueryControls -> DNSMessage
    """  #994 (line in Coconut source)
    _coconut_where_query_0 = makeEmptyQuery(ctls)  #996 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_query_0._replace)(header=_coconut_where_query_0.header._replace(identifier=number), question=[q,])  #995 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeQuery)  #991 (line in Coconut source)


@_coconut_tco  #999 (line in Coconut source)
def makeResponse(number: Identifier, q: Question, answers: Answers) -> DNSMessage:  #999 (line in Coconut source)
    """
    makeResponse :: Identifier -> Question -> Answers -> DNSMessage
    """  #1002 (line in Coconut source)
    return _coconut_tail_call_of(defaultResponse._replace)(  #1003 (line in Coconut source)
        header=defaultResponse.header._replace(identifier=number),  #1004 (line in Coconut source)
        question=[q,],  #1005 (line in Coconut source)
        answer=answers)  #1006 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeResponse)  #999 (line in Coconut source)


__all__ = [  #1010 (line in Coconut source)
    "Domain",  #1011 (line in Coconut source)
    "Mailbox",  #1012 (line in Coconut source)
    "TYPE",  #1013 (line in Coconut source)
    "toTYPE",  #1014 (line in Coconut source)
    "A",  #1015 (line in Coconut source)
    "NS",  #1016 (line in Coconut source)
    "CNAME",  #1017 (line in Coconut source)
    "SOA",  #1018 (line in Coconut source)
    "NULL",  #1019 (line in Coconut source)
    "PTR",  #1020 (line in Coconut source)
    "MX",  #1021 (line in Coconut source)
    "TXT",  #1022 (line in Coconut source)
    "RP",  #1023 (line in Coconut source)
    "AAAA",  #1024 (line in Coconut source)
    "SRV",  #1025 (line in Coconut source)
    "DNAME",  #1026 (line in Coconut source)
    "OPT",  #1027 (line in Coconut source)
    "DS",  #1028 (line in Coconut source)
    "RRSIG",  #1029 (line in Coconut source)
    "NSEC",  #1030 (line in Coconut source)
    "DNSKEY",  #1031 (line in Coconut source)
    "NSEC3",  #1032 (line in Coconut source)
    "NSEC3PARAM",  #1033 (line in Coconut source)
    "TLSA",  #1034 (line in Coconut source)
    "CDS",  #1035 (line in Coconut source)
    "CDNSKEY",  #1036 (line in Coconut source)
    "CSYNC",  #1037 (line in Coconut source)
    "AXFR",  #1038 (line in Coconut source)
    "ANY",  #1039 (line in Coconut source)
    "CAA",  #1040 (line in Coconut source)
    "RCODE",  #1041 (line in Coconut source)
    "toRCODE",  #1042 (line in Coconut source)
    "NoErr",  #1043 (line in Coconut source)
    "FormatErr",  #1044 (line in Coconut source)
    "ServFail",  #1045 (line in Coconut source)
    "NameErr",  #1046 (line in Coconut source)
    "NotImpl",  #1047 (line in Coconut source)
    "Refused",  #1048 (line in Coconut source)
    "YXDomain",  #1049 (line in Coconut source)
    "YXRRSet",  #1050 (line in Coconut source)
    "NXRRSet",  #1051 (line in Coconut source)
    "NotAuth",  #1052 (line in Coconut source)
    "NotZone",  #1053 (line in Coconut source)
    "BadVers",  #1054 (line in Coconut source)
    "BadKey",  #1055 (line in Coconut source)
    "BadTime",  #1056 (line in Coconut source)
    "BadMode",  #1057 (line in Coconut source)
    "BadName",  #1058 (line in Coconut source)
    "BadAlg",  #1059 (line in Coconut source)
    "BadTrunc",  #1060 (line in Coconut source)
    "BadCookie",  #1061 (line in Coconut source)
    "BadRCODE",  #1062 (line in Coconut source)
    "DNSError",  #1063 (line in Coconut source)
    "SequenceNumberMismatch",  #1064 (line in Coconut source)
    "QuestionMismatch",  #1065 (line in Coconut source)
    "InvalidAXFRLookup",  #1066 (line in Coconut source)
    "RetryLimitExceeded",  #1067 (line in Coconut source)
    "TimeoutExpired",  #1068 (line in Coconut source)
    "UnexpectedRDATA",  #1069 (line in Coconut source)
    "IllegalDomain",  #1070 (line in Coconut source)
    "FormatError",  #1071 (line in Coconut source)
    "ServerFailure",  #1072 (line in Coconut source)
    "NameError_",  #1073 (line in Coconut source)
    "NotImplemented_",  #1074 (line in Coconut source)
    "OperationRefused",  #1075 (line in Coconut source)
    "BadOptRecord",  #1076 (line in Coconut source)
    "BadConfiguration",  #1077 (line in Coconut source)
    "NetworkFailure",  #1078 (line in Coconut source)
    "DecodeError",  #1079 (line in Coconut source)
    "UnknownDNSError",  #1080 (line in Coconut source)
    "OptCode",  #1081 (line in Coconut source)
    "toOptCode",  #1082 (line in Coconut source)
    "NSID",  #1083 (line in Coconut source)
    "DAU",  #1084 (line in Coconut source)
    "DHU",  #1085 (line in Coconut source)
    "N3U",  #1086 (line in Coconut source)
    "ClientSubnet",  #1087 (line in Coconut source)
    "OData",  #1088 (line in Coconut source)
    "OD_NSID",  #1089 (line in Coconut source)
    "OD_DAU",  #1090 (line in Coconut source)
    "OD_DHU",  #1091 (line in Coconut source)
    "OD_N3U",  #1092 (line in Coconut source)
    "OD_ClientSubnet",  #1093 (line in Coconut source)
    "OD_ECSgeneric",  #1094 (line in Coconut source)
    "UnknownOData",  #1095 (line in Coconut source)
    "odataToOptCode",  #1096 (line in Coconut source)
    "EDNS",  #1097 (line in Coconut source)
    "defaultEDNS",  #1098 (line in Coconut source)
    "maxUdpSize",  #1099 (line in Coconut source)
    "minUdpSize",  #1100 (line in Coconut source)
    "AnyEDNSheader",  #1101 (line in Coconut source)
    "EDNSheader",  #1102 (line in Coconut source)
    "NoEDNS",  #1103 (line in Coconut source)
    "InvalidEDNS",  #1104 (line in Coconut source)
    "ifEDNS",  #1105 (line in Coconut source)
    "mapEDNS",  #1106 (line in Coconut source)
    "QorR",  #1107 (line in Coconut source)
    "QR_Query",  #1108 (line in Coconut source)
    "QR_Response",  #1109 (line in Coconut source)
    "OPCODE",  #1110 (line in Coconut source)
    "OP_STD",  #1111 (line in Coconut source)
    "OP_INV",  #1112 (line in Coconut source)
    "OP_SSR",  #1113 (line in Coconut source)
    "OP_NOTIFY",  #1114 (line in Coconut source)
    "OP_UPDATE",  #1115 (line in Coconut source)
    "toOPCODE",  #1116 (line in Coconut source)
    "fromOPCODE",  #1117 (line in Coconut source)
    "DNSFlags",  #1118 (line in Coconut source)
    "defaultDNSFlags",  #1119 (line in Coconut source)
    "Identifier",  #1120 (line in Coconut source)
    "DNSHeader",  #1121 (line in Coconut source)
    "Question",  #1122 (line in Coconut source)
    "CLASS",  #1123 (line in Coconut source)
    "classIN",  #1124 (line in Coconut source)
    "TTL",  #1125 (line in Coconut source)
    "RDREP_RRSIG",  #1126 (line in Coconut source)
    "RD_RRSIG",  #1127 (line in Coconut source)
    "dnsTime",  #1128 (line in Coconut source)
    "RData",  #1129 (line in Coconut source)
    "RD_A",  #1130 (line in Coconut source)
    "RD_NS",  #1131 (line in Coconut source)
    "RD_CNAME",  #1132 (line in Coconut source)
    "RD_SOA",  #1133 (line in Coconut source)
    "RD_NULL",  #1134 (line in Coconut source)
    "RD_PTR",  #1135 (line in Coconut source)
    "RD_MX",  #1136 (line in Coconut source)
    "RD_TXT",  #1137 (line in Coconut source)
    "RD_RP",  #1138 (line in Coconut source)
    "RD_AAAA",  #1139 (line in Coconut source)
    "RD_SRV",  #1140 (line in Coconut source)
    "RD_DNAME",  #1141 (line in Coconut source)
    "RD_OPT",  #1142 (line in Coconut source)
    "RD_DS",  #1143 (line in Coconut source)
    "RD_NSEC",  #1144 (line in Coconut source)
    "RD_DNSKEY",  #1145 (line in Coconut source)
    "RD_NSEC3",  #1146 (line in Coconut source)
    "RD_NSEC3PARAM",  #1147 (line in Coconut source)
    "RD_TLSA",  #1148 (line in Coconut source)
    "RD_CDS",  #1149 (line in Coconut source)
    "RD_CDNSKEY",  #1150 (line in Coconut source)
    "RD_CAA",  #1151 (line in Coconut source)
    "UnknownRData",  #1152 (line in Coconut source)
    "ResourceRecord",  #1153 (line in Coconut source)
    "Answers",  #1154 (line in Coconut source)
    "AuthorityRecords",  #1155 (line in Coconut source)
    "AdditionalRecords",  #1156 (line in Coconut source)
    "DNSMessage",  #1157 (line in Coconut source)
    "defaultQuery",  #1158 (line in Coconut source)
    "defaultResponse",  #1159 (line in Coconut source)
    "FlagOp",  #1160 (line in Coconut source)
    "FlagSet",  #1161 (line in Coconut source)
    "FlagClear",  #1162 (line in Coconut source)
    "FlagReset",  #1163 (line in Coconut source)
    "FlagKeep",  #1164 (line in Coconut source)
    "ODataOp",  #1165 (line in Coconut source)
    "ODataAdd",  #1166 (line in Coconut source)
    "ODataSet",  #1167 (line in Coconut source)
    "QueryControls",  #1168 (line in Coconut source)
    "rdFlag",  #1169 (line in Coconut source)
    "adFlag",  #1170 (line in Coconut source)
    "cdFlag",  #1171 (line in Coconut source)
    "doFlag",  #1172 (line in Coconut source)
    "ednsEnabled",  #1173 (line in Coconut source)
    "ednsSetVersion",  #1174 (line in Coconut source)
    "ednsSetUdpSize",  #1175 (line in Coconut source)
    "ednsSetOptions",  #1176 (line in Coconut source)
    "makeEmptyQuery",  #1177 (line in Coconut source)
    "makeQuery",  #1178 (line in Coconut source)
    "makeResponse"]  #1179 (line in Coconut source)
