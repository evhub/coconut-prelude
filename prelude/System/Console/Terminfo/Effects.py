#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdccb12c8

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/System/Console/Terminfo/Effects.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Console.Terminfo.Effects: bold, underlined, and other text, and the
bell.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



from prelude.base.classes import alt  #6 (line in Coconut source)
from prelude.base.classes import pure  #6 (line in Coconut source)
from prelude.base.do_notation import do  #7 (line in Coconut source)
from prelude.base.foldable import mapM  #8 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import Capability  #9 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import tiGetOutput  #9 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import tiGetOutput1  #9 (line in Coconut source)

#: bell :: TermStr s => Capability s
bell: Capability[str] = tiGetOutput1("bel")  #12 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #12 (line in Coconut source)

#: visualBell :: Capability TermOutput
visualBell: Capability[str] = tiGetOutput1("flash")  #15 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #15 (line in Coconut source)

#: enterStandoutMode, exitStandoutMode, enterUnderlineMode, exitUnderlineMode :: TermStr s => Capability s
enterStandoutMode: Capability[str] = tiGetOutput1("smso")  #18 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #18 (line in Coconut source)
exitStandoutMode: Capability[str] = tiGetOutput1("rmso")  #19 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #19 (line in Coconut source)
enterUnderlineMode: Capability[str] = tiGetOutput1("smul")  #20 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #20 (line in Coconut source)
exitUnderlineMode: Capability[str] = tiGetOutput1("rmul")  #21 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #21 (line in Coconut source)

#: reverseOn, blinkOn, boldOn, dimOn, invisibleOn, protectedOn :: TermStr s => Capability s
reverseOn: Capability[str] = tiGetOutput1("rev")  #24 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #24 (line in Coconut source)
blinkOn: Capability[str] = tiGetOutput1("blink")  #25 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #25 (line in Coconut source)
boldOn: Capability[str] = tiGetOutput1("bold")  #26 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #26 (line in Coconut source)
dimOn: Capability[str] = tiGetOutput1("dim")  #27 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #27 (line in Coconut source)
invisibleOn: Capability[str] = tiGetOutput1("invis")  #28 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #28 (line in Coconut source)
protectedOn: Capability[str] = tiGetOutput1("prot")  #29 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #29 (line in Coconut source)

#: allAttributesOff :: TermStr s => Capability s
allAttributesOff: Capability[str] = (alt)(tiGetOutput1("sgr0"), Capability.__pure__(""))  #32 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #32 (line in Coconut source)


@do  #35 (line in Coconut source)
async def _wrap(start: Capability[str], end: Capability[str]) -> Capability[_coconut.typing.Callable[[str], str]]:  #36 (line in Coconut source)
    before = await start  #37 (line in Coconut source)
    after = await end  #38 (line in Coconut source)
    return pure(lambda text: before + text + after)  #39 (line in Coconut source)


#: withStandout, withUnderline, withBold :: TermStr s => Capability (s -> s)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrap)  #35 (line in Coconut source)


withStandout: Capability[_coconut.typing.Callable[[str], str]] = _wrap(enterStandoutMode, exitStandoutMode)  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)
withUnderline: Capability[_coconut.typing.Callable[[str], str]] = _wrap(enterUnderlineMode, exitUnderlineMode)  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)
withBold: Capability[_coconut.typing.Callable[[str], str]] = _wrap(boldOn, allAttributesOff)  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)


class Attributes(_coconut.NamedTuple("Attributes", [("standoutAttr", 'bool'), ("underlineAttr", 'bool'), ("reverseAttr", 'bool'), ("blinkAttr", 'bool'), ("dimAttr", 'bool'), ("boldAttr", 'bool'), ("invisibleAttr", 'bool'), ("protectedAttr", 'bool')])):  #48 (line in Coconut source)
    """data Attributes = Attributes {standoutAttr, underlineAttr, reverseAttr, … :: Bool}"""  #58 (line in Coconut source)


    #: defaultAttributes :: Attributes -- none of them
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('standoutAttr', 'underlineAttr', 'reverseAttr', 'blinkAttr', 'dimAttr', 'boldAttr', 'invisibleAttr', 'protectedAttr')  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        standoutAttr: bool  #48 (line in Coconut source)
        underlineAttr: bool  #48 (line in Coconut source)
        reverseAttr: bool  #48 (line in Coconut source)
        blinkAttr: bool  #48 (line in Coconut source)
        dimAttr: bool  #48 (line in Coconut source)
        boldAttr: bool  #48 (line in Coconut source)
        invisibleAttr: bool  #48 (line in Coconut source)
        protectedAttr: bool  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (standoutAttr, underlineAttr, reverseAttr, blinkAttr, dimAttr, boldAttr, invisibleAttr, protectedAttr,) = _coconut.data_field_getters(8)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    def __new__(cls,  #48 (line in Coconut source)
        standoutAttr: bool=False,  #49 (line in Coconut source)
        underlineAttr: bool=False,  #50 (line in Coconut source)
        reverseAttr: bool=False,  #51 (line in Coconut source)
        blinkAttr: bool=False,  #52 (line in Coconut source)
        dimAttr: bool=False,  #53 (line in Coconut source)
        boldAttr: bool=False,  #54 (line in Coconut source)
        invisibleAttr: bool=False,  #55 (line in Coconut source)
        protectedAttr: bool=False):  #56 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (standoutAttr, underlineAttr, reverseAttr, blinkAttr, dimAttr, boldAttr, invisibleAttr, protectedAttr))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7]}  #48 (line in Coconut source)
        _field_defaults = {"standoutAttr": __new__.__defaults__[0], "underlineAttr": __new__.__defaults__[1], "reverseAttr": __new__.__defaults__[2], "blinkAttr": __new__.__defaults__[3], "dimAttr": __new__.__defaults__[4], "boldAttr": __new__.__defaults__[5], "invisibleAttr": __new__.__defaults__[6], "protectedAttr": __new__.__defaults__[7]}  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('standoutAttr', 'underlineAttr', 'reverseAttr', 'blinkAttr', 'dimAttr', 'boldAttr', 'invisibleAttr', 'protectedAttr'))  #48 (line in Coconut source)

defaultAttributes: Attributes = Attributes()  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #62 (line in Coconut source)

_each: _coconut.typing.Sequence[Capability[str]] = (  #64 (line in Coconut source)
    enterStandoutMode,  #65 (line in Coconut source)
    enterUnderlineMode,  #66 (line in Coconut source)
    reverseOn,  #67 (line in Coconut source)
    blinkOn,  #68 (line in Coconut source)
    dimOn,  #69 (line in Coconut source)
    boldOn,  #70 (line in Coconut source)
    invisibleOn,  #71 (line in Coconut source)
    protectedOn)  #72 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)

#: setAttributes :: TermStr s => Capability (Attributes -> s)
setAttributes: Capability[_coconut.typing.Callable[[Attributes], str]] = (alt)(tiGetOutput("sgr").__fmap__(  #76 (line in Coconut source)
    lambda set_: lambda attrs: set_(*map(int, attrs), 0)),  #77 (line in Coconut source)
    mapM((_coconut_complex_partial(alt, {1: Capability.__pure__("")}, 2, ())), _each).__fmap__(  #78 (line in Coconut source)
    lambda starts: lambda attrs: "".join((start for start, on in zip(starts, attrs) if on))))  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)


@do  #83 (line in Coconut source)
async def _with_attributes() -> Capability[_coconut.typing.Callable[[Attributes, str], str]]:  #84 (line in Coconut source)
    set_ = await setAttributes  #85 (line in Coconut source)
    off = await allAttributesOff  #86 (line in Coconut source)
    return pure(lambda attrs, text: set_(attrs) + text + off)  #87 (line in Coconut source)


#: withAttributes :: TermStr s => Capability (Attributes -> s -> s)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_attributes)  #83 (line in Coconut source)


withAttributes: Capability[_coconut.typing.Callable[[Attributes, str], str]] = _with_attributes()  #91 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)


__all__ = [  #94 (line in Coconut source)
    "bell",  #95 (line in Coconut source)
    "visualBell",  #96 (line in Coconut source)
    "enterStandoutMode",  #97 (line in Coconut source)
    "exitStandoutMode",  #98 (line in Coconut source)
    "enterUnderlineMode",  #99 (line in Coconut source)
    "exitUnderlineMode",  #100 (line in Coconut source)
    "reverseOn",  #101 (line in Coconut source)
    "blinkOn",  #102 (line in Coconut source)
    "boldOn",  #103 (line in Coconut source)
    "dimOn",  #104 (line in Coconut source)
    "invisibleOn",  #105 (line in Coconut source)
    "protectedOn",  #106 (line in Coconut source)
    "allAttributesOff",  #107 (line in Coconut source)
    "withStandout",  #108 (line in Coconut source)
    "withUnderline",  #109 (line in Coconut source)
    "withBold",  #110 (line in Coconut source)
    "Attributes",  #111 (line in Coconut source)
    "defaultAttributes",  #112 (line in Coconut source)
    "setAttributes",  #113 (line in Coconut source)
    "withAttributes"]  #114 (line in Coconut source)
