#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd511434c

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Diagrams/Backend/Rasterific/CmdLine.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.Backend.Rasterific.CmdLine (the diagrams-rasterific package): programs
that write diagrams as images.

    if __name__ == "__main__":
        circle(1) |> mainWith |> unsafePerformIO

is then run with "-o circle.png -w 400". See Diagrams.Backend.CmdLine for
programs with arguments.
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.classes import liftA2  #14 (line in Coconut source)
from prelude.base.classes import liftA3  #14 (line in Coconut source)
from prelude.base.io import IO  #15 (line in Coconut source)
from prelude.base.io import putStrLn  #15 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #16 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Left  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import Nothing  #17 (line in Coconut source)
from prelude.base.types import Right  #17 (line in Coconut source)
from prelude.base.types import Unit  #17 (line in Coconut source)
from prelude.Codec.Picture.Gif import GifLooping  #18 (line in Coconut source)
from prelude.Codec.Picture.Gif import LoopingForever  #18 (line in Coconut source)
from prelude.Codec.Picture.Gif import LoopingNever  #18 (line in Coconut source)
from prelude.Codec.Picture.Gif import LoopingRepeat  #18 (line in Coconut source)
from prelude.Data.Active import Active  #24 (line in Coconut source)
from prelude.Data.ByteString import writeFile  #25 (line in Coconut source)
from prelude.Diagrams.Backend.CmdLine import DiagramOpts  #26 (line in Coconut source)
from prelude.Diagrams.Backend.CmdLine import _options  #26 (line in Coconut source)
from prelude.Diagrams.Backend.CmdLine import diagramOpts  #26 (line in Coconut source)
from prelude.Diagrams.Backend.CmdLine import mainWithRender  #26 (line in Coconut source)
from prelude.Diagrams.Backend.CmdLine import output  #26 (line in Coconut source)
from prelude.Diagrams.Backend.Rasterific import B  #33 (line in Coconut source)
from prelude.Diagrams.Backend.Rasterific import GifDelay  #33 (line in Coconut source)
from prelude.Diagrams.Backend.Rasterific import Rasterific  #33 (line in Coconut source)
from prelude.Diagrams.Backend.Rasterific import defaultPaletteOptions  #33 (line in Coconut source)
from prelude.Diagrams.Backend.Rasterific import rasterGif  #33 (line in Coconut source)
from prelude.Diagrams.Backend.Rasterific import renderRasterific  #33 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #41 (line in Coconut source)
from prelude.Diagrams.TwoD.Size import mkSizeSpec2D  #42 (line in Coconut source)
from prelude.Options.Applicative import Parser  #43 (line in Coconut source)
from prelude.Options.Applicative import auto  #43 (line in Coconut source)
from prelude.Options.Applicative import help as help_  #43 (line in Coconut source)
from prelude.Options.Applicative import long  #43 (line in Coconut source)
from prelude.Options.Applicative import option  #43 (line in Coconut source)
from prelude.Options.Applicative import optional  #43 (line in Coconut source)
from prelude.Options.Applicative import switch  #43 (line in Coconut source)


_no_file: IO[Unit] = putStrLn("No output file given. Specify output file with -o")  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def _render(options: DiagramOpts, d: QDiagram) -> IO[Unit]:  #57 (line in Coconut source)
    if options.output:  #59 (line in Coconut source)
        return _coconut_tail_call_of(renderRasterific)(options.output, mkSizeSpec2D(options.width, options.height), d)  #58 (line in Coconut source)
    return _no_file  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #57 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def mainWith(d: T.Any) -> IO[Unit]:  #64 (line in Coconut source)
    """
    mainWith :: (Mainable d, Parseable (MainOpts d)) => d -> IO ()
    -- for a diagram, several of them with names, an animation, an IO action
    --  that makes one of these, or a function to one
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(mainWithRender)(diagramOpts, output, _render, d)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mainWith)  #64 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def defaultMain(d: QDiagram) -> IO[Unit]:  #73 (line in Coconut source)
    """
    defaultMain :: Diagram Rasterific -> IO ()
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(mainWith)(d)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultMain)  #73 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def multiMain(ds: _coconut.typing.Union[T.Mapping[str, QDiagram], _coconut.typing.Sequence[(_coconut.typing.Tuple[str, QDiagram])]]) -> IO[Unit]:  #80 (line in Coconut source)
    """
    multiMain :: [(String, Diagram Rasterific)] -> IO ()
    -- with -S for the name of the one to draw, and -L to list them
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(mainWith)(ds)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(multiMain)  #80 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def animMain(animation: Active[QDiagram]) -> IO[Unit]:  #88 (line in Coconut source)
    """
    animMain :: Animation Rasterific V2 Double -> IO ()
    -- a file for each frame
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(mainWith)(animation)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(animMain)  #88 (line in Coconut source)


class GifOpts(_coconut.NamedTuple("GifOpts", [("dither", 'bool'), ("noLooping", 'bool'), ("loopRepeat", 'Maybe[int]')])):  #96 (line in Coconut source)
    """
    data GifOpts = GifOpts { _dither :: Bool, _noLooping :: Bool, _loopRepeat :: Maybe Int }
    """  #99 (line in Coconut source)


    #: gifOpts :: Parser GifOpts
    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('dither', 'noLooping', 'loopRepeat')  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        dither: bool  #96 (line in Coconut source)
        noLooping: bool  #96 (line in Coconut source)
        loopRepeat: Maybe[int]  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (dither, noLooping, loopRepeat,) = _coconut.data_field_getters(3)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('dither', 'noLooping', 'loopRepeat'))  #96 (line in Coconut source)

gifOpts: Parser[GifOpts] = liftA3(  #103 (line in Coconut source)
    GifOpts,  #104 (line in Coconut source)
    switch((_coconut_op_U3c_U3e)(long("dither"), help_("Turn on dithering."))),  #105 (line in Coconut source)
    switch((_coconut_op_U3c_U3e)(long("looping-off"), help_("Turn looping off"))),  #106 (line in Coconut source)
    optional(option(auto, (_coconut_op_U3c_U3e)(long("loop-repeat"), help_("Number of times to repeat")))))  #107 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #103 (line in Coconut source)


if TYPE_CHECKING:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    def _looping(options: GifOpts) -> GifLooping:  #111 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #111 (line in Coconut source)
            if _coconut.isinstance(options, GifOpts):  #111 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = options[1]  #111 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = options[2]  #111 (line in Coconut source)
                if _coconut_exhaustiveness_field_0 is True:  #111 (line in Coconut source)
                    pass  #111 (line in Coconut source)
                else:  #111 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #111 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #111 (line in Coconut source)
                        pass  #111 (line in Coconut source)
                    else:  #111 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #111 (line in Coconut source)
            else:  #111 (line in Coconut source)
                _coconut.match_must_be_total(options)  #111 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #114 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #115 (line in Coconut source)
        if _coconut.isinstance(options, GifOpts) and _coconut.isinstance(options.noLooping, _coconut.bool) and options.noLooping is True:  #113 (line in Coconut source)
            return LoopingNever()  #113 (line in Coconut source)
        if _coconut.isinstance(options, GifOpts) and _coconut.isinstance(options.loopRepeat, Just) and _coconut.bool():  #114 (line in Coconut source)
            times = _coconut.data_fields_tuple(_coconut.fields_of(Just)(options.loopRepeat))[0]  #114 (line in Coconut source)
            return LoopingRepeat(times)  #114 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #115 (line in Coconut source)
        if _coconut.isinstance(options, GifOpts) and _coconut.is_instance(options.loopRepeat, _coconut_case_instance_0) and _coconut.bool():  #115 (line in Coconut source)
            return LoopingForever()  #115 (line in Coconut source)


        raise _coconut.NotImplementedError  #111 (line in Coconut source)
else:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    @_coconut_match_params('1 options', {"options": 'GifOpts', "return": 'GifLooping'})  #111 (line in Coconut source)
    def _looping(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #111 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #111 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #111 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
        if not _coconut_match_check_0:  #113 (line in Coconut source)
            if not TYPE_CHECKING:  #113 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], GifOpts)) if _coconut_match_args_len == 1 else False  #113 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #113 (line in Coconut source)
                if _coconut_match_args_len == 1:  #113 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #113 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_0, GifOpts)):  #113 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is GifOpts and _coconut.len(_coconut_match_temp_0) == 3 else _coconut_match_data_fields(_coconut_match_temp_0, GifOpts, 'GifOpts', 3)  #113 (line in Coconut source)
                        if (_coconut_match_temp_1 is not None) and (_coconut_match_temp_1[1] is True):  #113 (line in Coconut source)
                            if not _coconut_match_kwargs:  #113 (line in Coconut source)
                                _coconut_match_check_0 = True  #113 (line in Coconut source)
                if _coconut_match_check_0:  #113 (line in Coconut source)

                    return _coconut_tail_call_of(LoopingNever)()  #113 (line in Coconut source)

        if not _coconut_match_check_0:  #114 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #114 (line in Coconut source)
                if _coconut_match_args_len == 1:  #114 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #114 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_2, GifOpts)):  #114 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is GifOpts and _coconut.len(_coconut_match_temp_2) == 3 else _coconut_match_data_fields(_coconut_match_temp_2, GifOpts, 'GifOpts', 3)  #114 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #114 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_temp_3[2]  #114 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #114 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #114 (line in Coconut source)
                                if _coconut_match_temp_5 is not None:  #114 (line in Coconut source)
                                    _coconut_match_set_name_times = _coconut_match_temp_5[0]  #114 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #114 (line in Coconut source)
                                        _coconut_match_check_0 = True  #114 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #114 (line in Coconut source)
                                    _coconut_match_check_0 = None  #114 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #114 (line in Coconut source)
                if _coconut_match_check_0:  #114 (line in Coconut source)
                    times = _coconut_match_set_name_times  #114 (line in Coconut source)

                    return _coconut_tail_call_of(LoopingRepeat)(times)  #114 (line in Coconut source)

        if not _coconut_match_check_0:  #115 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #115 (line in Coconut source)
                if _coconut_match_args_len == 1:  #115 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #115 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_6, GifOpts)):  #115 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is GifOpts and _coconut.len(_coconut_match_temp_6) == 3 else _coconut_match_data_fields(_coconut_match_temp_6, GifOpts, 'GifOpts', 3)  #115 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #115 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_temp_7[2]  #115 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_8, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #115 (line in Coconut source)
                                _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #115 (line in Coconut source)
                                if _coconut_match_temp_9 is not None:  #115 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #115 (line in Coconut source)
                                        _coconut_match_check_0 = True  #115 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #115 (line in Coconut source)
                                    _coconut_match_check_0 = None  #115 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_8, Nothing, 'Nothing', 0, ())  #115 (line in Coconut source)
                if _coconut_match_check_0:  #115 (line in Coconut source)

                    return _coconut_tail_call_of(LoopingForever)()  #115 (line in Coconut source)



        if not _coconut_match_check_0:  #111 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _looping', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #111 (line in Coconut source)




@_coconut_tco  #118 (line in Coconut source)
def gifMain(frames: _coconut.typing.Iterable[(_coconut.typing.Tuple[QDiagram, GifDelay])]) -> IO[Unit]:  #118 (line in Coconut source)
    """
    gifMain :: [(Diagram Rasterific, GifDelay)] -> IO ()
    -- an animated GIF, from diagrams and how long each is shown, in hundredths
    --  of a second
    """  #123 (line in Coconut source)

    @_coconut_tco  #125 (line in Coconut source)
    def render(options: DiagramOpts, gif: GifOpts) -> IO[Unit]:  #125 (line in Coconut source)
        if not options.output:  #126 (line in Coconut source)
            return _no_file  #127 (line in Coconut source)
        size = mkSizeSpec2D(options.width, options.height)  #128 (line in Coconut source)
        palette = defaultPaletteOptions._replace(enableImageDithering=gif.dither)  #129 (line in Coconut source)
        _coconut_case_match_to_0 = rasterGif(size, _looping(gif), palette, frames)  #130 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #131 (line in Coconut source)
        if TYPE_CHECKING:  #131 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #131 (line in Coconut source)
            _coconut_match_set_name_contents = _coconut.unmatched  #131 (line in Coconut source)
            contents = _coconut.unmatched  #131 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #131 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #131 (line in Coconut source)
                _coconut_match_set_name_contents = _coconut_match_temp_10[0]  #131 (line in Coconut source)
                _coconut_case_match_check_0 = True  #131 (line in Coconut source)
        if _coconut_case_match_check_0:  #131 (line in Coconut source)
            contents = _coconut_match_set_name_contents  #131 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #131 (line in Coconut source)
            return _coconut_tail_call_of(writeFile)(options.output, contents)  #132 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #133 (line in Coconut source)
            if TYPE_CHECKING:  #133 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #133 (line in Coconut source)
                _coconut_match_set_name_e = _coconut.unmatched  #133 (line in Coconut source)
                e = _coconut.unmatched  #133 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #133 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
                if _coconut_match_temp_11 is not None:  #133 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_11[0]  #133 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #133 (line in Coconut source)
            if _coconut_case_match_check_0:  #133 (line in Coconut source)
                e = _coconut_match_set_name_e  #133 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #133 (line in Coconut source)
                return _coconut_tail_call_of(putStrLn)(e)  #134 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #130 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #130 (line in Coconut source)
                    _coconut.match_already_handled()  #130 (line in Coconut source)
                else:  #130 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #130 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #130 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(render, None, lambda: {"DiagramOpts": lambda: DiagramOpts, "GifOpts": lambda: GifOpts, "IO": lambda: IO, "Unit": lambda: Unit})  #125 (line in Coconut source)


    return _coconut_tail_call_of(_options(liftA2((_coconut_comma_op), diagramOpts, gifOpts)).__bind__)(lambda opts: render(*opts))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gifMain)  #118 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def uniformGifMain(delay: GifDelay, ds: _coconut.typing.Iterable[QDiagram]) -> IO[Unit]:  #139 (line in Coconut source)
    """
    uniformGifMain :: GifDelay -> [Diagram Rasterific] -> IO ()
    -- where every frame is shown for as long. An animation's frames come from
    --  Data.Active's simulate
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(gifMain)([(d, delay) for d in ds])  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformGifMain)  #139 (line in Coconut source)


__all__ = [  #148 (line in Coconut source)
    "mainWith",  #149 (line in Coconut source)
    "defaultMain",  #150 (line in Coconut source)
    "multiMain",  #151 (line in Coconut source)
    "animMain",  #152 (line in Coconut source)
    "gifMain",  #153 (line in Coconut source)
    "uniformGifMain",  #154 (line in Coconut source)
    "GifOpts",  #155 (line in Coconut source)
    "gifOpts",  #156 (line in Coconut source)
    "Rasterific",  #157 (line in Coconut source)
    "B"]  #158 (line in Coconut source)
