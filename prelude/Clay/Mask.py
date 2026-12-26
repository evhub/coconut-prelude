#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfc831784

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Clay/Mask.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Clay.Mask (from the clay package): masks.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.Clay.Background import BackgroundAttachment  #7 (line in Coconut source)
from prelude.Clay.Background import BackgroundClip  #7 (line in Coconut source)
from prelude.Clay.Background import BackgroundImage  #7 (line in Coconut source)
from prelude.Clay.Background import BackgroundOrigin  #7 (line in Coconut source)
from prelude.Clay.Background import BackgroundPosition  #7 (line in Coconut source)
from prelude.Clay.Background import BackgroundRepeat  #7 (line in Coconut source)
from prelude.Clay.Background import BackgroundSize  #7 (line in Coconut source)
from prelude.Clay.Property import Value  #16 (line in Coconut source)
from prelude.Clay.Stylesheet import _prefixed  #17 (line in Coconut source)
from prelude.Clay.Stylesheet import Css  #17 (line in Coconut source)


class MaskComposite(Value):  #20 (line in Coconut source)
    """
    newtype MaskComposite = MaskComposite Value
    -- it can be inherit, none too
    """  #24 (line in Coconut source)


#: clear, copy, sourceOver, sourceIn, sourceOut, sourceAtop, destinationOver,
#:     destinationIn, destinationOut, destinationAtop, xor :: MaskComposite
clear: MaskComposite = MaskComposite("clear")  #29 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #29 (line in Coconut source)
copy: MaskComposite = MaskComposite("copy")  #30 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #30 (line in Coconut source)
sourceOver: MaskComposite = MaskComposite("source-over")  #31 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #31 (line in Coconut source)
sourceIn: MaskComposite = MaskComposite("source-in")  #32 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #32 (line in Coconut source)
sourceOut: MaskComposite = MaskComposite("source-out")  #33 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #33 (line in Coconut source)
sourceAtop: MaskComposite = MaskComposite("source-atop")  #34 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #34 (line in Coconut source)
destinationOver: MaskComposite = MaskComposite("destination-over")  #35 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #35 (line in Coconut source)
destinationIn: MaskComposite = MaskComposite("destination-in")  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)
destinationOut: MaskComposite = MaskComposite("destination-out")  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)
destinationAtop: MaskComposite = MaskComposite("destination-atop")  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)
xor: MaskComposite = MaskComposite("xor")  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)

#: maskComposite :: MaskComposite -> Css
maskComposite: _coconut.typing.Callable[[MaskComposite], Css] = _coconut_partial(_prefixed, "mask-composite")  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #42 (line in Coconut source)

#: maskComposites :: [MaskComposite] -> Css
maskComposites: _coconut.typing.Callable[[_coconut.typing.Sequence[MaskComposite]], Css] = lambda xs: _prefixed("mask-composite", list(xs))  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)

#: maskPosition :: BackgroundPosition -> Css
maskPosition: _coconut.typing.Callable[[BackgroundPosition], Css] = _coconut_partial(_prefixed, "mask-position")  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)

#: maskPositions :: [BackgroundPosition] -> Css
maskPositions: _coconut.typing.Callable[[_coconut.typing.Sequence[BackgroundPosition]], Css] = lambda xs: _prefixed("mask-position", list(xs))  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)

#: maskSize :: BackgroundSize -> Css
maskSize: _coconut.typing.Callable[[BackgroundSize], Css] = _coconut_partial(_prefixed, "mask-size")  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)

#: maskSizes :: [BackgroundSize] -> Css
maskSizes: _coconut.typing.Callable[[_coconut.typing.Sequence[BackgroundSize]], Css] = lambda xs: _prefixed("mask-size", list(xs))  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)

#: maskRepeat :: BackgroundRepeat -> Css
maskRepeat: _coconut.typing.Callable[[BackgroundRepeat], Css] = _coconut_partial(_prefixed, "mask-repeat")  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)

#: maskRepeats :: [BackgroundRepeat] -> Css
maskRepeats: _coconut.typing.Callable[[_coconut.typing.Sequence[BackgroundRepeat]], Css] = lambda xs: _prefixed("mask-repeat", list(xs))  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)

#: maskImage :: BackgroundImage -> Css
maskImage: _coconut.typing.Callable[[BackgroundImage], Css] = _coconut_partial(_prefixed, "mask-image")  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)

#: maskImages :: [BackgroundImage] -> Css
maskImages: _coconut.typing.Callable[[_coconut.typing.Sequence[BackgroundImage]], Css] = lambda xs: _prefixed("mask-image", list(xs))  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)

#: maskOrigin :: BackgroundOrigin -> Css
maskOrigin: _coconut.typing.Callable[[BackgroundOrigin], Css] = _coconut_partial(_prefixed, "mask-origin")  #72 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #72 (line in Coconut source)

#: maskOrigins :: [BackgroundOrigin] -> Css
maskOrigins: _coconut.typing.Callable[[_coconut.typing.Sequence[BackgroundOrigin]], Css] = lambda xs: _prefixed("mask-origin", list(xs))  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)

#: maskClip :: BackgroundClip -> Css
maskClip: _coconut.typing.Callable[[BackgroundClip], Css] = _coconut_partial(_prefixed, "mask-clip")  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)

#: maskClips :: [BackgroundClip] -> Css
maskClips: _coconut.typing.Callable[[_coconut.typing.Sequence[BackgroundClip]], Css] = lambda xs: _prefixed("mask-clip", list(xs))  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)

#: maskAttachment :: BackgroundAttachment -> Css
maskAttachment: _coconut.typing.Callable[[BackgroundAttachment], Css] = _coconut_partial(_prefixed, "mask-attachment")  #84 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)

#: maskAttachments :: [BackgroundAttachment] -> Css
maskAttachments: _coconut.typing.Callable[[_coconut.typing.Sequence[BackgroundAttachment]], Css] = lambda xs: _prefixed(  #87 (line in Coconut source)
    "mask-attachment", list(xs))  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #87 (line in Coconut source)


#: mask :: Mask a => a -> Css
mask: _coconut.typing.Callable[[T.Any], Css] = _coconut_partial(_prefixed, "mask")  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)


__all__ = [  #96 (line in Coconut source)
    "clear",  #97 (line in Coconut source)
    "copy",  #98 (line in Coconut source)
    "sourceOver",  #99 (line in Coconut source)
    "sourceIn",  #100 (line in Coconut source)
    "sourceOut",  #101 (line in Coconut source)
    "sourceAtop",  #102 (line in Coconut source)
    "destinationOver",  #103 (line in Coconut source)
    "destinationIn",  #104 (line in Coconut source)
    "destinationOut",  #105 (line in Coconut source)
    "destinationAtop",  #106 (line in Coconut source)
    "xor",  #107 (line in Coconut source)
    "maskComposite",  #108 (line in Coconut source)
    "maskComposites",  #109 (line in Coconut source)
    "maskPosition",  #110 (line in Coconut source)
    "maskPositions",  #111 (line in Coconut source)
    "maskSize",  #112 (line in Coconut source)
    "maskSizes",  #113 (line in Coconut source)
    "maskRepeat",  #114 (line in Coconut source)
    "maskRepeats",  #115 (line in Coconut source)
    "maskImage",  #116 (line in Coconut source)
    "maskImages",  #117 (line in Coconut source)
    "maskOrigin",  #118 (line in Coconut source)
    "maskOrigins",  #119 (line in Coconut source)
    "maskClip",  #120 (line in Coconut source)
    "maskClips",  #121 (line in Coconut source)
    "maskAttachment",  #122 (line in Coconut source)
    "maskAttachments",  #123 (line in Coconut source)
    "mask",  #124 (line in Coconut source)
    "MaskComposite"]  #125 (line in Coconut source)
