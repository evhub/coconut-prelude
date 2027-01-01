#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x627e5116

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/System/Console/Terminfo/Base.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Console.Terminfo.Base: what a terminal can do, and what to write to
it to make it do so, from the system's terminfo database.

This reads the database's files itself, so any number of terminals can be
asked about at once. Output is a str here: Haskell's TermOutput also holds
delays for slow terminals ("$<5>"), which are left out.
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



import os as _os  #10 (line in Coconut source)
import re as _re  #11 (line in Coconut source)
import struct as _struct  #12 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.classes import Monadic  #15 (line in Coconut source)
from prelude.base.io import IO  #16 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import Unit  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)


class SetupTermError(Exception):  #20 (line in Coconut source)
    """
    data SetupTermError; instance Exception SetupTermError
    -- there's nothing about this terminal in the database
    """  #24 (line in Coconut source)

    def __str__(self) -> str:  #26 (line in Coconut source)
        return f"setupTerm: {self.args[0]}"  #26 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #26 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #26 (line in Coconut source)

class Terminal(_coconut.NamedTuple("Terminal", [("name", 'str'), ("flags", 'frozenset[str]'), ("numbers", 'T.Any'), ("strings", 'T.Any')])):  #29 (line in Coconut source)
    """data Terminal -- everything that's known about a terminal"""  #30 (line in Coconut source)

    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('name', 'flags', 'numbers', 'strings')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        name: str  #29 (line in Coconut source)
        flags: frozenset[str]  #29 (line in Coconut source)
        numbers: T.Any  #29 (line in Coconut source)
        strings: T.Any  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, flags, numbers, strings,) = _coconut.data_field_getters(4)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)

    def __repr__(self) -> str:  #32 (line in Coconut source)
        return f"<Terminal {self.name}>"  #32 (line in Coconut source)


    # The order that a compiled entry has its capabilities in (which is that of
    #  <term.h>).


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'flags', 'numbers', 'strings'))  #32 (line in Coconut source)

_flag_names = """
    bw am xsb xhp xenl eo gn hc km hs in da db mir msgr os eslok xt hz ul xon nxon mc5i chts nrrmc npc ndscr ccc bce
    hls xhpa crxm daisy xvpa sam cpix lpix
""".split()  #41 (line in Coconut source)

_number_names = """
    cols it lines lm xmc pb vt wsl nlab lh lw ma wnum colors pairs ncv bufsz spinv spinh maddr mjump mcs mls npins orc
    orl orhi orvi cps widcs btns bitwin bitype
""".split()  #46 (line in Coconut source)

_string_names = """
    cbt bel cr csr tbc clear el ed hpa cmdch cup cud1 home civis cub1 mrcup cnorm cuf1 ll cuu1 cvvis dch1 dl1 dsl hd
    smacs blink bold smcup smdc dim smir invis prot rev smso smul ech rmacs sgr0 rmcup rmdc rmir rmso rmul flash ff fsl
    is1 is2 is3 if ich1 il1 ip kbs ktbc kclr kctab kdch1 kdl1 kcud1 krmir kel ked kf0 kf1 kf10 kf2 kf3 kf4 kf5 kf6 kf7
    kf8 kf9 khome kich1 kil1 kcub1 kll knp kpp kcuf1 kind kri khts kcuu1 rmkx smkx lf0 lf1 lf10 lf2 lf3 lf4 lf5 lf6 lf7
    lf8 lf9 rmm smm nel pad dch dl cud ich indn il cub cuf rin cuu pfkey pfloc pfx mc0 mc4 mc5 rep rs1 rs2 rs3 rf rc
    vpa sc ind ri sgr hts wind ht tsl uc hu iprog ka1 ka3 kb2 kc1 kc3 mc5p rmp acsc pln kcbt smxon rmxon smam rmam xonc
    xoffc enacs smln rmln kbeg kcan kclo kcmd kcpy kcrt kend kent kext kfnd khlp kmrk kmsg kmov knxt kopn kopt kprv
    kprt krdo kref krfr krpl krst kres ksav kspd kund kBEG kCAN kCMD kCPY kCRT kDC kDL kslt kEND kEOL kEXT kFND kHLP
    kHOM kIC kLFT kMSG kMOV kNXT kOPT kPRV kPRT kRDO kRPL kRIT kRES kSAV kSPD kUND rfi kf11 kf12 kf13 kf14 kf15 kf16
    kf17 kf18 kf19 kf20 kf21 kf22 kf23 kf24 kf25 kf26 kf27 kf28 kf29 kf30 kf31 kf32 kf33 kf34 kf35 kf36 kf37 kf38 kf39
    kf40 kf41 kf42 kf43 kf44 kf45 kf46 kf47 kf48 kf49 kf50 kf51 kf52 kf53 kf54 kf55 kf56 kf57 kf58 kf59 kf60 kf61 kf62
    kf63 el1 mgc smgl smgr fln sclk dclk rmclk cwin wingo hup dial qdial tone pulse hook pause wait u0 u1 u2 u3 u4 u5
    u6 u7 u8 u9 op oc initc initp scp setf setb cpi lpi chr cvr defc swidm sdrfq sitm slm smicm snlq snrmq sshm ssubm
    ssupm sum rwidm ritm rlm rmicm rshm rsubm rsupm rum mhpa mcud1 mcub1 mcuf1 mvpa mcuu1 porder mcud mcub mcuf mcuu
    scs smgb smgbp smglp smgrp smgt smgtp sbim scsd rbim rcsd subcs supcs docr zerom csnm kmous minfo reqmp getm setaf
    setab pfxl devt csin s0ds s1ds s2ds s3ds smglr smgtb birep binel bicr colornm defbi endbi setcolor slines dispc
    smpch rmpch smsc rmsc pctrm scesc scesa ehhlm elhlm elohlm erhlm ethlm evhlm sgr1 slength
""".split()  #66 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def _numbers_at(  #69 (line in Coconut source)
    form: str,  #70 (line in Coconut source)
    content: bytes,  #71 (line in Coconut source)
    start: int,  #72 (line in Coconut source)
    amount: int  #73 (line in Coconut source)
    ) -> T.Tuple[int, ...]:  #74 (line in Coconut source)
    return _coconut_tail_call_of(_struct.unpack_from)(f"<{amount}{form}", content, start)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_numbers_at)  #69 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def _string_at(table: bytes, offset: int) -> str:  #78 (line in Coconut source)
    return _coconut_tail_call_of(table[offset:].partition(b"\0")[0].decode)("latin-1")  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_string_at)  #78 (line in Coconut source)


def _even(n: int) -> int:  #83 (line in Coconut source)
    return n + n % 2  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_even)  #83 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def _entry(name: str, content: bytes) -> Terminal:  #86 (line in Coconut source)
    """What's in a compiled entry, whose layout is that of ncurses."""  #87 (line in Coconut source)
    form, size = ("i", 4) if content[:2] == b"\x1e\x02" else ("h", 2)  #88 (line in Coconut source)
    names, flags, numbers, strings, length = _numbers_at("h", content, 2, 5)  #89 (line in Coconut source)
    flags_at = 12 + names  #90 (line in Coconut source)
    numbers_at = _even(flags_at + flags)  #91 (line in Coconut source)
    strings_at = numbers_at + size * numbers  #92 (line in Coconut source)
    table_at = strings_at + 2 * strings  #93 (line in Coconut source)
    table = content[table_at:table_at + length]  #94 (line in Coconut source)
    first = Terminal(  #95 (line in Coconut source)
        name,  #96 (line in Coconut source)
        frozenset(  #97 (line in Coconut source)
            (n  #98 (line in Coconut source)
            for n, on in zip(_flag_names, content[flags_at:flags_at + flags])  #99 (line in Coconut source)
            if on == 1)),  #100 (line in Coconut source)
        frozendict(  #102 (line in Coconut source)
            ((n, x)  #103 (line in Coconut source)
            for n,  #104 (line in Coconut source)
            x in zip(_number_names, _numbers_at(form, content, numbers_at, numbers))  #105 (line in Coconut source)
            if x >= 0)),  #106 (line in Coconut source)
        frozendict(  #108 (line in Coconut source)
            ((n, _string_at(table, at))  #109 (line in Coconut source)
            for n,  #110 (line in Coconut source)
            at in zip(_string_names, _numbers_at("h", content, strings_at, strings))  #111 (line in Coconut source)
            if at >= 0)))  #112 (line in Coconut source)
    return _coconut_tail_call_of(_with_extensions)(first, form, size, content[_even(table_at + length):])  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entry)  #86 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def _with_extensions(  #118 (line in Coconut source)
    terminal: Terminal,  #119 (line in Coconut source)
    form: str,  #120 (line in Coconut source)
    size: int,  #121 (line in Coconut source)
    content: bytes  #122 (line in Coconut source)
    ) -> Terminal:  #123 (line in Coconut source)
    """The capabilities that have their names in the entry, such as smxx."""  #124 (line in Coconut source)
    if len(content) < 10:  #125 (line in Coconut source)
        return terminal  #126 (line in Coconut source)
    flags, numbers, strings, _, _ = _numbers_at("h", content, 0, 5)  #127 (line in Coconut source)
    numbers_at = _even(10 + flags)  #128 (line in Coconut source)
    strings_at = numbers_at + size * numbers  #129 (line in Coconut source)
    names_at = strings_at + 2 * strings  #130 (line in Coconut source)
    table = content[names_at + 2 * (flags + numbers + strings):]  #131 (line in Coconut source)
    offsets = _numbers_at("h", content, strings_at, strings)  #132 (line in Coconut source)
    # the names come after the last of the strings
    after = max(  #134 (line in Coconut source)
        (at + len(_string_at(table, at)) + 1 for at in offsets if at >= 0), default=0)  #135 (line in Coconut source)
    names = [  #137 (line in Coconut source)
        _string_at(table, after + at)  #138 (line in Coconut source)
        for at in _numbers_at("h", content, names_at, flags + numbers + strings)]  #139 (line in Coconut source)
    return _coconut_tail_call_of(terminal._replace)(  #141 (line in Coconut source)
        flags=terminal.flags | frozenset(  #142 (line in Coconut source)
            (n for n, on in zip(names, content[10:10 + flags]) if on == 1)),  #143 (line in Coconut source)
        numbers=terminal.numbers  #145 (line in Coconut source)
        | {  #146 (line in Coconut source)
            n: x  #147 (line in Coconut source)
            for n,  #148 (line in Coconut source)
            x in zip(names[flags:], _numbers_at(form, content, numbers_at, numbers))  #149 (line in Coconut source)
            if x >= 0},  #150 (line in Coconut source)
        strings=terminal.strings  #152 (line in Coconut source)
        | {  #153 (line in Coconut source)
            n: _string_at(table, at)  #154 (line in Coconut source)
            for n, at in zip(names[flags + numbers:], offsets)  #155 (line in Coconut source)
            if at >= 0})  #156 (line in Coconut source)


#: What nearly every terminal is like now, for a system without a database.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_extensions)  #118 (line in Coconut source)


_xterm = Terminal(  #162 (line in Coconut source)
    "xterm-256color",  #163 (line in Coconut source)
    frozenset(["am", "xenl", "bce", "km", "mir", "msgr", "npc"]),  #164 (line in Coconut source)
    frozendict(cols=80, lines=24, colors=256, pairs=65536, it=8),  #165 (line in Coconut source)
    frozendict(  #166 (line in Coconut source)
        bel="\a",  #167 (line in Coconut source)
        blink="\x1b[5m",  #168 (line in Coconut source)
        bold="\x1b[1m",  #169 (line in Coconut source)
        cbt="\x1b[Z",  #170 (line in Coconut source)
        civis="\x1b[?25l",  #171 (line in Coconut source)
        clear="\x1b[H\x1b[2J",  #172 (line in Coconut source)
        cnorm="\x1b[?12l\x1b[?25h",  #173 (line in Coconut source)
        cr="\r",  #174 (line in Coconut source)
        cub="\x1b[%p1%dD",  #175 (line in Coconut source)
        cub1="\b",  #176 (line in Coconut source)
        cud="\x1b[%p1%dB",  #177 (line in Coconut source)
        cud1="\n",  #178 (line in Coconut source)
        cuf="\x1b[%p1%dC",  #179 (line in Coconut source)
        cuf1="\x1b[C",  #180 (line in Coconut source)
        cup="\x1b[%i%p1%d;%p2%dH",  #181 (line in Coconut source)
        cuu="\x1b[%p1%dA",  #182 (line in Coconut source)
        cuu1="\x1b[A",  #183 (line in Coconut source)
        dim="\x1b[2m",  #184 (line in Coconut source)
        ed="\x1b[J",  #185 (line in Coconut source)
        el="\x1b[K",  #186 (line in Coconut source)
        el1="\x1b[1K",  #187 (line in Coconut source)
        home="\x1b[H",  #188 (line in Coconut source)
        hpa="\x1b[%i%p1%dG",  #189 (line in Coconut source)
        ind="\n",  #190 (line in Coconut source)
        invis="\x1b[8m",  #191 (line in Coconut source)
        kDC="\x1b[3;2~",  #192 (line in Coconut source)
        kEND="\x1b[1;2F",  #193 (line in Coconut source)
        kHOM="\x1b[1;2H",  #194 (line in Coconut source)
        kIC="\x1b[2;2~",  #195 (line in Coconut source)
        kLFT="\x1b[1;2D",  #196 (line in Coconut source)
        kRIT="\x1b[1;2C",  #197 (line in Coconut source)
        kbs="\x7f",  #198 (line in Coconut source)
        kcbt="\x1b[Z",  #199 (line in Coconut source)
        kcub1="\x1bOD",  #200 (line in Coconut source)
        kcud1="\x1bOB",  #201 (line in Coconut source)
        kcuf1="\x1bOC",  #202 (line in Coconut source)
        kcuu1="\x1bOA",  #203 (line in Coconut source)
        kdch1="\x1b[3~",  #204 (line in Coconut source)
        kend="\x1bOF",  #205 (line in Coconut source)
        kent="\x1bOM",  #206 (line in Coconut source)
        kf1="\x1bOP",  #207 (line in Coconut source)
        kf10="\x1b[21~",  #208 (line in Coconut source)
        kf11="\x1b[23~",  #209 (line in Coconut source)
        kf12="\x1b[24~",  #210 (line in Coconut source)
        kf2="\x1bOQ",  #211 (line in Coconut source)
        kf3="\x1bOR",  #212 (line in Coconut source)
        kf4="\x1bOS",  #213 (line in Coconut source)
        kf5="\x1b[15~",  #214 (line in Coconut source)
        kf6="\x1b[17~",  #215 (line in Coconut source)
        kf7="\x1b[18~",  #216 (line in Coconut source)
        kf8="\x1b[19~",  #217 (line in Coconut source)
        kf9="\x1b[20~",  #218 (line in Coconut source)
        khome="\x1bOH",  #219 (line in Coconut source)
        kich1="\x1b[2~",  #220 (line in Coconut source)
        knp="\x1b[6~",  #221 (line in Coconut source)
        kpp="\x1b[5~",  #222 (line in Coconut source)
        op="\x1b[39;49m",  #223 (line in Coconut source)
        rev="\x1b[7m",  #224 (line in Coconut source)
        ri="\x1bM",  #225 (line in Coconut source)
        ritm="\x1b[23m",  #226 (line in Coconut source)
        rmcup="\x1b[?1049l",  #227 (line in Coconut source)
        rmkx="\x1b[?1l\x1b>",  #228 (line in Coconut source)
        rmso="\x1b[27m",  #229 (line in Coconut source)
        rmul="\x1b[24m",  #230 (line in Coconut source)
        rmxx="\x1b[29m",  #231 (line in Coconut source)
        setab="\x1b[%?%p1%{8}%<%t4%p1%d%e%p1%{16}%<%t10%p1%{8}%-%d%e48;5;%p1%d%;m",  #232 (line in Coconut source)
        setaf="\x1b[%?%p1%{8}%<%t3%p1%d%e%p1%{16}%<%t9%p1%{8}%-%d%e38;5;%p1%d%;m",  #233 (line in Coconut source)
        sgr="%?%p9%t\x1b(0%e\x1b(B%;\x1b[0%?%p6%t;1%;%?%p5%t;2%;%?%p2%t;4%;%?%p1%p3%|%t;7%;%?%p4%t;5%;%?%p7%t;8%;m",  #234 (line in Coconut source)
        sgr0="\x1b(B\x1b[m",  #235 (line in Coconut source)
        sitm="\x1b[3m",  #236 (line in Coconut source)
        smcup="\x1b[?1049h",  #237 (line in Coconut source)
        smkx="\x1b[?1h\x1b=",  #238 (line in Coconut source)
        smso="\x1b[7m",  #239 (line in Coconut source)
        smul="\x1b[4m",  #240 (line in Coconut source)
        smxx="\x1b[9m",  #241 (line in Coconut source)
        vpa="\x1b[%i%p1%dd"))  #242 (line in Coconut source)


def _directories() -> T.List[str]:  #247 (line in Coconut source)
    """Where the database can be, in the order to look."""  #248 (line in Coconut source)
    listed = _os.environ.get("TERMINFO_DIRS", "").split(":")  #249 (line in Coconut source)
    usual = [  #250 (line in Coconut source)
        "/etc/terminfo",  #251 (line in Coconut source)
        "/lib/terminfo",  #252 (line in Coconut source)
        "/usr/share/terminfo",  #253 (line in Coconut source)
        "/usr/lib/terminfo",  #254 (line in Coconut source)
        "/usr/local/share/terminfo"]  #255 (line in Coconut source)
    return [  #257 (line in Coconut source)
        path  #258 (line in Coconut source)
        for path in (  #259 (line in Coconut source)
            _os.environ.get("TERMINFO", ""),  #260 (line in Coconut source)
            _os.path.join(_os.path.expanduser("~"), ".terminfo"),  #261 (line in Coconut source)
            *listed,  #262 (line in Coconut source)
            *usual)  #263 (line in Coconut source)
        if path]  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_directories)  #247 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def _find(term: str) -> Terminal:  #269 (line in Coconut source)
    # (an entry is in a directory for its name's first letter, or for that
    #  letter's code on macOS)
    paths = [  #272 (line in Coconut source)
        _os.path.join(directory, first, term)  #273 (line in Coconut source)
        for directory in _directories()  #274 (line in Coconut source)
        for first in (term[:1], f"{ord(term[:1]):x}")  #275 (line in Coconut source)
        ] if term and "/" not in term and not term.startswith(".") else []  #276 (line in Coconut source)
    found = next((path for path in paths if _os.path.isfile(path)), None)  #277 (line in Coconut source)
    if found is not None:  #278 (line in Coconut source)
        with open(found, "rb") as file:  #279 (line in Coconut source)
            return _entry(term, file.read())  #280 (line in Coconut source)
    if term.startswith(  #281 (line in Coconut source)
        ("xterm", "screen", "tmux", "rxvt", "vte", "alacritty", "foot", "linux")):  #282 (line in Coconut source)
        return _coconut_tail_call_of(_xterm._replace)(name=term)  #284 (line in Coconut source)
    raise SetupTermError(f"Couldn't look up terminfo entry {term!r}")  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find)  #269 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def setupTerm(term: str) -> IO[Terminal]:  #288 (line in Coconut source)
    """
    setupTerm :: String -> IO Terminal
    -- finds the terminal with a name, or throws a SetupTermError
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _find(term))  #293 (line in Coconut source)


#: setupTermFromEnv :: IO Terminal -- the terminal that the environment variable TERM names
if not TYPE_CHECKING: _coconut_lazy_annotate_def(setupTerm)  #288 (line in Coconut source)


setupTermFromEnv: IO[Terminal] = IO(lambda: _find(_os.environ.get("TERM", "") or "dumb"))  #297 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #297 (line in Coconut source)


# Strings with parameters are programs for a small stack machine.

class _Param(_coconut.NamedTuple("_Param", [("index", 'int')])):  #302 (line in Coconut source)
    __slots__ = ()  #302 (line in Coconut source)
    _coconut_is_data = True  #302 (line in Coconut source)
    __match_args__ = ('index',)  #302 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #302 (line in Coconut source)
    def __eq__(self, other):  #302 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #302 (line in Coconut source)
    def __hash__(self):  #302 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #302 (line in Coconut source)
    if not TYPE_CHECKING:  #302 (line in Coconut source)
        index: int  #302 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #302 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #302 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #302 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #302 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #302 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (index,) = _coconut.data_field_getters(1)  #302 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #302 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('index',))  #302 (line in Coconut source)
class _Constant(_coconut.NamedTuple("_Constant", [("value", 'int')])):  #303 (line in Coconut source)
    __slots__ = ()  #303 (line in Coconut source)
    _coconut_is_data = True  #303 (line in Coconut source)
    __match_args__ = ('value',)  #303 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #303 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #303 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #303 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #303 (line in Coconut source)
    def __eq__(self, other):  #303 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #303 (line in Coconut source)
    def __hash__(self):  #303 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #303 (line in Coconut source)
    if not TYPE_CHECKING:  #303 (line in Coconut source)
        value: int  #303 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #303 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #303 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #303 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #303 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #303 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #303 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #303 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #303 (line in Coconut source)
class _Print(_coconut.NamedTuple("_Print", [("spec", 'str')])):  #304 (line in Coconut source)
    __slots__ = ()  #304 (line in Coconut source)
    _coconut_is_data = True  #304 (line in Coconut source)
    __match_args__ = ('spec',)  #304 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #304 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #304 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #304 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #304 (line in Coconut source)
    def __eq__(self, other):  #304 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #304 (line in Coconut source)
    def __hash__(self):  #304 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #304 (line in Coconut source)
    if not TYPE_CHECKING:  #304 (line in Coconut source)
        spec: str  #304 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #304 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #304 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #304 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #304 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #304 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (spec,) = _coconut.data_field_getters(1)  #304 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #304 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('spec',))  #304 (line in Coconut source)
class _Binary(_coconut.NamedTuple("_Binary", [("op", 'str')])):  #305 (line in Coconut source)
    __slots__ = ()  #305 (line in Coconut source)
    _coconut_is_data = True  #305 (line in Coconut source)
    __match_args__ = ('op',)  #305 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #305 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #305 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #305 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #305 (line in Coconut source)
    def __eq__(self, other):  #305 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #305 (line in Coconut source)
    def __hash__(self):  #305 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #305 (line in Coconut source)
    if not TYPE_CHECKING:  #305 (line in Coconut source)
        op: str  #305 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #305 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #305 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #305 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #305 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #305 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (op,) = _coconut.data_field_getters(1)  #305 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #305 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('op',))  #305 (line in Coconut source)
class _Unary(_coconut.NamedTuple("_Unary", [("op", 'str')])):  #306 (line in Coconut source)
    __slots__ = ()  #306 (line in Coconut source)
    _coconut_is_data = True  #306 (line in Coconut source)
    __match_args__ = ('op',)  #306 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #306 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #306 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #306 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #306 (line in Coconut source)
    def __eq__(self, other):  #306 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #306 (line in Coconut source)
    def __hash__(self):  #306 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #306 (line in Coconut source)
    if not TYPE_CHECKING:  #306 (line in Coconut source)
        op: str  #306 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #306 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #306 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #306 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #306 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #306 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (op,) = _coconut.data_field_getters(1)  #306 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #306 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('op',))  #306 (line in Coconut source)
class _SetVariable(_coconut.NamedTuple("_SetVariable", [("name", 'str')])):  #307 (line in Coconut source)
    __slots__ = ()  #307 (line in Coconut source)
    _coconut_is_data = True  #307 (line in Coconut source)
    __match_args__ = ('name',)  #307 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #307 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #307 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #307 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #307 (line in Coconut source)
    def __eq__(self, other):  #307 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #307 (line in Coconut source)
    def __hash__(self):  #307 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #307 (line in Coconut source)
    if not TYPE_CHECKING:  #307 (line in Coconut source)
        name: str  #307 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #307 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #307 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #307 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #307 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #307 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #307 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #307 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #307 (line in Coconut source)
class _GetVariable(_coconut.NamedTuple("_GetVariable", [("name", 'str')])):  #308 (line in Coconut source)
    __slots__ = ()  #308 (line in Coconut source)
    _coconut_is_data = True  #308 (line in Coconut source)
    __match_args__ = ('name',)  #308 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #308 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #308 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #308 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #308 (line in Coconut source)
    def __eq__(self, other):  #308 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #308 (line in Coconut source)
    def __hash__(self):  #308 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #308 (line in Coconut source)
    if not TYPE_CHECKING:  #308 (line in Coconut source)
        name: str  #308 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #308 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #308 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #308 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #308 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #308 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #308 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #308 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #308 (line in Coconut source)
class _Increment(_coconut.collections.namedtuple("_Increment", ())):  #309 (line in Coconut source)
    __slots__ = ()  #309 (line in Coconut source)
    _coconut_is_data = True  #309 (line in Coconut source)
    __match_args__ = ()  #309 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #309 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #309 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #309 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #309 (line in Coconut source)
    def __eq__(self, other):  #309 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #309 (line in Coconut source)
    def __hash__(self):  #309 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #309 (line in Coconut source)
    if not TYPE_CHECKING:  #309 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #309 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #309 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #309 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #309 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #309 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #309 (line in Coconut source)

class _Test(_coconut.NamedTuple("_Test", [("condition", 'T.Any'), ("then", 'T.Any'), ("otherwise", 'T.Any')])):  #310 (line in Coconut source)
    __slots__ = ()  #310 (line in Coconut source)
    _coconut_is_data = True  #310 (line in Coconut source)
    __match_args__ = ('condition', 'then', 'otherwise')  #310 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #310 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #310 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #310 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #310 (line in Coconut source)
    def __eq__(self, other):  #310 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #310 (line in Coconut source)
    def __hash__(self):  #310 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #310 (line in Coconut source)
    if not TYPE_CHECKING:  #310 (line in Coconut source)
        condition: T.Any  #310 (line in Coconut source)
        then: T.Any  #310 (line in Coconut source)
        otherwise: T.Any  #310 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #310 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #310 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #310 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #310 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #310 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (condition, then, otherwise,) = _coconut.data_field_getters(3)  #310 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #310 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('condition', 'then', 'otherwise'))  #310 (line in Coconut source)

if TYPE_CHECKING:  #312 (line in Coconut source)
    _Item = _coconut.TypeAliasType("_Item", '(_coconut.typing.Union[str, _Param, _Constant, _Print, _Binary, _Unary, _SetVariable, _GetVariable, _Increment, _Test])')  # type: _coconut.typing.TypeAlias  #312 (line in Coconut source)
else:  #312 (line in Coconut source)
    _Item = _coconut_type_alias('_Item', '(_coconut.typing.Union[str, _Param, _Constant, _Print, _Binary, _Unary, _SetVariable, _GetVariable, _Increment, _Test])', _coconut.globals())  #312 (line in Coconut source)


_padding = _re.compile(r"\$<[0-9.]+[*/]*>")  #325 (line in Coconut source)

_token = _re.compile(  #327 (line in Coconut source)
    r"%p(?P<param>[1-9])|%'(?P<char>.)'|%\{(?P<number>\d+)\}|%P(?P<set>[a-zA-Z])|%g(?P<get>[a-zA-Z])"  #328 (line in Coconut source)
    + r"|%(?P<increment>i)|%(?P<unary>[l!~])|%(?P<binary>[-+*/m&|^=><AO])|%(?P<control>[?te;])|%(?P<percent>%)"  #329 (line in Coconut source)
    + r"|%(?P<print>:?[-+# ]*\d*(?:\.\d+)?[doxXsc])|(?P<text>[^%]+|%)",  #330 (line in Coconut source)
    _re.DOTALL)  #331 (line in Coconut source)

_constructors: T.Dict[str, _coconut.typing.Callable[[str], _Item]] = {  #334 (line in Coconut source)
    "param": lambda n: _Param(int(n) - 1),  #335 (line in Coconut source)
    "char": lambda c: _Constant(ord(c)),  #336 (line in Coconut source)
    "number": lambda n: _Constant(int(n)),  #337 (line in Coconut source)
    "set": _SetVariable,  #338 (line in Coconut source)
    "get": _GetVariable,  #339 (line in Coconut source)
    "increment": lambda _: _Increment(),  #340 (line in Coconut source)
    "unary": _Unary,  #341 (line in Coconut source)
    "binary": _Binary,  #342 (line in Coconut source)
    "percent": ident,  #343 (line in Coconut source)
    "print": _Print,  #344 (line in Coconut source)
    "text": ident}  #345 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #334 (line in Coconut source)


def _program(source: str) -> T.List[_Item]:  #349 (line in Coconut source)
    tokens = [  #350 (line in Coconut source)
        (m.lastgroup or "text", m.group(m.lastgroup or 0))  #351 (line in Coconut source)
        for m in _token.finditer(_padding.sub("", source))]  #352 (line in Coconut source)
    return _items(tokens, 0, [])[0]  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_program)  #349 (line in Coconut source)


@_coconut_tco  #357 (line in Coconut source)
def _items(  #357 (line in Coconut source)
    tokens: T.List[(_coconut.typing.Tuple[str, str])],  #358 (line in Coconut source)
    at: int,  #359 (line in Coconut source)
    done: T.List[_Item]) -> (  #360 (line in Coconut source)
    _coconut.typing.Tuple[T.List[_Item], int]):  #361 (line in Coconut source)
    """The items up to the one that ends this part, and where that is."""  #362 (line in Coconut source)
    while True:  #357 (line in Coconut source)
        if at >= len(tokens):  #363 (line in Coconut source)
            return done, at  #364 (line in Coconut source)
        kind, text = tokens[at]  #365 (line in Coconut source)
        if kind != "control":  #366 (line in Coconut source)
            try:  #367 (line in Coconut source)
                _coconut_tre_check_0 = _items is _coconut_recursive_func_0  #367 (line in Coconut source)
            except _coconut.NameError:  #367 (line in Coconut source)
                _coconut_tre_check_0 = False  #367 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #367 (line in Coconut source)
                (tokens, at, done,) = (tokens, at + 1, done + [_constructors[kind](text),],)  #367 (line in Coconut source)
                continue  #367 (line in Coconut source)
            else:  #367 (line in Coconut source)
                return _coconut_tail_call_of(_items)(tokens, at + 1, done + [_constructors[kind](text),])  #367 (line in Coconut source)

        if text != "?":  #368 (line in Coconut source)
            return done, at  #369 (line in Coconut source)
        test, after = _test(tokens, at + 1)  #370 (line in Coconut source)
        try:  #371 (line in Coconut source)
            _coconut_tre_check_0 = _items is _coconut_recursive_func_0  #371 (line in Coconut source)
        except _coconut.NameError:  #371 (line in Coconut source)
            _coconut_tre_check_0 = False  #371 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #371 (line in Coconut source)
            (tokens, at, done,) = (tokens, after, done + [test,],)  #371 (line in Coconut source)
            continue  #371 (line in Coconut source)
        else:  #371 (line in Coconut source)
            return _coconut_tail_call_of(_items)(tokens, after, done + [test,])  #371 (line in Coconut source)
        return None  #357 (line in Coconut source)


_coconut_recursive_func_0 = _items  #357 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_items)  #357 (line in Coconut source)


def _test(tokens: T.List[(_coconut.typing.Tuple[str, str])], start: int) -> (_coconut.typing.Tuple[_Item, int]):  #374 (line in Coconut source)
    """What's after a %?, or the %e of another test: condition %t then %e otherwise %;"""  #375 (line in Coconut source)
    condition, then_at = _items(tokens, start, [])  #376 (line in Coconut source)
    if _control(tokens, then_at) != "t":  #377 (line in Coconut source)
        # (it was the last otherwise, which has no condition)
        return _Test([_Constant(1),], condition, []), then_at + 1  #379 (line in Coconut source)
    then, end = _items(tokens, then_at + 1, [])  #380 (line in Coconut source)
    if _control(tokens, end) != "e":  #381 (line in Coconut source)
        return _Test(condition, then, []), end + 1  #382 (line in Coconut source)
    otherwise, after = _test(tokens, end + 1)  #383 (line in Coconut source)
    return _Test(condition, then, [otherwise,]), after  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_test)  #374 (line in Coconut source)


def _control(tokens: T.List[(_coconut.typing.Tuple[str, str])], at: int) -> str:  #387 (line in Coconut source)
    return (tokens[at][1] if at < len(tokens) else ";")  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_control)  #387 (line in Coconut source)


class _Machine(_coconut.NamedTuple("_Machine", [("output", 'str'), ("stack", 'T.Tuple[int, ...]'), ("params", 'T.Tuple[int, ...]'), ("variables", 'T.Any')])):  #392 (line in Coconut source)
    __slots__ = ()  #392 (line in Coconut source)
    _coconut_is_data = True  #392 (line in Coconut source)
    __match_args__ = ('output', 'stack', 'params', 'variables')  #392 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #392 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #392 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #392 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #392 (line in Coconut source)
    def __eq__(self, other):  #392 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #392 (line in Coconut source)
    def __hash__(self):  #392 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #392 (line in Coconut source)
    if not TYPE_CHECKING:  #392 (line in Coconut source)
        output: str  #392 (line in Coconut source)
        stack: T.Tuple[int, ...]  #392 (line in Coconut source)
        params: T.Tuple[int, ...]  #392 (line in Coconut source)
        variables: T.Any  #392 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #392 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #392 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #392 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #392 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #392 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (output, stack, params, variables,) = _coconut.data_field_getters(4)  #392 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #392 (line in Coconut source)

    @_coconut_tco  #398 (line in Coconut source)
    def push(self, x: int) -> _Machine:  #398 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(stack=self.stack + (int(x),))  #398 (line in Coconut source)


    def pop(self) -> (_coconut.typing.Tuple[int, _Machine]):  #400 (line in Coconut source)
        # (an empty stack gives 0, as in ncurses)
        return ((self.stack[-1], self._replace(stack=self.stack[:-1]))  #402 (line in Coconut source)
            if self.stack  #403 (line in Coconut source)
            else (0, self))  #404 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('output', 'stack', 'params', 'variables'))  #400 (line in Coconut source)

_binary: T.Dict[str, _coconut.typing.Callable[[int, int], int]] = {  #408 (line in Coconut source)
    "+": (_coconut.operator.add),  #409 (line in Coconut source)
    "-": (_coconut_minus),  #410 (line in Coconut source)
    "*": (_coconut.operator.mul),  #411 (line in Coconut source)
    "/": lambda a, b: a // b if b else 0,  #412 (line in Coconut source)
    "m": lambda a, b: a % b if b else 0,  #413 (line in Coconut source)
    "&": (_coconut.operator.and_),  #414 (line in Coconut source)
    "|": (_coconut.operator.or_),  #415 (line in Coconut source)
    "^": (_coconut.operator.xor),  #416 (line in Coconut source)
    "=": (_coconut.operator.eq),  #417 (line in Coconut source)
    ">": (_coconut.operator.gt),  #418 (line in Coconut source)
    "<": (_coconut.operator.lt),  #419 (line in Coconut source)
    "A": lambda a, b: bool(a and b),  #420 (line in Coconut source)
    "O": lambda a, b: bool(a or b)}  #421 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #408 (line in Coconut source)


if TYPE_CHECKING:  #425 (line in Coconut source)
    @_coconut_tco  #425 (line in Coconut source)
    def _step(machine: _Machine, item: _Item) -> _Machine:  #425 (line in Coconut source)

        if _coconut.isinstance(item, str):  #427 (line in Coconut source)
            text = item  #427 (line in Coconut source)
            return machine._replace(output=machine.output + text)  #427 (line in Coconut source)
        if _coconut.isinstance(item, _Param):  #428 (line in Coconut source)
            index = item.index  #428 (line in Coconut source)
            return machine.push(machine.params[index])  #428 (line in Coconut source)
        if _coconut.isinstance(item, _Constant):  #429 (line in Coconut source)
            value = item.value  #429 (line in Coconut source)
            return machine.push(value)  #429 (line in Coconut source)
        if _coconut.isinstance(item, _Print):  #430 (line in Coconut source)
            spec = item.spec  #430 (line in Coconut source)
            _coconut_case_x_0, _coconut_case_rest_0 = machine.pop()  #431 (line in Coconut source)
            shown = chr(_coconut_case_x_0) if spec == "c" else ("%" + spec.lstrip(":").replace("s", "d")) % _coconut_case_x_0  #432 (line in Coconut source)
            return _coconut_case_rest_0._replace(output=_coconut_case_rest_0.output + shown)  #433 (line in Coconut source)
        if _coconut.isinstance(item, _Binary):  #434 (line in Coconut source)
            _coconut_case_op_0 = item.op  #434 (line in Coconut source)
            b, first = machine.pop()  #435 (line in Coconut source)
            a, second = first.pop()  #436 (line in Coconut source)
            return second.push(_binary[_coconut_case_op_0](a, b))  #437 (line in Coconut source)
        if _coconut.isinstance(item, _Unary):  #438 (line in Coconut source)
            _coconut_case_op_1 = item.op  #438 (line in Coconut source)
            _coconut_case_x_1, _coconut_case_rest_1 = machine.pop()  #439 (line in Coconut source)
            return _coconut_case_rest_1.push(int(not _coconut_case_x_1) if _coconut_case_op_1 == "!" else ~_coconut_case_x_1 if _coconut_case_op_1 == "~" else len(str(_coconut_case_x_1)))  #440 (line in Coconut source)
        if _coconut.isinstance(item, _SetVariable):  #441 (line in Coconut source)
            _coconut_case_name_0 = item.name  #441 (line in Coconut source)
            _coconut_case_x_2, _coconut_case_rest_2 = machine.pop()  #442 (line in Coconut source)
            return _coconut_case_rest_2._replace(variables=_coconut_case_rest_2.variables | {_coconut_case_name_0: _coconut_case_x_2})  #443 (line in Coconut source)
        if _coconut.isinstance(item, _GetVariable):  #444 (line in Coconut source)
            _coconut_case_name_1 = item.name  #444 (line in Coconut source)
            return machine.push(machine.variables.get(_coconut_case_name_1, 0))  #444 (line in Coconut source)
        if _coconut.isinstance(item, _Increment):  #445 (line in Coconut source)
            return machine._replace(  #445 (line in Coconut source)
                params=(machine.params[0] + 1, machine.params[1] + 1) + machine.params[2:])  #446 (line in Coconut source)
        if _coconut.isinstance(item, _Test):  #448 (line in Coconut source)
            condition = item.condition  #448 (line in Coconut source)
            then = item.then  #448 (line in Coconut source)
            otherwise = item.otherwise  #448 (line in Coconut source)
            _coconut_case_x_3, _coconut_case_rest_3 = reduce(_step, condition, machine).pop()  #449 (line in Coconut source)
            return reduce(_step, then if _coconut_case_x_3 else otherwise, _coconut_case_rest_3)  #450 (line in Coconut source)


        raise _coconut.NotImplementedError  #425 (line in Coconut source)
else:  #425 (line in Coconut source)
    @_coconut_tco  #425 (line in Coconut source)
    @_coconut_match_params('2 machine, item', {"machine": '_Machine', "item": '_Item', "return": '_Machine'})  #425 (line in Coconut source)
    def _step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #425 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #425 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #425 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #425 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #425 (line in Coconut source)
        if not _coconut_match_check_0:  #427 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #427 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("machine" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("text" in _coconut_match_kwargs)):  #427 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("machine")  #427 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("text")  #427 (line in Coconut source)
                _coconut_match_set_name_machine = _coconut_match_temp_0  #427 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_1, str):  #427 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_1  #427 (line in Coconut source)
                    if not _coconut_match_kwargs:  #427 (line in Coconut source)
                        _coconut_match_check_0 = True  #427 (line in Coconut source)
            if _coconut_match_check_0:  #427 (line in Coconut source)
                machine = _coconut_match_set_name_machine  #427 (line in Coconut source)
                text = _coconut_match_set_name_text  #427 (line in Coconut source)

                return _coconut_tail_call_of(machine._replace)(output=machine.output + text)  #427 (line in Coconut source)

        if not _coconut_match_check_0:  #428 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #428 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("machine" not in _coconut_match_kwargs):  #428 (line in Coconut source)
                _coconut_match_set_name_machine = _coconut_match_args[0]  #428 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #428 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, _Param):  #428 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _Param and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, _Param, '_Param', 1)  #428 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #428 (line in Coconut source)
                        _coconut_match_set_name_index = _coconut_match_temp_3[0]  #428 (line in Coconut source)
                        if not _coconut_match_kwargs:  #428 (line in Coconut source)
                            _coconut_match_check_0 = True  #428 (line in Coconut source)
            if _coconut_match_check_0:  #428 (line in Coconut source)
                machine = _coconut_match_set_name_machine  #428 (line in Coconut source)
                index = _coconut_match_set_name_index  #428 (line in Coconut source)

                return _coconut_tail_call_of(machine.push)(machine.params[index])  #428 (line in Coconut source)

        if not _coconut_match_check_0:  #429 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #429 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("machine" not in _coconut_match_kwargs):  #429 (line in Coconut source)
                _coconut_match_set_name_machine = _coconut_match_args[0]  #429 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #429 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, _Constant):  #429 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is _Constant and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, _Constant, '_Constant', 1)  #429 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #429 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_5[0]  #429 (line in Coconut source)
                        if not _coconut_match_kwargs:  #429 (line in Coconut source)
                            _coconut_match_check_0 = True  #429 (line in Coconut source)
            if _coconut_match_check_0:  #429 (line in Coconut source)
                machine = _coconut_match_set_name_machine  #429 (line in Coconut source)
                value = _coconut_match_set_name_value  #429 (line in Coconut source)

                return _coconut_tail_call_of(machine.push)(value)  #429 (line in Coconut source)

        if not _coconut_match_check_0:  #430 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #430 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("machine" not in _coconut_match_kwargs):  #430 (line in Coconut source)
                _coconut_match_set_name_machine = _coconut_match_args[0]  #430 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #430 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, _Print):  #430 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is _Print and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, _Print, '_Print', 1)  #430 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #430 (line in Coconut source)
                        _coconut_match_set_name_spec = _coconut_match_temp_7[0]  #430 (line in Coconut source)
                        if not _coconut_match_kwargs:  #430 (line in Coconut source)
                            _coconut_match_check_0 = True  #430 (line in Coconut source)
            if _coconut_match_check_0:  #430 (line in Coconut source)
                machine = _coconut_match_set_name_machine  #430 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #430 (line in Coconut source)

                x, rest = machine.pop()  #431 (line in Coconut source)
                shown = chr(x) if spec == "c" else ("%" + spec.lstrip(":").replace("s", "d")) % x  #432 (line in Coconut source)
                return _coconut_tail_call_of(rest._replace)(output=rest.output + shown)  #433 (line in Coconut source)

        if not _coconut_match_check_0:  #434 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #434 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("machine" not in _coconut_match_kwargs):  #434 (line in Coconut source)
                _coconut_match_set_name_machine = _coconut_match_args[0]  #434 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #434 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, _Binary):  #434 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is _Binary and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, _Binary, '_Binary', 1)  #434 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #434 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_9[0]  #434 (line in Coconut source)
                        if not _coconut_match_kwargs:  #434 (line in Coconut source)
                            _coconut_match_check_0 = True  #434 (line in Coconut source)
            if _coconut_match_check_0:  #434 (line in Coconut source)
                machine = _coconut_match_set_name_machine  #434 (line in Coconut source)
                op = _coconut_match_set_name_op  #434 (line in Coconut source)

                b, first = machine.pop()  #435 (line in Coconut source)
                a, second = first.pop()  #436 (line in Coconut source)
                return _coconut_tail_call_of(second.push)(_binary[op](a, b))  #437 (line in Coconut source)

        if not _coconut_match_check_0:  #438 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #438 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("machine" not in _coconut_match_kwargs):  #438 (line in Coconut source)
                _coconut_match_set_name_machine = _coconut_match_args[0]  #438 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #438 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, _Unary):  #438 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is _Unary and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, _Unary, '_Unary', 1)  #438 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #438 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_11[0]  #438 (line in Coconut source)
                        if not _coconut_match_kwargs:  #438 (line in Coconut source)
                            _coconut_match_check_0 = True  #438 (line in Coconut source)
            if _coconut_match_check_0:  #438 (line in Coconut source)
                machine = _coconut_match_set_name_machine  #438 (line in Coconut source)
                op = _coconut_match_set_name_op  #438 (line in Coconut source)

                x, rest = machine.pop()  #439 (line in Coconut source)
                return _coconut_tail_call_of(rest.push)(int(not x) if op == "!" else ~x if op == "~" else len(str(x)))  #440 (line in Coconut source)

        if not _coconut_match_check_0:  #441 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #441 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("machine" not in _coconut_match_kwargs):  #441 (line in Coconut source)
                _coconut_match_set_name_machine = _coconut_match_args[0]  #441 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #441 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, _SetVariable):  #441 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is _SetVariable and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, _SetVariable, '_SetVariable', 1)  #441 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #441 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_13[0]  #441 (line in Coconut source)
                        if not _coconut_match_kwargs:  #441 (line in Coconut source)
                            _coconut_match_check_0 = True  #441 (line in Coconut source)
            if _coconut_match_check_0:  #441 (line in Coconut source)
                machine = _coconut_match_set_name_machine  #441 (line in Coconut source)
                name = _coconut_match_set_name_name  #441 (line in Coconut source)

                x, rest = machine.pop()  #442 (line in Coconut source)
                return _coconut_tail_call_of(rest._replace)(variables=rest.variables | {name: x})  #443 (line in Coconut source)

        if not _coconut_match_check_0:  #444 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #444 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("machine" not in _coconut_match_kwargs):  #444 (line in Coconut source)
                _coconut_match_set_name_machine = _coconut_match_args[0]  #444 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #444 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, _GetVariable):  #444 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is _GetVariable and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, _GetVariable, '_GetVariable', 1)  #444 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #444 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_15[0]  #444 (line in Coconut source)
                        if not _coconut_match_kwargs:  #444 (line in Coconut source)
                            _coconut_match_check_0 = True  #444 (line in Coconut source)
            if _coconut_match_check_0:  #444 (line in Coconut source)
                machine = _coconut_match_set_name_machine  #444 (line in Coconut source)
                name = _coconut_match_set_name_name  #444 (line in Coconut source)

                return _coconut_tail_call_of(machine.push)(machine.variables.get(name, 0))  #444 (line in Coconut source)

        if not _coconut_match_check_0:  #445 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #445 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("machine" not in _coconut_match_kwargs):  #445 (line in Coconut source)
                _coconut_match_set_name_machine = _coconut_match_args[0]  #445 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #445 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, _Increment):  #445 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is _Increment and _coconut.len(_coconut_match_temp_16) == 0 else _coconut_match_data_fields(_coconut_match_temp_16, _Increment, '_Increment', 0)  #445 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #445 (line in Coconut source)
                        if not _coconut_match_kwargs:  #445 (line in Coconut source)
                            _coconut_match_check_0 = True  #445 (line in Coconut source)
            if _coconut_match_check_0:  #445 (line in Coconut source)
                machine = _coconut_match_set_name_machine  #445 (line in Coconut source)

                return _coconut_tail_call_of(machine._replace)(  #445 (line in Coconut source)
                    params=(machine.params[0] + 1, machine.params[1] + 1) + machine.params[2:])  #446 (line in Coconut source)

        if not _coconut_match_check_0:  #448 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #448 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("machine" not in _coconut_match_kwargs):  #448 (line in Coconut source)
                _coconut_match_set_name_machine = _coconut_match_args[0]  #448 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #448 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, _Test):  #448 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is _Test and _coconut.len(_coconut_match_temp_18) == 3 else _coconut_match_data_fields(_coconut_match_temp_18, _Test, '_Test', 3)  #448 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #448 (line in Coconut source)
                        _coconut_match_set_name_condition = _coconut_match_temp_19[0]  #448 (line in Coconut source)
                        _coconut_match_set_name_then = _coconut_match_temp_19[1]  #448 (line in Coconut source)
                        _coconut_match_set_name_otherwise = _coconut_match_temp_19[2]  #448 (line in Coconut source)
                        if not _coconut_match_kwargs:  #448 (line in Coconut source)
                            _coconut_match_check_0 = True  #448 (line in Coconut source)
            if _coconut_match_check_0:  #448 (line in Coconut source)
                machine = _coconut_match_set_name_machine  #448 (line in Coconut source)
                condition = _coconut_match_set_name_condition  #448 (line in Coconut source)
                then = _coconut_match_set_name_then  #448 (line in Coconut source)
                otherwise = _coconut_match_set_name_otherwise  #448 (line in Coconut source)

                x, rest = reduce(_step, condition, machine).pop()  #449 (line in Coconut source)
                return reduce(_step, then if x else otherwise, rest)  #450 (line in Coconut source)



        if _coconut_match_check_0 is False:  #425 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _step', _coconut_match_args, _coconut_match_kwargs)  #425 (line in Coconut source)




@memoize(4096)  #453 (line in Coconut source)
@_coconut_lazy_annotated  #454 (line in Coconut source)
def _run_program(source: str, params: T.Tuple[int, ...]) -> str:  #454 (line in Coconut source)
    return reduce(  #455 (line in Coconut source)
        _step,  #456 (line in Coconut source)
        _program(source),  #457 (line in Coconut source)
        _Machine("", (), params + (0,) * (9 - len(params)), frozendict())  #458 (line in Coconut source)
        ).output  #459 (line in Coconut source)



@_coconut_tco  #462 (line in Coconut source)
def tParm(source: str, *params: int) -> str:  #462 (line in Coconut source)
    """
    tParm :: String -> [Int] -> String
    -- what a capability's string is with its parameters:
    --  tParm("\\x1b[%i%p1%d;%p2%dH", 4, 9) is "\\x1b[5;10H"
    """  #467 (line in Coconut source)
    return _coconut_tail_call_of(_run_program)(source, params)  #468 (line in Coconut source)


# Capabilities


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tParm)  #462 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #474 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #477 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #479 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #483 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #493 (line in Coconut source)
if TYPE_CHECKING:  #474 (line in Coconut source)
    class _coconut_data_fields_Capability(_coconut.typing.Tuple['_coconut.typing.Callable[[Terminal], Maybe[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #474 (line in Coconut source)
        __match_args__ = ('look',)  #474 (line in Coconut source)
        def __new__(cls, look: '_coconut.typing.Callable[[Terminal], Maybe[_coconut_typevar_A_0]]'):  #474 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #474 (line in Coconut source)
        @_coconut.property  #474 (line in Coconut source)
        def look(self) -> '_coconut.typing.Callable[[Terminal], Maybe[_coconut_typevar_A_0]]':  #474 (line in Coconut source)
            raise _coconut.NotImplementedError()  #474 (line in Coconut source)
else:  #474 (line in Coconut source)
    class _coconut_data_fields_Capability(_coconut.NamedTuple("Capability", [("look", '_coconut.typing.Callable[[Terminal], Maybe[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #474 (line in Coconut source)
        __slots__ = ()  #474 (line in Coconut source)
class Capability(_coconut_data_fields_Capability[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #474 (line in Coconut source)
    """newtype Capability a; instance MonadPlus Capability -- something that a terminal may be able to do"""  #475 (line in Coconut source)
    __slots__ = ()  #474 (line in Coconut source)
    _coconut_is_data = True  #474 (line in Coconut source)
    __match_args__ = ('look',)  #474 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #474 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #474 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #474 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #474 (line in Coconut source)
    def __eq__(self, other):  #474 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #474 (line in Coconut source)
    def __hash__(self):  #474 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #474 (line in Coconut source)
    if not TYPE_CHECKING:  #474 (line in Coconut source)
        look: _coconut.typing.Callable[[Terminal], Maybe[_coconut_typevar_A_0]]  #474 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #474 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #474 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #474 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #474 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #474 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (look,) = _coconut.data_field_getters(1)  #474 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #474 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #474 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #474 (line in Coconut source)
        __iter_getitem__ = None  #474 (line in Coconut source)

    @staticmethod  #476 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> Capability[_coconut_typevar_B_0]:  #477 (line in Coconut source)
        return Capability(lambda _: Just(x))  #477 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> Capability[_coconut_typevar_B_1]:  #479 (line in Coconut source)
        return Capability(  #479 (line in Coconut source)
            lambda t: self.look(t).__fmap__(func))  #480 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Capability[_coconut_typevar_B_2]]) -> Capability[_coconut_typevar_B_2]:  #483 (line in Coconut source)
        return Capability(  #483 (line in Coconut source)
            lambda t: self.look(t).__bind__(lambda x: func(x).look(t)))  #484 (line in Coconut source)


    @staticmethod  #487 (line in Coconut source)
    def __empty__() -> Capability[T.Any]:  #488 (line in Coconut source)
        return Capability(lambda _: nothing)  #488 (line in Coconut source)


    @staticmethod  #490 (line in Coconut source)
    def __fail__(msg: str) -> Capability[T.Any]:  #491 (line in Coconut source)
        return Capability(lambda _: nothing)  #491 (line in Coconut source)


    def __alt__(self, other: Capability[_coconut_typevar_B_3]) -> Capability[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #493 (line in Coconut source)
        return Capability(  #493 (line in Coconut source)
            lambda t: self.look(t).__alt__(other.look(t)))  #494 (line in Coconut source)


    def __repr__(self) -> str:  #497 (line in Coconut source)
        return "<Capability>"  #497 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('look',))  #497 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #500 (line in Coconut source)

@_coconut_tco  #501 (line in Coconut source)
def getCapability(terminal: Terminal, capability: Capability[_coconut_typevar_A_1]) -> Maybe[_coconut_typevar_A_1]:  #500 (line in Coconut source)
    """getCapability :: Terminal -> Capability a -> Maybe a"""  #501 (line in Coconut source)
    return _coconut_tail_call_of(capability.look)(terminal)  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getCapability)  #500 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #505 (line in Coconut source)

@_coconut_tco  #505 (line in Coconut source)
def _maybe(x: _coconut.typing.Optional[_coconut_typevar_A_2]) -> Maybe[_coconut_typevar_A_2]:  #505 (line in Coconut source)
    if x is None:  #505 (line in Coconut source)
        return nothing  #505 (line in Coconut source)
    return _coconut_tail_call_of(Just)(x)  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe)  #505 (line in Coconut source)


def tiGetFlag(name: str) -> Capability[bool]:  #508 (line in Coconut source)
    """tiGetFlag :: String -> Capability Bool"""  #509 (line in Coconut source)
    return Capability(lambda t: Just(name in t.flags))  #510 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tiGetFlag)  #508 (line in Coconut source)


def tiGuardFlag(name: str) -> Capability[Unit]:  #513 (line in Coconut source)
    """tiGuardFlag :: String -> Capability ()"""  #514 (line in Coconut source)
    return Capability(lambda t: Just(()) if name in t.flags else nothing)  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tiGuardFlag)  #513 (line in Coconut source)


def tiGetNum(name: str) -> Capability[int]:  #518 (line in Coconut source)
    """tiGetNum :: String -> Capability Int"""  #519 (line in Coconut source)
    return Capability(lambda t: _maybe(t.numbers.get(name)))  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tiGetNum)  #518 (line in Coconut source)


def tiGetStr(name: str) -> Capability[str]:  #523 (line in Coconut source)
    """
    tiGetStr :: String -> Capability String
    -- as it is in the database, with any parameters (%p1) and delays
    """  #527 (line in Coconut source)
    return Capability(lambda t: _maybe(t.strings.get(name)))  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tiGetStr)  #523 (line in Coconut source)


@_coconut_tco  #531 (line in Coconut source)
def tiGetOutput1(name: str) -> Capability[str]:  #531 (line in Coconut source)
    """tiGetOutput1 :: TermStr s => String -> Capability s -- what to write, for one that has no parameters"""  #532 (line in Coconut source)
    return _coconut_tail_call_of(tiGetStr(name).__fmap__)(tParm)  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tiGetOutput1)  #531 (line in Coconut source)


@_coconut_tco  #536 (line in Coconut source)
def tiGetOutput(name: str) -> Capability[_coconut.typing.Callable[..., str]]:  #536 (line in Coconut source)
    """
    tiGetOutput :: String -> Capability ([Int] -> LinesAffected -> TermOutput)
    -- a function that makes what to write from the parameters
    """  #540 (line in Coconut source)
    return _coconut_tail_call_of(tiGetStr(name).__fmap__)(lambda source: lambda *params: tParm(source, *params))  #541 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tiGetOutput)  #536 (line in Coconut source)


__all__ = [  #544 (line in Coconut source)
    "SetupTermError",  #545 (line in Coconut source)
    "Terminal",  #546 (line in Coconut source)
    "setupTerm",  #547 (line in Coconut source)
    "setupTermFromEnv",  #548 (line in Coconut source)
    "tParm",  #549 (line in Coconut source)
    "Capability",  #550 (line in Coconut source)
    "getCapability",  #551 (line in Coconut source)
    "tiGetFlag",  #552 (line in Coconut source)
    "tiGuardFlag",  #553 (line in Coconut source)
    "tiGetNum",  #554 (line in Coconut source)
    "tiGetStr",  #555 (line in Coconut source)
    "tiGetOutput1",  #556 (line in Coconut source)
    "tiGetOutput"]  #557 (line in Coconut source)
